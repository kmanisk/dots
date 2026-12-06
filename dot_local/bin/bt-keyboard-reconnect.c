#define _GNU_SOURCE
#include <systemd/sd-bus.h>
#include <systemd/sd-event.h>

#include <dirent.h>
#include <errno.h>
#include <fcntl.h>
#include <stdbool.h>
#include <stdarg.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <sys/types.h>
#include <time.h>
#include <unistd.h>

#include "bt-audio-reconnect.h"

#define DEFAULT_KEYBOARD_PATH "/org/bluez/hci0/dev_6C_3A_B3_21_55_D5"
#define CONNECT_TIMEOUT_USEC (15ULL * 1000000ULL)
#define MAX_LOG_SIZE (64 * 1024)
#define USEC_PER_SEC 1000000ULL

typedef struct App {
    AudioReconnect audio;
    sd_event *event;
    sd_bus *system_bus;
    sd_bus *user_bus;
    sd_bus_slot *properties_slot;
    sd_bus_slot *interfaces_slot;
    sd_bus_slot *sleep_slot;
    sd_bus_slot *unlock_slot;
    sd_bus_slot *bluez_owner_slot;
    sd_bus_slot *connect_slot;
    sd_bus_slot *xremap_slot;
    sd_event_source *reconnect_timer;
    sd_event_source *ensure_timer;
    sd_event_source *connect_timer;
    unsigned retry_interval;
    unsigned xremap_checks;
    bool connecting;
    bool offline_reported;
    char keyboard_path[256];
    char log_path[4096];
    char last_property_error[256];
    char last_connect_error[256];
} App;

static void app_log(App *app, const char *fmt, ...) __attribute__((format(printf, 2, 3)));
static bool discover_keyboard_path(App *app);
static int is_connected(App *app, bool *connected);
static int connect_once(App *app);
static int schedule_reconnect(App *app, unsigned delay_sec);
static int schedule_connect(App *app, unsigned delay_sec);
static int schedule_ensure_xremap(App *app, unsigned delay_sec);

static void app_log(App *app, const char *fmt, ...) {
    char msg[2048];
    char line[2300];
    char timestamp[64];
    time_t now = time(NULL);
    struct tm tm_now;
    va_list ap;

    localtime_r(&now, &tm_now);
    strftime(timestamp, sizeof timestamp, "%Y-%m-%d %H:%M:%S", &tm_now);

    va_start(ap, fmt);
    vsnprintf(msg, sizeof msg, fmt, ap);
    va_end(ap);

    snprintf(line, sizeof line, "[%s] [bt-keyboard-reconnect] %s", timestamp, msg);
    fprintf(stdout, "%s\n", line);
    fflush(stdout);

    if (!app || !app->log_path[0])
        return;

    struct stat st;
    if (stat(app->log_path, &st) == 0 && st.st_size > MAX_LOG_SIZE) {
        char old_path[sizeof app->log_path + 8];
        snprintf(old_path, sizeof old_path, "%s.old", app->log_path);
        unlink(old_path);
        rename(app->log_path, old_path);
    }

    int fd = open(app->log_path, O_WRONLY | O_CREAT | O_APPEND | O_CLOEXEC, 0600);
    if (fd >= 0) {
        dprintf(fd, "%s\n", line);
        close(fd);
    }
}

static void report_connect_error(App *app, const char *detail) {
    if (!detail)
        detail = "unknown error";
    // Expected while the peripheral is sleeping, switched away, or BlueZ is busy.
    if (strstr(detail, "Method call timed out") ||
        strstr(detail, "Operation already in progress") ||
        strstr(detail, "InProgress") || strstr(detail, "In Progress") ||
        strstr(detail, "NotReady"))
        return;
    if (strcmp(app->last_connect_error, detail) == 0)
        return;
    snprintf(app->last_connect_error, sizeof app->last_connect_error, "%s", detail);
    app_log(app, "Connection retry issue: %s", detail);
}

