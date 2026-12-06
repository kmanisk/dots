#include <stddef.h>
#include <stdint.h>

#include "jni.h"
#include "zygisk.hpp"

#define LOG_TAG "WaydroidGPhotosPixel"
#define LOGI(...) __android_log_print(ANDROID_LOG_INFO, LOG_TAG, __VA_ARGS__)
#define LOGD(...) do { if (g_verbose > 0) __android_log_print(ANDROID_LOG_DEBUG, LOG_TAG, __VA_ARGS__); } while (0)
#define LOGW(...) __android_log_print(ANDROID_LOG_WARN, LOG_TAG, __VA_ARGS__)

#define PHOTOS_PACKAGE "com.google.android.apps.photos"
#define MOD_DIR "/data/adb/modules/waydroid_gphotos_pixel"
#define PROP_FILE_PATH MOD_DIR "/pixel.prop"
#define CUSTOM_PROP_FILE_PATH MOD_DIR "/custom.pixel.prop"

#define MAX_KV 64
#define MAX_KEY_LEN 96
#define MAX_VAL_LEN 192
#define MAX_CFG_BYTES 16384

namespace {

struct KvPair {
    char key[MAX_KEY_LEN];
    char val[MAX_VAL_LEN];
};

static int g_verbose = 0;
static KvPair g_build_fields[MAX_KV];
static int g_build_count = 0;
static KvPair g_sys_props[MAX_KV];
static int g_prop_count = 0;

static bool ends_with(const char *str, const char *suffix) {
    if (!str || !suffix) return false;
    size_t slen = strlen(str);
    size_t suflen = strlen(suffix);
    if (suflen > slen) return false;
    return strcmp(str + (slen - suflen), suffix) == 0;
}

static bool starts_with(const char *str, const char *prefix) {
    if (!str || !prefix) return false;
    size_t plen = strlen(prefix);
    return strncmp(str, prefix, plen) == 0;
}

static void copy_str(char *dst, size_t cap, const char *src) {
    if (!dst || cap == 0) return;
    if (!src) {
        dst[0] = '\0';
        return;
    }
    size_t i = 0;
    while (i + 1 < cap && src[i] != '\0') {
        dst[i] = src[i];
        i++;
    }
    dst[i] = '\0';
}

static void trim_inplace(char *s) {
    if (!s) return;
    size_t len = strlen(s);
    size_t start = 0;
    while (start < len && (s[start] == ' ' || s[start] == '\t' || s[start] == '\r' || s[start] == '\n')) {
        start++;
    }
    size_t end = len;
    while (end > start && (s[end - 1] == ' ' || s[end - 1] == '\t' || s[end - 1] == '\r' || s[end - 1] == '\n')) {
        end--;
    }
    size_t new_len = end - start;
    if (start > 0 && new_len > 0) {
        for (size_t i = 0; i < new_len; i++) {
            s[i] = s[start + i];
        }
    }
    s[new_len] = '\0';
}

static bool has_char(const char *s, char c) {
    if (!s) return false;
    for (; *s != '\0'; s++) {
        if (*s == c) return true;
    }
    return false;
}

static void set_kv(KvPair *arr, int &count, const char *k, const char *v) {
    if (!k || !v || k[0] == '\0') return;
    for (int i = 0; i < count; i++) {
        if (strcmp(arr[i].key, k) == 0) {
            copy_str(arr[i].val, MAX_VAL_LEN, v);
            return;
        }
    }
    if (count < MAX_KV) {
        copy_str(arr[count].key, MAX_KEY_LEN, k);
        copy_str(arr[count].val, MAX_VAL_LEN, v);
        count++;
    }
}

static void load_defaults() {
    g_verbose = 0;
    g_build_count = 0;
    g_prop_count = 0;

    /* 2016 Pixel XL (marlin) defaults; keep Android 13 SDK_INT/RELEASE intact */
    set_kv(g_build_fields, g_build_count, "BRAND", "google");
    set_kv(g_build_fields, g_build_count, "MANUFACTURER", "Google");
    set_kv(g_build_fields, g_build_count, "MODEL", "Pixel XL");
    set_kv(g_build_fields, g_build_count, "PRODUCT", "marlin");
    set_kv(g_build_fields, g_build_count, "DEVICE", "marlin");
    set_kv(g_build_fields, g_build_count, "HARDWARE", "marlin");
    set_kv(g_build_fields, g_build_count, "BOARD", "marlin");
    set_kv(g_build_fields, g_build_count, "FINGERPRINT",
           "google/marlin/marlin:10/QP1A.191005.007.A3/5972272:user/release-keys");
    set_kv(g_build_fields, g_build_count, "ID", "QP1A.191005.007.A3");
    set_kv(g_build_fields, g_build_count, "DISPLAY", "QP1A.191005.007.A3");
    set_kv(g_build_fields, g_build_count, "TAGS", "release-keys");
    set_kv(g_build_fields, g_build_count, "TYPE", "user");

    set_kv(g_sys_props, g_prop_count, "ro.product.brand", "google");
    set_kv(g_sys_props, g_prop_count, "ro.product.manufacturer", "Google");
    set_kv(g_sys_props, g_prop_count, "ro.product.model", "Pixel XL");
    set_kv(g_sys_props, g_prop_count, "ro.product.name", "marlin");
    set_kv(g_sys_props, g_prop_count, "ro.product.device", "marlin");
    set_kv(g_sys_props, g_prop_count, "ro.product.board", "marlin");
    set_kv(g_sys_props, g_prop_count, "ro.hardware", "marlin");
    set_kv(g_sys_props, g_prop_count, "ro.build.product", "marlin");
    set_kv(g_sys_props, g_prop_count, "ro.build.fingerprint",
           "google/marlin/marlin:10/QP1A.191005.007.A3/5972272:user/release-keys");
    set_kv(g_sys_props, g_prop_count, "ro.build.tags", "release-keys");
    set_kv(g_sys_props, g_prop_count, "ro.build.type", "user");
    set_kv(g_sys_props, g_prop_count, "*.product.brand", "google");
    set_kv(g_sys_props, g_prop_count, "*.product.manufacturer", "Google");
    set_kv(g_sys_props, g_prop_count, "*.product.model", "Pixel XL");
    set_kv(g_sys_props, g_prop_count, "*.product.name", "marlin");
    set_kv(g_sys_props, g_prop_count, "*.product.device", "marlin");
    set_kv(g_sys_props, g_prop_count, "*.build.fingerprint",
           "google/marlin/marlin:10/QP1A.191005.007.A3/5972272:user/release-keys");
}

static void parse_config(char *buf, size_t len) {
    if (!buf || len == 0) return;
    size_t pos = 0;
    while (pos < len) {
        size_t line_start = pos;
        while (pos < len && buf[pos] != '\n') pos++;
        char saved = buf[pos];
        buf[pos] = '\0';
        char *line = buf + line_start;
        trim_inplace(line);
        if (line[0] != '\0' && line[0] != '#') {
            /* Strip inline comment */
            for (char *p = line; *p != '\0'; p++) {
                if (*p == '#') {
                    *p = '\0';
                    break;
                }
            }
            char *eq = nullptr;
            for (char *p = line; *p != '\0'; p++) {
                if (*p == '=') {
                    eq = p;
                    break;
                }
            }
            if (eq != nullptr) {
                *eq = '\0';
                char *key = line;
                char *val = eq + 1;
                trim_inplace(key);
                trim_inplace(val);
                if (strcmp(key, "verboseLogs") == 0) {
                    g_verbose = (val[0] >= '0' && val[0] <= '9') ? (val[0] - '0') : 0;
                } else if (key[0] != '\0' && val[0] != '\0') {
                    if (has_char(key, '.') || has_char(key, '*')) {
                        set_kv(g_sys_props, g_prop_count, key, val);
                    } else {
                        set_kv(g_build_fields, g_build_count, key, val);
                    }
                }
            }
        }
        if (saved == '\0') break;
        pos++;
    }
}

static const char *lookup_spoof_prop(const char *name) {
    if (!name || name[0] == '\0') return nullptr;
    for (int i = 0; i < g_prop_count; i++) {
        if (strcmp(g_sys_props[i].key, name) == 0) {
            return g_sys_props[i].val;
        }
    }
    for (int i = 0; i < g_prop_count; i++) {
        if (g_sys_props[i].key[0] == '*' && ends_with(name, g_sys_props[i].key + 1)) {
            return g_sys_props[i].val;
        }
    }
    return nullptr;
}

static bool write_all(int fd, const void *buf, size_t len) {
    const uint8_t *p = static_cast<const uint8_t *>(buf);
    while (len > 0) {
        long n = write(fd, p, len);
        if (n <= 0) {
            if (n < 0 && *__errno() == EINTR) continue;
            return false;
        }
        p += n;
        len -= static_cast<size_t>(n);
    }
    return true;
}

static bool read_all(int fd, void *buf, size_t len) {
    uint8_t *p = static_cast<uint8_t *>(buf);
    while (len > 0) {
        long n = read(fd, p, len);
        if (n <= 0) {
            if (n < 0 && *__errno() == EINTR) continue;
            return false;
        }
        p += n;
        len -= static_cast<size_t>(n);
    }
    return true;
}

/* Native SystemProperties hooks */
static void (*orig_prop_read_callback)(const prop_info *, prop_read_cb, void *) = nullptr;
static int (*orig_prop_get)(const char *, char *) = nullptr;

struct PropCtx {
    prop_read_cb orig_cb;
    void *orig_cookie;
};

static void prop_trampoline(void *ctx_ptr, const char *name, const char *value, uint32_t serial) {
    auto *ctx = static_cast<PropCtx *>(ctx_ptr);
    const char *spoofed = lookup_spoof_prop(name);
    if (spoofed && value && strcmp(spoofed, value) != 0) {
        LOGD("prop[%s]: %s -> %s", name, value, spoofed);
    }
    ctx->orig_cb(ctx->orig_cookie, name, spoofed ? spoofed : value, serial);
}

static void my_prop_read_callback(const prop_info *pi, prop_read_cb cb, void *cookie) {
    if (!pi || !cb) {
        if (orig_prop_read_callback) orig_prop_read_callback(pi, cb, cookie);
        return;
    }
    PropCtx ctx{cb, cookie};
    orig_prop_read_callback(pi, prop_trampoline, &ctx);
}

static int my_prop_get(const char *name, char *value) {
    const char *spoofed = lookup_spoof_prop(name);
    if (spoofed && value) {
        size_t len = strlen(spoofed);
        if (len >= 92) len = 91; /* PROP_VALUE_MAX - 1 */
        memcpy(value, spoofed, len);
        value[len] = '\0';
        LOGD("prop_get[%s] -> %s", name, value);
        return static_cast<int>(len);
    }
    return orig_prop_get ? orig_prop_get(name, value) : 0;
}

/* JNI SystemProperties.native_get hooks */
using native_get1_t = jstring (*)(JNIEnv *, jclass, jstring);
using native_get2_t = jstring (*)(JNIEnv *, jclass, jstring, jstring);
static native_get1_t orig_native_get1 = nullptr;
static native_get2_t orig_native_get2 = nullptr;

static jstring my_native_get1(JNIEnv *env, jclass clazz, jstring keyObj) {
    if (keyObj) {
        const char *k = env->GetStringUTFChars(keyObj, nullptr);
        if (k) {
            const char *spoofed = lookup_spoof_prop(k);
            if (spoofed) {
                LOGD("SystemProperties.get(%s) -> %s", k, spoofed);
                env->ReleaseStringUTFChars(keyObj, k);
                return env->NewStringUTF(spoofed);
            }
            env->ReleaseStringUTFChars(keyObj, k);
        }
    }
    return orig_native_get1 ? orig_native_get1(env, clazz, keyObj) : env->NewStringUTF("");
}

static jstring my_native_get2(JNIEnv *env, jclass clazz, jstring keyObj, jstring defObj) {
    if (keyObj) {
        const char *k = env->GetStringUTFChars(keyObj, nullptr);
        if (k) {
            const char *spoofed = lookup_spoof_prop(k);
            if (spoofed) {
                LOGD("SystemProperties.get(%s, def) -> %s", k, spoofed);
                env->ReleaseStringUTFChars(keyObj, k);
                return env->NewStringUTF(spoofed);
            }
            env->ReleaseStringUTFChars(keyObj, k);
        }
    }
    return orig_native_get2 ? orig_native_get2(env, clazz, keyObj, defObj) : defObj;
}

} // namespace

