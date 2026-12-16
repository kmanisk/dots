/* Audio reconnect companion for the existing native keyboard service.
 * Never modifies trust, pairing, selection, or block state. */
#ifndef BT_AUDIO_RECONNECT_H
#define BT_AUDIO_RECONNECT_H
#include <sys/file.h>
#include <sys/inotify.h>
#include <sys/stat.h>
#include <ctype.h>
#include <strings.h>

#define AUDIO_MAX 64
#define AUDIO_PATH 256
#define AUDIO_USEC 1000000ULL
#define AUDIO_RETRY_MAX_STAGE 7U

typedef struct AudioDevice {
    char path[AUDIO_PATH], address[18], name[256], adapter[AUDIO_PATH];
    bool paired, trusted, blocked, connected, audio, powered, selected;
    bool hid, resolved;
    char device_name[256];
} AudioDevice;

typedef struct AudioRetry {
    char path[AUDIO_PATH];
    uint64_t due;
    unsigned stage;
} AudioRetry;

typedef struct AudioReconnect {
    sd_event *event;
    sd_bus *bus;
    sd_bus_slot *props, *added, *removed, *owner, *call;
    sd_event_source *timer, *watch;
    AudioRetry retry[AUDIO_MAX];
    size_t count;
    char directory[4096], selection[4096], lock[4096], pending[AUDIO_PATH];
    uint64_t wake;
    bool peer_connected, suspended, owner_absent;
    const bool *keyboard_busy;
} AudioReconnect;

static bool audio_uuid(const char *s) {
    static const char *const ids[] = {"0000110a","0000110b","0000110d","0000111e","00001108"};
    for (size_t i=0;i<sizeof(ids)/sizeof(ids[0]);i++)
        if (!strncasecmp(s,ids[i],8)) return true;
    return false;
}

static int audio_read_string(sd_bus_message *m, char *out, size_t size, const char *type) {
    const char *v=NULL;
    int r=sd_bus_message_enter_container(m,'v',type);
    if(r<=0) return r<0?r:-EBADMSG;
    if((r=sd_bus_message_read(m,type,&v))<0) return r;
    if(v) snprintf(out,size,"%s",v);
    return sd_bus_message_exit_container(m);
}

static int audio_read_bool(sd_bus_message *m, bool *out) {
    int v=0,r=sd_bus_message_enter_container(m,'v',"b");
    if(r<=0) return r<0?r:-EBADMSG;
    if((r=sd_bus_message_read(m,"b",&v))<0) return r;
    *out=!!v;
    return sd_bus_message_exit_container(m);
}