static bool discover_keyboard_path(App *app) {
    if (!app->system_bus)
        return false;

    sd_bus_message *m = NULL;
    sd_bus_error err = SD_BUS_ERROR_NULL;
    int r = sd_bus_call_method(
        app->system_bus,
        "org.bluez",
        "/",
        "org.freedesktop.DBus.ObjectManager",
        "GetManagedObjects",
        &err,
        &m,
        "");
    if (r < 0) {
        sd_bus_error_free(&err);
        return false;
    }

    bool found = false;
    char found_path[sizeof(app->keyboard_path)] = {0};

    r = sd_bus_message_enter_container(m, SD_BUS_TYPE_ARRAY, "{oa{sa{sv}}}");
    while (r >= 0) {
        r = sd_bus_message_enter_container(m, SD_BUS_TYPE_DICT_ENTRY, "oa{sa{sv}}");
        if (r <= 0) break;

        const char *obj_path = NULL;
        r = sd_bus_message_read(m, "o", &obj_path);
        if (r < 0) {
            sd_bus_message_exit_container(m);
            break;
        }

        r = sd_bus_message_enter_container(m, SD_BUS_TYPE_ARRAY, "{sa{sv}}");
        while (r >= 0) {
            r = sd_bus_message_enter_container(m, SD_BUS_TYPE_DICT_ENTRY, "sa{sv}");
            if (r <= 0) break;

            const char *iface = NULL;
            r = sd_bus_message_read(m, "s", &iface);
            if (r >= 0 && iface && strcmp(iface, "org.bluez.Device1") == 0) {
                r = sd_bus_message_enter_container(m, SD_BUS_TYPE_ARRAY, "{sv}");
                while (r >= 0) {
                    r = sd_bus_message_enter_container(m, SD_BUS_TYPE_DICT_ENTRY, "sv");
                    if (r <= 0) break;

                    const char *prop = NULL;
                    r = sd_bus_message_read(m, "s", &prop);
                    if (r >= 0 && prop && (strcmp(prop, "Name") == 0 || strcmp(prop, "Alias") == 0)) {
                        const char *name = NULL;
                        r = sd_bus_message_enter_container(m, SD_BUS_TYPE_VARIANT, "s");
                        if (r >= 0) {
                            r = sd_bus_message_read(m, "s", &name);
                            if (r >= 0 && name && strstr(name, "Katana")) {
                                bool is_preferred = strcmp(obj_path, DEFAULT_KEYBOARD_PATH) == 0;
                                if (is_preferred || !found) {
                                    snprintf(found_path, sizeof(found_path), "%s", obj_path);
                                    found = true;
                                }
                            }
                            sd_bus_message_exit_container(m);
                        }
                    } else {
                        sd_bus_message_skip(m, "v");
                    }
                    sd_bus_message_exit_container(m);
                }
                sd_bus_message_exit_container(m);
            } else {
                sd_bus_message_skip(m, "a{sv}");
            }
            sd_bus_message_exit_container(m);
        }
        sd_bus_message_exit_container(m);
        sd_bus_message_exit_container(m);
    }

    sd_bus_message_unref(m);
    sd_bus_error_free(&err);

    if (found) {
        if (strcmp(app->keyboard_path, found_path) != 0) {
            snprintf(app->keyboard_path, sizeof(app->keyboard_path), "%s", found_path);
            app_log(app, "Discovered Katana keyboard D-Bus path: %s", app->keyboard_path);
        }
        return true;
    }

    if (!app->keyboard_path[0]) {
        snprintf(app->keyboard_path, sizeof(app->keyboard_path), "%s", DEFAULT_KEYBOARD_PATH);
        app_log(app, "Katana not found in BlueZ objects; using default path: %s", app->keyboard_path);
    }
    return false;
}

static bool read_line(const char *path, char *buf, size_t size) {
    FILE *f = fopen(path, "r");
    if (!f)
        return false;
    bool ok = fgets(buf, (int)size, f) != NULL;
    fclose(f);
    if (!ok)
        return false;
    buf[strcspn(buf, "\r\n")] = 0;
    return true;
}