class WaydroidPhotosModule : public zygisk::ModuleBase {
public:
    void onLoad(zygisk::Api *api, JNIEnv *env) override {
        this->api = api;
        this->env = env;
        this->active = false;
        this->process_name[0] = '\0';
    }

    void preAppSpecialize(zygisk::AppSpecializeArgs *args) override {
        if (!args || !args->nice_name || !args->app_data_dir) {
            api->setOption(zygisk::DLCLOSE_MODULE_LIBRARY);
            return;
        }

        const char *raw_proc = env->GetStringUTFChars(args->nice_name, nullptr);
        const char *raw_dir = env->GetStringUTFChars(args->app_data_dir, nullptr);
        if (!raw_proc || !raw_dir) {
            if (raw_proc) env->ReleaseStringUTFChars(args->nice_name, raw_proc);
            if (raw_dir) env->ReleaseStringUTFChars(args->app_data_dir, raw_dir);
            api->setOption(zygisk::DLCLOSE_MODULE_LIBRARY);
            return;
        }

        bool is_photos_dir = ends_with(raw_dir, "/" PHOTOS_PACKAGE);
        bool is_photos_proc = (strcmp(raw_proc, PHOTOS_PACKAGE) == 0) ||
                              starts_with(raw_proc, PHOTOS_PACKAGE ":");
        if (is_photos_dir && is_photos_proc) {
            copy_str(this->process_name, sizeof(this->process_name), raw_proc);
        }

        env->ReleaseStringUTFChars(args->nice_name, raw_proc);
        env->ReleaseStringUTFChars(args->app_data_dir, raw_dir);

        if (!is_photos_dir || !is_photos_proc) {
            api->setOption(zygisk::DLCLOSE_MODULE_LIBRARY);
            return;
        }

        /* IMPORTANT FOR WAYDROID MAGISK DELTA:
         * Never call api->setOption(zygisk::FORCE_DENYLIST_UNMOUNT).
         * Magisk Delta's hidelist/revert_unmount fails process attach in Waydroid LXC.
         */
        this->active = true;
        load_defaults();

        int fd = api->connectCompanion();
        if (fd >= 0) {
            uint32_t cfg_len = 0;
            if (read_all(fd, &cfg_len, sizeof(cfg_len)) && cfg_len > 0 && cfg_len <= MAX_CFG_BYTES) {
                char *cfg = static_cast<char *>(malloc(cfg_len + 1));
                if (cfg) {
                    if (read_all(fd, cfg, cfg_len)) {
                        cfg[cfg_len] = '\0';
                        parse_config(cfg, cfg_len);
                    }
                    free(cfg);
                }
            }
            close(fd);
        }
    }