static int audio_props(sd_bus_message *m, AudioDevice *d) {
    int r=sd_bus_message_enter_container(m,'a',"{sv}");
    if(r<=0) return r<0?r:-EBADMSG;
    while((r=sd_bus_message_enter_container(m,'e',"sv"))>0) {
        const char *key=NULL;
        if((r=sd_bus_message_read(m,"s",&key))<0) return r;
        if(!strcmp(key,"Address")) r=audio_read_string(m,d->address,sizeof(d->address),"s");
        else if(!strcmp(key,"Alias")) r=audio_read_string(m,d->name,sizeof(d->name),"s");
        else if(!strcmp(key,"Name")) r=audio_read_string(m,d->device_name,sizeof(d->device_name),"s");
        else if(!strcmp(key,"ServicesResolved")) r=audio_read_bool(m,&d->resolved);
        else if(!strcmp(key,"Adapter")) r=audio_read_string(m,d->adapter,sizeof(d->adapter),"o");
        else if(!strcmp(key,"Paired")) r=audio_read_bool(m,&d->paired);
        else if(!strcmp(key,"Trusted")) r=audio_read_bool(m,&d->trusted);
        else if(!strcmp(key,"Blocked")) r=audio_read_bool(m,&d->blocked);
        else if(!strcmp(key,"Connected")) r=audio_read_bool(m,&d->connected);
        else if(!strcmp(key,"Icon")) {
            char icon[80]={0};
            r=audio_read_string(m,icon,sizeof(icon),"s");
            d->audio |= !strncmp(icon,"audio-",6);
        } else if(!strcmp(key,"Class")) {
            uint32_t cls=0;
            if((r=sd_bus_message_enter_container(m,'v',"u"))>0 &&
               (r=sd_bus_message_read(m,"u",&cls))>0) {
                d->audio |= ((cls>>8)&31)==4;
                r=sd_bus_message_exit_container(m);
            }
        } else if(!strcmp(key,"UUIDs")) {
            if((r=sd_bus_message_enter_container(m,'v',"as"))<=0) return r<0?r:-EBADMSG;
            if((r=sd_bus_message_enter_container(m,'a',"s"))<=0) return r<0?r:-EBADMSG;
            const char *u;
            while((r=sd_bus_message_read(m,"s",&u))>0) {
                d->audio |= audio_uuid(u);
                d->hid |= !strcasecmp(u,"00001812-0000-1000-8000-00805f9b34fb") ||
                          !strcasecmp(u,"00001124-0000-1000-8000-00805f9b34fb");
            }
            if(r<0 || (r=sd_bus_message_exit_container(m))<0) return r;
            r=sd_bus_message_exit_container(m);
        } else r=sd_bus_message_skip(m,"v");
        if(r<0 || (r=sd_bus_message_exit_container(m))<0) return r;
    }
    return r<0?r:sd_bus_message_exit_container(m);
}

static int audio_paths(AudioReconnect *a) {
    const char *home=getenv("HOME"), *cfg=getenv("XDG_CONFIG_HOME"), *run=getenv("XDG_RUNTIME_DIR");
    if(!home || !*home || !run || !*run) return -EINVAL;
    int n=cfg&&*cfg?snprintf(a->directory,sizeof(a->directory),"%s/bt-autoconnect",cfg):
        snprintf(a->directory,sizeof(a->directory),"%s/.config/bt-autoconnect",home);
    if(n<0 || (size_t)n>=sizeof(a->directory)) return -ENAMETOOLONG;
    n=snprintf(a->selection,sizeof(a->selection),"%s/selection.txt",a->directory);
    if(n<0 || (size_t)n>=sizeof(a->selection)) return -ENAMETOOLONG;
    n=snprintf(a->lock,sizeof(a->lock),"%s/bt-audio-selection.lock",run);
    return n<0 || (size_t)n>=sizeof(a->lock)?-ENAMETOOLONG:0;
}

static int audio_selection(AudioReconnect *a, AudioDevice *d, size_t count) {
    FILE *f=fopen(a->selection,"re");
    if(!f) {
        if(errno!=ENOENT) return -errno; /* fail closed */
        for(size_t i=0;i<count;i++) d[i].selected=true;
        return 0;
    }
    char *line=NULL; size_t cap=0;
    while(getline(&line,&cap,f)>=0) {
        char *comment=strchr(line,'#'); if(comment)*comment=0;
        char *s=line; while(isspace((unsigned char)*s))s++;
        size_t len=strlen(s); while(len && isspace((unsigned char)s[len-1]))s[--len]=0;
        if(len!=17)continue;
        for(size_t i=0;i<count;i++) if(!strcasecmp(s,d[i].address))d[i].selected=true;
    }
    int result=ferror(f)?-EIO:0;
    free(line);fclose(f);
    return result;
}

/* Unknown transport states are conservatively treated as busy. */
static bool audio_transport_busy(const char *state) {
    return strcmp(state,"idle")!=0;
}

static bool audio_outgoing_allowed(bool busy,bool peer_connected) {
    return !busy && !peer_connected;
}