static bool xremap_pid_attached(long pid) {
    bool attached = false;
    if (pid <= 0) return false;
    char proc_path[256], comm[64];
    struct stat st;
    snprintf(proc_path, sizeof proc_path, "/proc/%ld", pid);
    if (stat(proc_path, &st) != 0 || st.st_uid != getuid()) return false;
    snprintf(proc_path, sizeof proc_path, "/proc/%ld/comm", pid);
    if (!read_line(proc_path, comm, sizeof comm) || strcmp(comm, "xremap") != 0)
        return false;
    char fd_dir_path[256];
    snprintf(fd_dir_path, sizeof fd_dir_path, "/proc/%ld/fd", pid);
    DIR *fds = opendir(fd_dir_path);
    if (!fds)
        return false;

    struct dirent *fdent;
    while (!attached && (fdent = readdir(fds)) != NULL) {
        if (fdent->d_name[0] == '.')
            continue;

        char link_path[1024];
        char target[4096];
        int link_len = snprintf(link_path, sizeof link_path, "%s/%s", fd_dir_path, fdent->d_name);
        if (link_len < 0 || (size_t)link_len >= sizeof link_path)
            continue;
        ssize_t n = readlink(link_path, target, sizeof target - 1);
        if (n <= 0)
            continue;
        target[n] = 0;

        const char *prefix = "/dev/input/event";
        if (strncmp(target, prefix, strlen(prefix)) != 0)
            continue;

        const char *event_name = strrchr(target, '/');
        if (!event_name || !event_name[1])
            continue;
        event_name++;

        char name_path[512];
        char device_name[256];
        snprintf(name_path, sizeof name_path, "/sys/class/input/%s/device/name", event_name);
        if (read_line(name_path, device_name, sizeof device_name) && strstr(device_name, "Katana S K"))
            attached = true;
    }
    closedir(fds);
    return attached;
}

static bool is_xremap_attached(App *app) {
    uint32_t pid = 0;
    if (app->user_bus && sd_bus_get_property_trivial(
        app->user_bus, "org.freedesktop.systemd1",
        "/org/freedesktop/systemd1/unit/xremap_2eservice",
        "org.freedesktop.systemd1.Service", "MainPID", NULL, 'u', &pid) >= 0
        && xremap_pid_attached((long)pid))
        return true;
    /* Retain discovery fallback if the unit or its primary process is unavailable. */
    DIR *proc = opendir("/proc");
    if (!proc) return false;
    bool attached = false;
    struct dirent *ent;
    while (!attached && (ent = readdir(proc)) != NULL) {
        char *end = NULL;
        long candidate = strtol(ent->d_name, &end, 10);
        if (ent->d_name[0] && end && !*end && candidate > 0)
            attached = xremap_pid_attached(candidate);
    }
    closedir(proc);
    return attached;
}

static int is_connected(App *app, bool *connected) {
    if (!app->keyboard_path[0])
        discover_keyboard_path(app);

    int value = 0;
    sd_bus_error error = SD_BUS_ERROR_NULL;
    int r = sd_bus_get_property_trivial(
        app->system_bus,
        "org.bluez",
        app->keyboard_path,
        "org.bluez.Device1",
        "Connected",
        &error,
        'b',
        &value);

    if (r < 0) {
        if (error.name && strstr(error.name, "UnknownObject")) {
            sd_bus_error_free(&error);
            if (discover_keyboard_path(app)) {
                r = sd_bus_get_property_trivial(
                    app->system_bus,
                    "org.bluez",
                    app->keyboard_path,
                    "org.bluez.Device1",
                    "Connected",
                    &error,
                    'b',
                    &value);
            }
        }
    }

    if (r < 0) {
        const char *detail = error.message ? error.message : strerror(-r);
        if (strcmp(app->last_property_error, detail) != 0) {
            snprintf(app->last_property_error, sizeof app->last_property_error, "%s", detail);
            app_log(app, "Could not read Connected property on %s: %s", app->keyboard_path, detail);
        }
        sd_bus_error_free(&error);
        *connected = false;
        return r;
    }

    app->last_property_error[0] = 0;
    sd_bus_error_free(&error);
    *connected = value != 0;
    return 0;
}