    void postAppSpecialize(const zygisk::AppSpecializeArgs *) override {
        if (!this->active) return;

        spoof_build_fields();
        install_property_hooks();
        verify_runtime_readback();

        const char *model = "Pixel XL";
        const char *device = "marlin";
        for (int i = 0; i < g_build_count; i++) {
            if (strcmp(g_build_fields[i].key, "MODEL") == 0) model = g_build_fields[i].val;
            if (strcmp(g_build_fields[i].key, "DEVICE") == 0) device = g_build_fields[i].val;
        }
        LOGI("Active in %s (model=%s, device=%s, build_fields=%d, sys_props=%d)",
             this->process_name, model, device, g_build_count, g_prop_count);
    }

    void preServerSpecialize(zygisk::ServerSpecializeArgs *) override {
        api->setOption(zygisk::DLCLOSE_MODULE_LIBRARY);
    }

private:
    zygisk::Api *api = nullptr;
    JNIEnv *env = nullptr;
    bool active = false;
    char process_name[128] = {};

    void clear_final_flag(jclass target, jfieldID fid) {
        jobject field_obj = env->ToReflectedField(target, fid, JNI_TRUE);
        if (!field_obj || env->ExceptionCheck()) {
            if (env->ExceptionCheck()) env->ExceptionClear();
            return;
        }
        jclass field_cls = env->GetObjectClass(field_obj);
        if (field_cls && !env->ExceptionCheck()) {
            jfieldID af_fid = env->GetFieldID(field_cls, "accessFlags", "I");
            if (af_fid && !env->ExceptionCheck()) {
                jint flags = env->GetIntField(field_obj, af_fid);
                if (!env->ExceptionCheck()) {
                    env->SetIntField(field_obj, af_fid, flags & ~0x10);
                }
            }
            if (env->ExceptionCheck()) env->ExceptionClear();
            env->DeleteLocalRef(field_cls);
        }
        env->DeleteLocalRef(field_obj);
    }