static unsigned audio_retry_delay(unsigned stage,bool peer_connected) {
    static const unsigned delays[]={2,4,8,15,30,60,120,300};
    if(peer_connected)return 60;
    return delays[stage>AUDIO_RETRY_MAX_STAGE?AUDIO_RETRY_MAX_STAGE:stage];
}

static int audio_transport_props(sd_bus_message *m,bool *busy) {
    char state[32]={0};
    int r=sd_bus_message_enter_container(m,'a',"{sv}");
    if(r<=0)return r<0?r:-EBADMSG;
    while((r=sd_bus_message_enter_container(m,'e',"sv"))>0) {
        const char *key=NULL;
        if((r=sd_bus_message_read(m,"s",&key))<0)return r;
        if(!strcmp(key,"State"))r=audio_read_string(m,state,sizeof(state),"s");
        else r=sd_bus_message_skip(m,"v");
        if(r<0||(r=sd_bus_message_exit_container(m))<0)return r;
    }
    if(r<0)return r;
    *busy |= audio_transport_busy(state);
    return sd_bus_message_exit_container(m);
}

/* One ObjectManager snapshot; no inquiry, discovery, or RF polling. */
static int audio_snapshot(AudioReconnect *a, AudioDevice *devices, size_t *count,bool *busy) {
    sd_bus_message *req=NULL,*m=NULL;
    sd_bus_error err=SD_BUS_ERROR_NULL;
    *count=0;
    if(busy)*busy=false;
    int r=sd_bus_message_new_method_call(a->bus,&req,"org.bluez","/",
            "org.freedesktop.DBus.ObjectManager","GetManagedObjects");
    if(r>=0)r=sd_bus_call(a->bus,req,AUDIO_USEC,&err,&m);
    sd_bus_message_unref(req);sd_bus_error_free(&err);
    if(r<0)goto done;
    r=sd_bus_message_enter_container(m,'a',"{oa{sa{sv}}}");
    if(r<=0){r=r<0?r:-EBADMSG;goto done;}
    while((r=sd_bus_message_enter_container(m,'e',"oa{sa{sv}}"))>0) {
        const char *path=NULL;
        if((r=sd_bus_message_read(m,"o",&path))<0)goto done;
        if((r=sd_bus_message_enter_container(m,'a',"{sa{sv}}"))<=0){r=r<0?r:-EBADMSG;goto done;}
        while((r=sd_bus_message_enter_container(m,'e',"sa{sv}"))>0) {
            const char *iface=NULL;
            if((r=sd_bus_message_read(m,"s",&iface))<0)goto done;
            if(!strcmp(iface,"org.bluez.Device1")) {
                AudioDevice dev={0};
                snprintf(dev.path,sizeof(dev.path),"%s",path);
                if((r=audio_props(m,&dev))<0)goto done;
                if(dev.paired&&dev.audio&&dev.address[0]&&*count<AUDIO_MAX) {
                    devices[(*count)++]=dev;
                }
            } else if(busy&&!strcmp(iface,"org.bluez.MediaTransport1")) {
                if((r=audio_transport_props(m,busy))<0)goto done;
            } else if((r=sd_bus_message_skip(m,"a{sv}"))<0)goto done;
            if((r=sd_bus_message_exit_container(m))<0)goto done;
        }
        if(r<0||(r=sd_bus_message_exit_container(m))<0||
           (r=sd_bus_message_exit_container(m))<0)goto done;
    }
    if(r<0)goto done;
    r=audio_selection(a,devices,*count);
    if(r<0)goto done;
    for(size_t i=0;i<*count;i++) {
        AudioDevice *d=&devices[i];
        int powered=0;
        if(d->adapter[0]&&sd_bus_get_property_trivial(a->bus,"org.bluez",d->adapter,
            "org.bluez.Adapter1","Powered",NULL,'b',&powered)>=0)d->powered=!!powered;
        for(char *p=d->name;*p;p++)if(*p=='\t'||*p=='\n'||*p=='\r')*p=' ';
        if(!d->name[0])snprintf(d->name,sizeof(d->name),"%s",d->address);
    }
done:
    sd_bus_message_unref(m);
    return r<0?r:0;
}