static int on_xremap_restart_reply(sd_bus_message *m, void *userdata, sd_bus_error *ret_error) {
    App *app = userdata;
    app->xremap_slot = sd_bus_slot_unref(app->xremap_slot);

    if (ret_error && sd_bus_error_is_set(ret_error)) {
        const char *detail = ret_error->message ? ret_error->message : ret_error->name;
        app_log(app, "Failed to restart xremap: %s", detail ? detail : "unknown D-Bus error");
        schedule_ensure_xremap(app, 3);
        return 0;
    }
    if (sd_bus_message_is_method_error(m, NULL)) {
        const sd_bus_error *e = sd_bus_message_get_error(m);
        app_log(app, "Failed to restart xremap: %s", e && e->message ? e->message : "D-Bus method error");
        schedule_ensure_xremap(app, 3);
        return 0;
    }

    app_log(app, "xremap restarted to attach to all connected keyboards.");
    schedule_ensure_xremap(app, 2);
    return 0;
}

static void restart_xremap(App *app) {
    if (!app->user_bus) {
        app_log(app, "Cannot restart xremap: user D-Bus unavailable.");
        return;
    }
    if (app->xremap_slot)
        return;

    int r = sd_bus_call_method_async(
        app->user_bus,
        &app->xremap_slot,
        "org.freedesktop.systemd1",
        "/org/freedesktop/systemd1",
        "org.freedesktop.systemd1.Manager",
        "RestartUnit",
        on_xremap_restart_reply,
        app,
        "ss",
        "xremap.service",
        "replace");
    if (r < 0) {
        app->xremap_slot = sd_bus_slot_unref(app->xremap_slot);
        app_log(app, "Failed to request xremap restart: %s", strerror(-r));
    }
}

static void ensure_xremap(App *app) {
    bool connected = false;
    if (is_connected(app, &connected) < 0 || !connected) {
        app->xremap_checks = 0;
        return;
    }

    if (is_xremap_attached(app)) {
        if (app->xremap_checks > 0)
            app_log(app, "Katana verified attached to xremap.");
        app->xremap_checks = 0;
        // Periodic background health check every 30s while Katana is connected
        schedule_ensure_xremap(app, 30);
        return;
    }

    // Give xremap --watch=device time to attach before restarting it.
    if (app->xremap_checks == 0) {
        app->xremap_checks = 1;
        schedule_ensure_xremap(app, 2);
        return;
    }

    if (app->xremap_checks <= 5) {
        app_log(app, "Katana connected but xremap not attached (attempt %u/5). Restarting xremap...", app->xremap_checks);
        app->xremap_checks++;
        restart_xremap(app);
        return;
    }

    app_log(app, "Katana connected but xremap not attached after 5 attempts; backing off for 30s.");
    app->xremap_checks = 0;
    schedule_ensure_xremap(app, 30);
}

static void cancel_timer(sd_event_source **source) {
    if (*source)
        *source = sd_event_source_unref(*source);
}

static void cancel_reconnect(App *app) {
    cancel_timer(&app->reconnect_timer);
    app->retry_interval = 2;
}

static int ensure_timer_cb(sd_event_source *s, uint64_t usec, void *userdata) {
    (void)usec;
    App *app = userdata;
    if (app->ensure_timer == s)
        app->ensure_timer = NULL;
    sd_event_source_unref(s);
    ensure_xremap(app);
    return 0;
}

static int connect_timer_cb(sd_event_source *s, uint64_t usec, void *userdata) {
    (void)usec;
    App *app = userdata;
    if (app->connect_timer == s)
        app->connect_timer = NULL;
    sd_event_source_unref(s);
    // A failed resume, unlock or BlueZ-restart attempt must not be one-shot.
    if (connect_once(app) <= 0)
        schedule_reconnect(app, 5);
    return 0;
}

static int schedule_timer(App *app, sd_event_source **slot, unsigned delay_sec,
                          sd_event_time_handler_t callback) {
    cancel_timer(slot);
    int r = sd_event_add_time_relative(
        app->event,
        slot,
        CLOCK_MONOTONIC,
        (uint64_t)delay_sec * USEC_PER_SEC,
        100000,
        callback,
        app);
    if (r >= 0)
        sd_event_source_set_enabled(*slot, SD_EVENT_ONESHOT);
    return r;
}

static int schedule_ensure_xremap(App *app, unsigned delay_sec) {
    return schedule_timer(app, &app->ensure_timer, delay_sec, ensure_timer_cb);
}