    void readback_str_field(jclass cls, const char *name, char *out, size_t cap) {
        copy_str(out, cap, "<err>");
        jfieldID fid = env->GetStaticFieldID(cls, name, "Ljava/lang/String;");
        if (!fid || env->ExceptionCheck()) {
            if (env->ExceptionCheck()) env->ExceptionClear();
            return;
        }
        jstring s = static_cast<jstring>(env->GetStaticObjectField(cls, fid));
        if (!s || env->ExceptionCheck()) {
            if (env->ExceptionCheck()) env->ExceptionClear();
            return;
        }
        const char *utf = env->GetStringUTFChars(s, nullptr);
        if (utf) {
            copy_str(out, cap, utf);
            env->ReleaseStringUTFChars(s, utf);
        }
        env->DeleteLocalRef(s);
    }

    void verify_runtime_readback() {
        char rb_model[64] = {};
        char rb_mfr[64] = {};
        char rb_prop[64] = {};
        jboolean has_nexus = JNI_FALSE;

        jclass build_cls = env->FindClass("android/os/Build");
        if (build_cls && !env->ExceptionCheck()) {
            readback_str_field(build_cls, "MODEL", rb_model, sizeof(rb_model));
            readback_str_field(build_cls, "MANUFACTURER", rb_mfr, sizeof(rb_mfr));
            env->DeleteLocalRef(build_cls);
        } else if (env->ExceptionCheck()) {
            env->ExceptionClear();
        }

        jclass sp_cls = env->FindClass("android/os/SystemProperties");
        if (sp_cls && !env->ExceptionCheck()) {
            jmethodID m_get = env->GetStaticMethodID(sp_cls, "get", "(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;");
            if (m_get && !env->ExceptionCheck()) {
                jstring k = env->NewStringUTF("ro.product.model");
                jstring d = env->NewStringUTF("ERR");
                jstring r = static_cast<jstring>(env->CallStaticObjectMethod(sp_cls, m_get, k, d));
                if (r && !env->ExceptionCheck()) {
                    const char *utf = env->GetStringUTFChars(r, nullptr);
                    if (utf) {
                        copy_str(rb_prop, sizeof(rb_prop), utf);
                        env->ReleaseStringUTFChars(r, utf);
                    }
                    env->DeleteLocalRef(r);
                } else if (env->ExceptionCheck()) {
                    env->ExceptionClear();
                }
                if (k) env->DeleteLocalRef(k);
                if (d) env->DeleteLocalRef(d);
            } else if (env->ExceptionCheck()) {
                env->ExceptionClear();
            }
            env->DeleteLocalRef(sp_cls);
        } else if (env->ExceptionCheck()) {
            env->ExceptionClear();
        }

        jclass at_cls = env->FindClass("android/app/ActivityThread");
        if (at_cls && !env->ExceptionCheck()) {
            jmethodID m_pm = env->GetStaticMethodID(at_cls, "getPackageManager", "()Landroid/content/pm/IPackageManager;");
            if (m_pm && !env->ExceptionCheck()) {
                jobject pm = env->CallStaticObjectMethod(at_cls, m_pm);
                if (pm && !env->ExceptionCheck()) {
                    jclass pm_cls = env->FindClass("android/content/pm/IPackageManager");
                    if (pm_cls && !env->ExceptionCheck()) {
                        jmethodID m_hsf = env->GetMethodID(pm_cls, "hasSystemFeature", "(Ljava/lang/String;I)Z");
                        if (m_hsf && !env->ExceptionCheck()) {
                            jstring f = env->NewStringUTF("com.google.android.apps.photos.NEXUS_PRELOAD");
                            has_nexus = env->CallBooleanMethod(pm, m_hsf, f, 0);
                            if (env->ExceptionCheck()) {
                                env->ExceptionClear();
                                has_nexus = JNI_FALSE;
                            }
                            if (f) env->DeleteLocalRef(f);
                        } else if (env->ExceptionCheck()) {
                            env->ExceptionClear();
                        }
                        env->DeleteLocalRef(pm_cls);
                    } else if (env->ExceptionCheck()) {
                        env->ExceptionClear();
                    }
                    env->DeleteLocalRef(pm);
                } else if (env->ExceptionCheck()) {
                    env->ExceptionClear();
                }
            } else if (env->ExceptionCheck()) {
                env->ExceptionClear();
            }
            env->DeleteLocalRef(at_cls);
        } else if (env->ExceptionCheck()) {
            env->ExceptionClear();
        }

        LOGI("Readback in %s: Build.MODEL=%s Build.MANUFACTURER=%s sysprop=%s NEXUS_PRELOAD=%d",
             this->process_name, rb_model, rb_mfr, rb_prop, has_nexus ? 1 : 0);
    }