static bool audio_eligible(const AudioDevice *d) {
    return d->paired&&d->audio&&d->trusted&&!d->blocked&&!d->connected&&d->powered&&d->selected;
}

static int audio_list(AudioReconnect *a, bool selected_only) {
    AudioDevice devices[AUDIO_MAX]={0};size_t count;
    int r=audio_snapshot(a,devices,&count,NULL);
    if(r<0){fprintf(stderr,"Bluetooth audio inventory: %s\n",strerror(-r));return 1;}
    for(size_t i=0;i<count;i++) {
        AudioDevice *d=&devices[i];
        if(selected_only){if(d->selected)puts(d->address);}
        else printf("%s\t%s\t%s\t%s\n",d->address,d->name,d->blocked?"yes":"no",d->connected?"yes":"no");
    }
    return 0;
}

static int audio_tick(sd_event_source *,uint64_t,void *);
static int audio_schedule(AudioReconnect *a,uint64_t delay) {
    if(!a->event||a->suspended||a->owner_absent)return 0;
    uint64_t now;int r=sd_event_now(a->event,CLOCK_MONOTONIC,&now);
    if(r<0)return r;
    uint64_t due=now+delay;
    if(a->wake&&a->wake<=due)return 0;
    if(!a->timer)r=sd_event_add_time(a->event,&a->timer,CLOCK_MONOTONIC,due,100000,audio_tick,a);
    else r=sd_event_source_set_time(a->timer,due);
    if(r<0)return r;
    r=sd_event_source_set_enabled(a->timer,SD_EVENT_ONESHOT);
    if(r>=0)a->wake=due;
    return r;
}

static int audio_reply(sd_bus_message *m,void *userdata,sd_bus_error *error) {
    AudioReconnect *a=userdata;
    if (!sd_bus_message_is_method_error(m, NULL) && !(error && sd_bus_error_is_set(error))) {
        fprintf(stdout, "Audio reconnect completed: %s\n", a->pending);
        fflush(stdout);
    }
    a->call=sd_bus_slot_unref(a->call);
    uint64_t now=0;
    sd_event_now(a->event,CLOCK_MONOTONIC,&now);
    for(size_t i=0;i<a->count;i++) {
        AudioRetry *r=&a->retry[i];
        if(strcmp(r->path,a->pending))continue;
        r->due=now+audio_retry_delay(r->stage,a->peer_connected)*AUDIO_USEC;
        if(r->stage<AUDIO_RETRY_MAX_STAGE)r->stage++;
    }
    a->pending[0]=0;
    audio_schedule(a,200000);
    return 0;
}