static int schedule_connect(App *app, unsigned delay_sec) {
    return schedule_timer(app, &app->connect_timer, delay_sec, connect_timer_cb);
}

static int on_connect_reply(sd_bus_message *m, void *userdata, sd_bus_error *ret_error) {
    App *app = userdata;
    app->connecting = false;
    app->connect_slot = sd_bus_slot_unref(app->connect_slot);

    if (ret_error && sd_bus_error_is_set(ret_error)) {
        const char *detail = ret_error->message ? ret_error->message : ret_error->name;
        report_connect_error(app, detail);
        return 0;
    }

    if (sd_bus_message_is_method_error(m, NULL)) {
        const sd_bus_error *e = sd_bus_message_get_error(m);
        const char *name = e && e->name ? e->name : "D-Bus method error";
        const char *message = e && e->message ? e->message : name;
        if (strstr(name, "AlreadyConnected") || strstr(message, "AlreadyConnected")) {
            cancel_reconnect(app);
            schedule_ensure_xremap(app, 1);
        } else {
            report_connect_error(app, message);
        }
        return 0;
    }

    cancel_reconnect(app);
    app->last_connect_error[0] = 0;
    schedule_ensure_xremap(app, 1);
    return 0;
}

static int connect_once(App *app) {
    bool connected = false;
    if (app->connecting)
        return 0;

    if (!app->keyboard_path[0])
        discover_keyboard_path(app);

    int status = is_connected(app, &connected);
    if (status < 0) return status;
    if (connected) {
        cancel_reconnect(app);
        schedule_ensure_xremap(app, 1);
        return 1;
    }

    app->connecting = true;

    sd_bus_message *call = NULL;
    int r = sd_bus_message_new_method_call(
        app->system_bus,
        &call,
        "org.bluez",
        app->keyboard_path,
        "org.bluez.Device1",
        "Connect");
    if (r < 0)
        goto fail;

    r = sd_bus_call_async(
        app->system_bus,
        &app->connect_slot,
        call,
        on_connect_reply,
        app,
        CONNECT_TIMEOUT_USEC);
    sd_bus_message_unref(call);
    if (r < 0)
        goto fail_no_message;
    return 0;

fail:
    sd_bus_message_unref(call);
fail_no_message:
    app->connecting = false;
    app->connect_slot = sd_bus_slot_unref(app->connect_slot);
    report_connect_error(app, strerror(-r));
    return r;
}

static int reconnect_timer_cb(sd_event_source *s, uint64_t usec, void *userdata) {
    (void)usec;
    App *app = userdata;
    if (app->reconnect_timer == s)
        app->reconnect_timer = NULL;
    sd_event_source_unref(s);

    if (connect_once(app) > 0)
        return 0;

    if (app->retry_interval < 5)
        app->retry_interval = 5;
    else if (app->retry_interval < 10)
        app->retry_interval = 10;
    else if (app->retry_interval < 30)
        app->retry_interval = 30;
    else
        app->retry_interval = 60;

    if (app->retry_interval == 60 && !app->offline_reported) {
        app->offline_reported = true;
        app_log(app, "Katana still offline; continuing retries once per minute.");
    }

    schedule_reconnect(app, app->retry_interval);
    return 0;
}

static int schedule_reconnect(App *app, unsigned delay_sec) {
    return schedule_timer(app, &app->reconnect_timer, delay_sec, reconnect_timer_cb);
}

static int read_changed_bool(sd_bus_message *m, const char *wanted, bool *found, bool *value) {
    int r = sd_bus_message_enter_container(m, SD_BUS_TYPE_ARRAY, "{sv}");
    if (r < 0)
        return r;

    while ((r = sd_bus_message_enter_container(m, SD_BUS_TYPE_DICT_ENTRY, "sv")) > 0) {
        const char *key = NULL;
        r = sd_bus_message_read(m, "s", &key);
        if (r < 0)
            return r;

        if (key && strcmp(key, wanted) == 0) {
            r = sd_bus_message_enter_container(m, SD_BUS_TYPE_VARIANT, "b");
            if (r < 0)
                return r;
            int b = 0;
            r = sd_bus_message_read(m, "b", &b);
            if (r < 0)
                return r;
            r = sd_bus_message_exit_container(m);
            if (r < 0)
                return r;
            *found = true;
            *value = b != 0;
        } else {
            r = sd_bus_message_skip(m, "v");
            if (r < 0)
                return r;
        }

        r = sd_bus_message_exit_container(m);
        if (r < 0)
            return r;
    }

    if (r < 0)
        return r;
    return sd_bus_message_exit_container(m);
}