    void spoof_build_fields() {
        jclass build_cls = env->FindClass("android/os/Build");
        if (!build_cls || env->ExceptionCheck()) {
            if (env->ExceptionCheck()) env->ExceptionClear();
            LOGW("Failed to find android/os/Build");
            return;
        }

        jclass ver_cls = env->FindClass("android/os/Build$VERSION");
        if (env->ExceptionCheck()) {
            env->ExceptionClear();
            ver_cls = nullptr;
        }

        for (int i = 0; i < g_build_count; i++) {
            const char *name = g_build_fields[i].key;
            const char *val = g_build_fields[i].val;

            jclass target = build_cls;
            jfieldID fid = env->GetStaticFieldID(build_cls, name, "Ljava/lang/String;");
            if (env->ExceptionCheck()) {
                env->ExceptionClear();
                fid = nullptr;
            }
            if (!fid && ver_cls) {
                fid = env->GetStaticFieldID(ver_cls, name, "Ljava/lang/String;");
                if (env->ExceptionCheck()) {
                    env->ExceptionClear();
                    fid = nullptr;
                }
                if (fid) target = ver_cls;
            }
            if (!fid) {
                LOGD("Skipping unknown Build field: %s", name);
                continue;
            }

            clear_final_flag(target, fid);

            jstring jval = env->NewStringUTF(val);
            if (!jval || env->ExceptionCheck()) {
                if (env->ExceptionCheck()) env->ExceptionClear();
                continue;
            }
            env->SetStaticObjectField(target, fid, jval);
            if (env->ExceptionCheck()) {
                env->ExceptionClear();
                LOGW("Failed setting Build.%s", name);
            } else {
                LOGD("Build.%s -> %s", name, val);
            }
            env->DeleteLocalRef(jval);
        }

        if (ver_cls) env->DeleteLocalRef(ver_cls);
        env->DeleteLocalRef(build_cls);
    }