static int audio_tick(sd_event_source *s,uint64_t usec,void *userdata) {
    (void)s;(void)usec;
    AudioReconnect *a=userdata;
    a->wake=0;
    if(a->suspended||a->owner_absent||a->call)return 0;
    if(a->keyboard_busy&&*a->keyboard_busy){audio_schedule(a,5*AUDIO_USEC);return 0;}
    /* Do not race picker or shortcut state changes. */
    int lock=open(a->lock,O_CREAT|O_RDWR|O_CLOEXEC|O_NOFOLLOW,0600);
    if(lock<0||flock(lock,LOCK_EX|LOCK_NB)<0) {
        if(lock>=0)close(lock);
        audio_schedule(a,AUDIO_USEC);
        return 0;
    }
    AudioDevice devices[AUDIO_MAX]={0};size_t n=0;
    bool busy=false,peer_connected=false;
    int status=audio_snapshot(a,devices,&n,&busy);
    if(status<0){close(lock);audio_schedule(a,5*AUDIO_USEC);return 0;}
    for(size_t i=0;i<n;i++)peer_connected |= devices[i].connected;
    uint64_t now=0;sd_event_now(a->event,CLOCK_MONOTONIC,&now);
    AudioRetry next[AUDIO_MAX]={0};size_t count=0;size_t choice=AUDIO_MAX;
    uint64_t earliest=UINT64_MAX;
    for(size_t i=0;i<n;i++) {
        if(!audio_eligible(&devices[i]))continue;
        AudioRetry *r=&next[count];
        memcpy(r->path,devices[i].path,sizeof(r->path));
        r->due=now+(peer_connected?60*AUDIO_USEC:0);
        for(size_t j=0;j<a->count;j++)
            if(!strcmp(a->retry[j].path,r->path)){*r=a->retry[j];break;}
        /* On peer connection/disconnection, rebase old retry deadlines. */
        if(peer_connected!=a->peer_connected)
            r->due=now+(peer_connected?60*AUDIO_USEC:0);
        if(r->due<earliest){earliest=r->due;choice=count;}
        count++;
    }
    memcpy(a->retry,next,count*sizeof(next[0]));a->count=count;
    a->peer_connected=peer_connected;
    /* Protect an established audio peer even when its transport is idle.
     * Incoming connections and explicit manual connect remain available.
     * Device/transport changes re-arm this worker; no idle polling. */
    if(!audio_outgoing_allowed(busy,peer_connected)){close(lock);return 0;}
    if(choice==AUDIO_MAX){close(lock);return 0;} /* zero timer work when all online/refused */
    if(earliest>now){close(lock);audio_schedule(a,earliest-now);return 0;}
    AudioRetry *r=&a->retry[choice];
    sd_bus_message *req=NULL;
    int rc=sd_bus_message_new_method_call(a->bus,&req,"org.bluez",r->path,"org.bluez.Device1","Connect");
    if(rc>=0)rc=sd_bus_call_async(a->bus,&a->call,req,audio_reply,a,90*AUDIO_USEC);
    sd_bus_message_unref(req);
    if(rc>=0)snprintf(a->pending,sizeof(a->pending),"%s",r->path);
    else {r->due=now+audio_retry_delay(r->stage,peer_connected)*AUDIO_USEC;
          if(r->stage<AUDIO_RETRY_MAX_STAGE)r->stage++;
          audio_schedule(a,200000);}
    close(lock);
    return 0;
}

static int audio_changed(sd_bus_message *m,void *userdata,sd_bus_error *error) {
    (void)error;
    AudioReconnect *a=userdata;
    const char *iface=NULL;
    if(sd_bus_message_read(m,"s",&iface)<0)return 0;
    bool device=!strcmp(iface,"org.bluez.Device1"),adapter=!strcmp(iface,"org.bluez.Adapter1");
    bool transport=!strcmp(iface,"org.bluez.MediaTransport1");
    if(!device&&!adapter&&!transport)return 0;
    if(sd_bus_message_enter_container(m,'a',"{sv}")<=0)return 0;
    while(sd_bus_message_enter_container(m,'e',"sv")>0) {
        const char *key=NULL;
        if(sd_bus_message_read(m,"s",&key)<0)break;
        if((transport&&!strcmp(key,"State"))||(adapter&&!strcmp(key,"Powered"))||(device&&
            (!strcmp(key,"Connected")||!strcmp(key,"Blocked")||!strcmp(key,"Paired")||
             !strcmp(key,"Trusted")||!strcmp(key,"UUIDs")))) {
            audio_schedule(a,200000);return 0;
        }
        if(sd_bus_message_skip(m,"v")<0||sd_bus_message_exit_container(m)<0)return 0;
    }
    /* A transport may invalidate State instead of providing its new value. */
    if(sd_bus_message_exit_container(m)>=0&&
       sd_bus_message_enter_container(m,'a',"s")>0) {
        const char *key=NULL;
        while(sd_bus_message_read(m,"s",&key)>0)
            if((transport&&!strcmp(key,"State"))||(adapter&&!strcmp(key,"Powered"))||
               (device&&(!strcmp(key,"Connected")||!strcmp(key,"Blocked")||
                 !strcmp(key,"Paired")||!strcmp(key,"Trusted")||!strcmp(key,"UUIDs")))){
                audio_schedule(a,200000);break;
            }
    }
    return 0;
}