static bool is_adapter_path(const char *path) {
    const char *prefix = "/org/bluez/hci";
    size_t n = strlen(prefix);
    return strncmp(path, prefix, n) == 0 && path[n] && strchr(path + n, '/') == NULL;
}

static int on_properties_changed(sd_bus_message *m, void *userdata, sd_bus_error *ret_error) {
    (void)ret_error;
    App *app = userdata;
    const char *path = sd_bus_message_get_path(m);
    const char *interface = NULL;
    int r = sd_bus_message_read(m, "s", &interface);
    if (r < 0 || !interface || !path)
        return 0;

    bool found = false;
    bool value = false;

    if (app->keyboard_path[0] && strcmp(path, app->keyboard_path) == 0 && strcmp(interface, "org.bluez.Device1") == 0) {
        if (read_changed_bool(m, "Connected", &found, &value) < 0 || !found)
            return 0;

        if (value) {
            app->connecting = false;
            app->connect_slot = sd_bus_slot_unref(app->connect_slot);
            cancel_reconnect(app);
            cancel_timer(&app->connect_timer);
            app->offline_reported = false;
            app->last_connect_error[0] = 0;
            app->xremap_checks = 0;
            app_log(app, "Katana connected (Fn+X).");
            schedule_ensure_xremap(app, 1);
        } else {
            app->xremap_checks = 0;
            cancel_timer(&app->ensure_timer);
            app_log(app, "Katana disconnected; waiting for Fn+X wake/return.");
            schedule_reconnect(app, 2);
        }
    } else if (is_adapter_path(path) && strcmp(interface, "org.bluez.Adapter1") == 0) {
        if (read_changed_bool(m, "Powered", &found, &value) < 0 || !found || !value)
            return 0;
        app_log(app, "Bluetooth adapter powered ON. Triggering initial connect...");
        cancel_reconnect(app);
        schedule_connect(app, 1);
    }

    return 0;
}

static int on_interfaces_added(sd_bus_message *m, void *userdata, sd_bus_error *ret_error) {
    (void)ret_error;
    App *app = userdata;
    const char *path = NULL;
    if (sd_bus_message_read(m, "o", &path) < 0 || !path)
        return 0;
    const char *device = strstr(path, "/dev_");
    if (!device || strchr(device + 1, '/'))
        return 0;

    if (app->keyboard_path[0] && strcmp(path, app->keyboard_path) == 0) {
        bool connected = false;
        if (is_connected(app, &connected) >= 0 && connected) {
            cancel_reconnect(app);
            schedule_ensure_xremap(app, 1);
        } else {
            cancel_reconnect(app);
            schedule_connect(app, 1);
        }
        return 0;
    }

    if (discover_keyboard_path(app) && strcmp(path, app->keyboard_path) == 0) {
        app_log(app, "New Katana S K2 interface discovered and registered on D-Bus: %s", path);
        cancel_reconnect(app);
        schedule_connect(app, 1);
    }
    return 0;
}

static int on_prepare_for_sleep(sd_bus_message *m, void *userdata, sd_bus_error *ret_error) {
    (void)ret_error;
    App *app = userdata;
    int sleeping = 0;
    if (sd_bus_message_read(m, "b", &sleeping) < 0 || sleeping)
        return 0;

    app_log(app, "System resumed from sleep. Triggering Katana connect in 1s...");
    cancel_reconnect(app);
    schedule_connect(app, 1);
    return 0;
}

static int on_session_unlock(sd_bus_message *m, void *userdata, sd_bus_error *ret_error) {
    (void)m;
    (void)ret_error;
    App *app = userdata;
    app_log(app, "Session unlocked. Re-arming Katana connect in 1s...");
    cancel_reconnect(app);
    schedule_connect(app, 1);
    return 0;
}