    void install_property_hooks() {
        JNINativeMethod methods[] = {
            {"native_get", "(Ljava/lang/String;)Ljava/lang/String;", reinterpret_cast<void *>(my_native_get1)},
            {"native_get", "(Ljava/lang/String;Ljava/lang/String;)Ljava/lang/String;", reinterpret_cast<void *>(my_native_get2)},
        };
        api->hookJniNativeMethods(env, "android/os/SystemProperties", methods, 2);
        orig_native_get1 = reinterpret_cast<native_get1_t>(methods[0].fnPtr);
        orig_native_get2 = reinterpret_cast<native_get2_t>(methods[1].fnPtr);
        if (env->ExceptionCheck()) env->ExceptionClear();

        api->pltHookRegister(".*\\.so$", "__system_property_read_callback",
                             reinterpret_cast<void *>(my_prop_read_callback),
                             reinterpret_cast<void **>(&orig_prop_read_callback));
        api->pltHookRegister(".*\\.so$", "__system_property_get",
                             reinterpret_cast<void *>(my_prop_get),
                             reinterpret_cast<void **>(&orig_prop_get));
        api->pltHookExclude(".*/libc\\.so$", nullptr);
        if (!api->pltHookCommit()) {
            LOGW("pltHookCommit returned false");
        }
    }
};

static void companion_handler(int client_fd) {
    int fd = open(CUSTOM_PROP_FILE_PATH, O_RDONLY);
    if (fd < 0) fd = open(PROP_FILE_PATH, O_RDONLY);

    uint32_t total = 0;
    char *buf = nullptr;
    if (fd >= 0) {
        buf = static_cast<char *>(malloc(MAX_CFG_BYTES));
        if (buf) {
            while (total < MAX_CFG_BYTES) {
                long n = read(fd, buf + total, MAX_CFG_BYTES - total);
                if (n <= 0) {
                    if (n < 0 && *__errno() == EINTR) continue;
                    break;
                }
                total += static_cast<uint32_t>(n);
            }
        }
        close(fd);
    }

    write_all(client_fd, &total, sizeof(total));
    if (total > 0 && buf) {
        write_all(client_fd, buf, total);
    }
    if (buf) free(buf);
}

REGISTER_ZYGISK_MODULE(WaydroidPhotosModule)
REGISTER_ZYGISK_COMPANION(companion_handler)