static int audio_object_change(sd_bus_message *m,void *userdata,sd_bus_error *error) {
    (void)m;(void)error;
    audio_schedule(userdata,200000);return 0;
}

static int audio_owner_change(sd_bus_message *m,void *userdata,sd_bus_error *error) {
    (void)error;
    AudioReconnect *a=userdata;
    const char *name=NULL,*old=NULL,*owner=NULL;
    if(sd_bus_message_read(m,"sss",&name,&old,&owner)<0)return 0;
    a->owner_absent=!owner||!*owner;
    a->call=sd_bus_slot_unref(a->call);
    a->timer=sd_event_source_unref(a->timer);
    a->pending[0]=0;a->wake=0;a->count=0;a->peer_connected=false;
    if(!a->owner_absent)audio_schedule(a,200000);
    return 0;
}

static void audio_sleep(AudioReconnect *a,bool sleeping) {
    a->suspended=sleeping;
    a->timer=sd_event_source_unref(a->timer);
    a->wake=0;
    if(!sleeping){a->count=0;audio_schedule(a,200000);}
}

static int audio_file_change(sd_event_source *s,const struct inotify_event *ev,void *userdata) {
    (void)s;
    if(ev->len&&!strcmp(ev->name,"selection.txt"))audio_schedule(userdata,200000);
    return 0;
}

static void audio_stop(AudioReconnect *a) {
    a->timer=sd_event_source_unref(a->timer);a->watch=sd_event_source_unref(a->watch);
    a->call=sd_bus_slot_unref(a->call);a->props=sd_bus_slot_unref(a->props);
    a->added=sd_bus_slot_unref(a->added);a->removed=sd_bus_slot_unref(a->removed);
    a->owner=sd_bus_slot_unref(a->owner);
    a->event=NULL;a->bus=NULL;a->wake=0;
}

static int audio_start(AudioReconnect *a,sd_event *event,sd_bus *bus) {
    a->event=event;a->bus=bus;
    int r=audio_paths(a);
    if(r<0)return r;
    r=sd_bus_add_match(bus,&a->props,"type='signal',sender='org.bluez',interface='org.freedesktop.DBus.Properties',member='PropertiesChanged'",audio_changed,a);
    if(r<0)goto fail;
    r=sd_bus_add_match(bus,&a->added,"type='signal',sender='org.bluez',interface='org.freedesktop.DBus.ObjectManager',member='InterfacesAdded'",audio_object_change,a);
    if(r<0)goto fail;
    r=sd_bus_add_match(bus,&a->removed,"type='signal',sender='org.bluez',interface='org.freedesktop.DBus.ObjectManager',member='InterfacesRemoved'",audio_object_change,a);
    if(r<0)goto fail;
    r=sd_bus_add_match(bus,&a->owner,"type='signal',sender='org.freedesktop.DBus',interface='org.freedesktop.DBus',member='NameOwnerChanged',arg0='org.bluez'",audio_owner_change,a);
    if(r<0)goto fail;
    if(mkdir(a->directory,0700)<0&&errno!=EEXIST){r=-errno;goto fail;}
    r=sd_event_add_inotify(event,&a->watch,a->directory,IN_CLOSE_WRITE|IN_MOVED_TO|IN_CREATE|IN_DELETE|IN_ATTRIB,audio_file_change,a);
    if(r<0)goto fail;
    r=audio_schedule(a,200000);
    if(r>=0)return 0;
fail:
    audio_stop(a);return r;
}
#endif