static int on_bluez_owner_changed(sd_bus_message *m, void *userdata, sd_bus_error *ret_error) {
    (void)ret_error;
    App *app = userdata;
    const char *name = NULL, *old_owner = NULL, *new_owner = NULL;
    if (sd_bus_message_read(m, "sss", &name, &old_owner, &new_owner) < 0 ||
        !name || strcmp(name, "org.bluez") != 0)
        return 0;
    (void)old_owner;

    app->connect_slot = sd_bus_slot_unref(app->connect_slot);
    app->connecting = false;
    cancel_reconnect(app);
    cancel_timer(&app->connect_timer);
    app->keyboard_path[0] = 0;
    app->last_property_error[0] = 0;
    app->last_connect_error[0] = 0;

    if (!new_owner || !*new_owner) {
        app_log(app, "BlueZ unavailable; waiting for service recovery.");
        return 0;
    }

    app_log(app, "BlueZ restarted; re-discovering Katana.");
    discover_keyboard_path(app);
    schedule_connect(app, 1);
    return 0;
}

static int setup_log_path(App *app) {
    const char *home = getenv("HOME");
    if (!home || !*home)
        return -EINVAL;

    char state_dir[4096];
    int n = snprintf(state_dir, sizeof state_dir, "%s/.local/state", home);
    if (n < 0 || (size_t)n >= sizeof state_dir)
        return -ENAMETOOLONG;
    if (mkdir(state_dir, 0700) < 0 && errno != EEXIST)
        return -errno;

    n = snprintf(app->log_path, sizeof app->log_path, "%s/.local/state/bt-keyboard-reconnect.log", home);
    if (n < 0 || (size_t)n >= sizeof app->log_path)
        return -ENAMETOOLONG;
    return 0;
}

static int setup_buses(App *app) {
    int r = sd_event_default(&app->event);
    if (r < 0)
        return r;

    r = sd_bus_open_system(&app->system_bus);
    if (r < 0)
        return r;
    r = sd_bus_attach_event(app->system_bus, app->event, 0);
    if (r < 0)
        return r;

    r = sd_bus_open_user(&app->user_bus);
    if (r < 0) {
        app_log(app, "Warning: user D-Bus unavailable; xremap fallback restart disabled: %s", strerror(-r));
        app->user_bus = NULL;
    } else {
        r = sd_bus_attach_event(app->user_bus, app->event, 0);
        if (r < 0) {
            app_log(app, "Warning: could not attach user D-Bus to event loop: %s", strerror(-r));
            app->user_bus = sd_bus_unref(app->user_bus);
        }
    }

    r = sd_bus_add_match(
        app->system_bus,
        &app->properties_slot,
        "type='signal',sender='org.bluez',interface='org.freedesktop.DBus.Properties',member='PropertiesChanged'",
        on_properties_changed,
        app);
    if (r < 0)
        return r;

    r = sd_bus_add_match(
        app->system_bus,
        &app->interfaces_slot,
        "type='signal',sender='org.bluez',interface='org.freedesktop.DBus.ObjectManager',member='InterfacesAdded'",
        on_interfaces_added,
        app);
    if (r < 0)
        return r;

    r = sd_bus_add_match(
        app->system_bus,
        &app->sleep_slot,
        "type='signal',sender='org.freedesktop.login1',path='/org/freedesktop/login1',interface='org.freedesktop.login1.Manager',member='PrepareForSleep'",
        on_prepare_for_sleep,
        app);
    if (r < 0)
        return r;

    r = sd_bus_add_match(
        app->system_bus,
        &app->bluez_owner_slot,
        "type='signal',sender='org.freedesktop.DBus',path='/org/freedesktop/DBus',interface='org.freedesktop.DBus',member='NameOwnerChanged',arg0='org.bluez'",
        on_bluez_owner_changed,
        app);
    if (r < 0)
        return r;

    r = sd_bus_add_match(
        app->system_bus,
        &app->unlock_slot,
        "type='signal',sender='org.freedesktop.login1',interface='org.freedesktop.login1.Session',member='Unlock'",
        on_session_unlock,
        app);
    return r;
}

static void app_cleanup(App *app) {
    audio_stop(&app->audio);
    cancel_timer(&app->reconnect_timer);
    cancel_timer(&app->ensure_timer);
    cancel_timer(&app->connect_timer);
    app->xremap_slot = sd_bus_slot_unref(app->xremap_slot);
    app->connect_slot = sd_bus_slot_unref(app->connect_slot);
    app->bluez_owner_slot = sd_bus_slot_unref(app->bluez_owner_slot);
    app->unlock_slot = sd_bus_slot_unref(app->unlock_slot);
    app->sleep_slot = sd_bus_slot_unref(app->sleep_slot);
    app->interfaces_slot = sd_bus_slot_unref(app->interfaces_slot);
    app->properties_slot = sd_bus_slot_unref(app->properties_slot);
    app->user_bus = sd_bus_flush_close_unref(app->user_bus);
    app->system_bus = sd_bus_flush_close_unref(app->system_bus);
    app->event = sd_event_unref(app->event);
}

static int run_check(App *app) {
    bool connected = false;
    int r = is_connected(app, &connected);
    if (r < 0) {
        fprintf(stderr, "BlueZ target check failed: %s\n", strerror(-r));
        return 1;
    }
    printf("keyboard_path=%s\n", app->keyboard_path);
    printf("keyboard_connected=%s\n", connected ? "yes" : "no");
    printf("xremap_attached=%s\n", connected && is_xremap_attached(app) ? "yes" : "no");
    printf("system_bus=ok\n");
    printf("user_bus=%s\n", app->user_bus ? "ok" : "unavailable");
    return 0;
}

int main(int argc, char **argv) {
    if (argc == 2 && (!strcmp(argv[1], "--audio-list") || !strcmp(argv[1], "--audio-selected"))) {
        AudioReconnect audio = {0};
        int r = audio_paths(&audio);
        if (r >= 0) r = sd_bus_open_system(&audio.bus);
        if (r < 0) { fprintf(stderr, "Bluetooth inventory: %s\n", strerror(-r)); return 1; }
        int rc = audio_list(&audio, !strcmp(argv[1], "--audio-selected"));
        sd_bus_flush_close_unref(audio.bus);
        return rc;
    }
    App app = {
        .retry_interval = 2,
    };

    if (setup_log_path(&app) < 0) {
        fprintf(stderr, "bt-keyboard-reconnect: could not initialize log path\n");
        return 1;
    }

    int r = setup_buses(&app);
    if (r < 0) {
        fprintf(stderr, "bt-keyboard-reconnect: D-Bus setup failed: %s\n", strerror(-r));
        app_cleanup(&app);
        return 1;
    }

    discover_keyboard_path(&app);

    if (argc == 2 && strcmp(argv[1], "--check") == 0) {
        int rc = run_check(&app);
        app_cleanup(&app);
        return rc;
    }
    if (argc != 1) {
        fprintf(stderr, "usage: %s [--check]\n", argv[0]);
        app_cleanup(&app);
        return 2;
    }

    bool connected = false;
    if (is_connected(&app, &connected) >= 0 && connected) {
        app_log(&app, "Keyboard already connected at startup.");
        schedule_ensure_xremap(&app, 1);
    } else {
        app_log(&app, "Keyboard not connected at startup. Attempting initial connect...");
        if (connect_once(&app) <= 0)
            schedule_reconnect(&app, 5);
    }

    r = app.user_bus ? audio_start(&app.audio, app.event, app.system_bus) : -ENOTCONN;
    if (r >= 0)
        r = sd_bus_request_name(app.user_bus, "org.local.BluetoothAudioReconnect", 0);
    if (r < 0) {
        audio_stop(&app.audio);
        app_log(&app, "Audio reconnect initialization failed: %s", strerror(-r));
    } else {
        app_log(&app, "Selected audio reconnect policy active.");
    }
    r = sd_event_loop(app.event);
    if (r < 0)
        app_log(&app, "Event loop ended with error: %s", strerror(-r));

    app_cleanup(&app);
    return r < 0 ? 1 : 0;
}
