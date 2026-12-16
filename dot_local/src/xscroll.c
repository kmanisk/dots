/* xscroll: focused-window wheel delivery through the existing xremap output.
 * The daemon owns Sway IPC (xremap launch children lack SWAYSOCK).
 * Exact xremap chords temporarily release and restore their modifiers.
 * Guarded requests expire and never emit a wheel event with modifiers held.
 * No second uinput device, polling loop, or per-key subprocess beyond the client.
 */
#define _GNU_SOURCE
#include <errno.h>
#include <fcntl.h>
#include <glob.h>
#include <json-c/json.h>
#include <linux/input.h>
#include <signal.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <sys/ioctl.h>
#include <sys/stat.h>
#include <sys/time.h>
#include <sys/un.h>
#include <time.h>
#include <unistd.h>

static volatile sig_atomic_t running = 1;
static int input_fd = -1;
static void stop(int sig) { (void)sig; running = 0; }
static int64_t now_ms(void) {
    struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t);
    return (int64_t)t.tv_sec * 1000 + t.tv_nsec / 1000000;
}
static int address(struct sockaddr_un *a, const char *path) {
    memset(a, 0, sizeof(*a)); a->sun_family = AF_UNIX;
    if (!path || strlen(path) >= sizeof(a->sun_path)) return -1;
    strcpy(a->sun_path, path); return 0;
}
static int local_path(char *p, size_t n) {
    const char *d = getenv("XDG_RUNTIME_DIR");
    if (!d || !*d) return -1;
    int len = snprintf(p, n, "%s/xscroll.sock", d);
    return len < 0 || (size_t)len >= n ? -1 : 0;
}
static void timeout_fd(int fd, long ms) {
    struct timeval tv = {.tv_sec = ms / 1000, .tv_usec = (ms % 1000) * 1000};
    setsockopt(fd, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof(tv));
    setsockopt(fd, SOL_SOCKET, SO_SNDTIMEO, &tv, sizeof(tv));
}
static int connect_path(const char *path, long ms) {
    struct sockaddr_un a;
    if (address(&a, path)) return -1;
    int fd = socket(AF_UNIX, SOCK_STREAM | SOCK_CLOEXEC, 0);
    if (fd < 0) return -1;
    timeout_fd(fd, ms);
    if (connect(fd, (struct sockaddr *)&a, sizeof(a))) { close(fd); return -1; }
    return fd;
}
static int transfer(int fd, void *buf, size_t len, bool writing) {
    char *p = buf;
    while (len) {
        ssize_t n = writing ? send(fd, p, len, MSG_NOSIGNAL) : read(fd, p, len);
        if (n < 0 && errno == EINTR && running) continue;
        if (n <= 0) return -1;
        p += n; len -= (size_t)n;
    }
    return 0;
}
static int sway_connect(void) {
    const char *p = getenv("SWAYSOCK");
    int fd = p && *p ? connect_path(p, 35) : -1;
    if (fd >= 0) return fd;
    const char *d = getenv("XDG_RUNTIME_DIR");
    char pat[256];
    if (!d || snprintf(pat, sizeof(pat), "%s/sway-ipc.%u.*.sock", d, (unsigned)getuid()) >= (int)sizeof(pat)) return -1;
    glob_t g = {0};
    /* Sway can leave its old socket pathname after a crash or restart.
       Count reachable listeners, not directory entries. Never remove a
       compositor-owned socket; reject ambiguous live sessions. */
    if (glob(pat, 0, NULL, &g) == 0) {
        for (size_t i = 0; i < g.gl_pathc; i++) {
            int candidate = connect_path(g.gl_pathv[i], 35);
            if (candidate < 0) continue;
            if (fd >= 0) {
                close(candidate); close(fd); fd = -1; break;
            }
            fd = candidate;
        }
    }
    globfree(&g); return fd;
}
static json_object *ipc(int fd, uint32_t type, const char *payload) {
    char h[14]; uint32_t len = payload ? (uint32_t)strlen(payload) : 0;
    memcpy(h, "i3-ipc", 6); memcpy(h+6, &len, 4); memcpy(h+10, &type, 4);
    if (transfer(fd,h,14,true) || (len && transfer(fd,(void*)payload,len,true)) || transfer(fd,h,14,false)) return NULL;
    uint32_t reply_type; memcpy(&len,h+6,4); memcpy(&reply_type,h+10,4);
    if (memcmp(h,"i3-ipc",6) || reply_type != type || !len || len > 8*1024*1024) return NULL;
    char *s = malloc((size_t)len+1); if (!s) return NULL;
    if (transfer(fd,s,len,false)) { free(s); return NULL; }
    s[len]=0; json_object *o=json_tokener_parse(s); free(s); return o;
}
static json_object *field(json_object *o, const char *key) {
    json_object *v=NULL; return o && json_object_object_get_ex(o,key,&v) ? v : NULL;
}
static int num(json_object *o,const char *key) { return json_object_get_int(field(o,key)); }
static json_object *focused_view(json_object *o) {
    if (!o) return NULL;
    const char *type=json_object_get_string(field(o,"type"));
    json_object *app=field(o,"app_id"), *window=field(o,"window"), *pid=field(o,"pid");
    if (json_object_get_boolean(field(o,"focused")) && type &&
        (!strcmp(type,"con") || !strcmp(type,"floating_con")) && (app || window || (pid && json_object_get_int(pid)>0))) return o;
    const char *keys[]={"nodes","floating_nodes"};
    for (size_t k=0;k<2;k++) {
        json_object *a=field(o,keys[k]);
        if (!a || !json_object_is_type(a,json_type_array)) continue;
        for (size_t i=0;i<json_object_array_length(a);i++) {
            json_object *v=focused_view(json_object_array_get_idx(a,i)); if (v) return v;
        }
    }
    return NULL;
}
static int center(json_object *tree,int *x,int *y) {
    json_object *v=focused_view(tree); if (!v) return -1;
    json_object *r=field(v,"rect"), *w=field(v,"window_rect");
    int rw=num(r,"width"),rh=num(r,"height"),wx=num(w,"x"),wy=num(w,"y"),ww=num(w,"width"),wh=num(w,"height");
    if (rw<=0 || rh<=0) return -1;
    if (ww<=0 || wh<=0 || wx<0 || wy<0 || wx+ww>rw || wy+wh>rh) { wx=wy=0; ww=rw; wh=rh; }
    *x=num(r,"x")+wx+ww/2; *y=num(r,"y")+wy+wh/2;
    /* Sway's deprecated cursor-set command treats zero as unchanged. */
    if (!*x || !*y) return -1;
    return 0;
}
static int target(bool warp, int *x,int *y) {
    int fd=sway_connect(); if(fd<0) return -1;
    json_object *tree=ipc(fd,4,NULL); int rc=center(tree,x,y);
    if(tree)json_object_put(tree);
    if(!rc && warp) {
        char cmd[96]; snprintf(cmd,sizeof(cmd),"seat - cursor set %d %d",*x,*y);
        json_object *r=ipc(fd,0,cmd);
        rc = r && json_object_is_type(r,json_type_array) && json_object_array_length(r)==1 &&
            json_object_get_boolean(field(json_object_array_get_idx(r,0),"success")) ? 0 : -1;
        if(r)json_object_put(r);
    }
    close(fd); return rc;
}
#define BITSET_WORDS(n) (((n)+8*sizeof(unsigned long)-1)/(8*sizeof(unsigned long)))
#define HAS(b,k) (((b)[(k)/(8*sizeof(unsigned long))]>>((k)%(8*sizeof(unsigned long))))&1UL)
static int keyboard(void) {
    if(input_fd>=0) {
        int version; if(ioctl(input_fd,EVIOCGVERSION,&version)==0) return input_fd;
        close(input_fd); input_fd=-1;
    }
    glob_t g={0}; if(glob("/dev/input/event*",0,NULL,&g)) { globfree(&g); return -1; }
    int found=-1;
    for(size_t i=0;i<g.gl_pathc;i++) {
        int fd=open(g.gl_pathv[i],O_RDWR|O_NONBLOCK|O_CLOEXEC); if(fd<0)continue;
        char name[128]={0}; unsigned long rel[BITSET_WORDS(REL_MAX+1)]={0};
        unsigned long keys[BITSET_WORDS(KEY_MAX+1)]={0};
        if(ioctl(fd,EVIOCGNAME(sizeof(name)),name)>=0 && !strcmp(name,"xremap") &&
           ioctl(fd,EVIOCGBIT(EV_REL,sizeof(rel)),rel)>=0 && HAS(rel,REL_WHEEL) &&
           ioctl(fd,EVIOCGBIT(EV_KEY,sizeof(keys)),keys)>=0 && HAS(keys,KEY_LEFTCTRL)) {
            if(found>=0) {close(found);close(fd);found=-1;break;} found=fd;
        } else close(fd);
    }
    globfree(&g); input_fd=found; return found;
}
static bool neutral(int fd) {
    unsigned long b[BITSET_WORDS(KEY_MAX+1)]={0};
    if(ioctl(fd,EVIOCGKEY(sizeof(b)),b)<0)return false;
    const int keys[]={KEY_LEFTCTRL,KEY_RIGHTCTRL,KEY_LEFTALT,KEY_RIGHTALT,KEY_LEFTSHIFT,KEY_RIGHTSHIFT,KEY_LEFTMETA,KEY_RIGHTMETA};
    for(size_t i=0;i<sizeof(keys)/sizeof(keys[0]);i++)if(HAS(b,keys[i]))return false;
    return true;
}
static int wheel(int fd,int dir,int ticks) {
    /* One write, same evdev queue as the released/restored modifiers. Legacy
       REL_WHEEL is the capability advertised by xremap's virtual device. */
    struct input_event ev[]={
        {.type=EV_REL,.code=REL_X,.value=1},{.type=EV_SYN,.code=SYN_REPORT},
        {.type=EV_REL,.code=REL_X,.value=-1},{.type=EV_SYN,.code=SYN_REPORT},
        {.type=EV_REL,.code=REL_WHEEL,.value=dir*ticks},{.type=EV_SYN,.code=SYN_REPORT}
    };
    return write(fd,ev,sizeof(ev))==(ssize_t)sizeof(ev)?0:-1;
}
static int serve(void) {
    char path[sizeof(((struct sockaddr_un*)0)->sun_path)]; struct sockaddr_un a;
    if(local_path(path,sizeof(path)) || address(&a,path))return 1;
    /* Never unlink a live listener. systemd owns this single daemon. */
    int old=connect_path(path,10); if(old>=0){close(old);return 1;}
    struct stat st; if(lstat(path,&st)==0 && (!S_ISSOCK(st.st_mode)||st.st_uid!=getuid()))return 1;
    unlink(path); umask(0077);
    int s=socket(AF_UNIX,SOCK_STREAM|SOCK_CLOEXEC,0); if(s<0)return 1;
    if(bind(s,(struct sockaddr*)&a,sizeof(a)) || listen(s,8)){close(s);return 1;}
    struct sigaction sa={.sa_handler=stop}; sigaction(SIGTERM,&sa,NULL);sigaction(SIGINT,&sa,NULL);
    while(running) {
        int c=accept4(s,NULL,NULL,SOCK_CLOEXEC); if(c<0){if(errno==EINTR)continue;break;}
        timeout_fd(c,50); struct ucred cred; socklen_t n=sizeof(cred);
        if(getsockopt(c,SOL_SOCKET,SO_PEERCRED,&cred,&n) || cred.uid!=getuid()){close(c);continue;}
        char buf[80]={0}; size_t got=0;
        while(got<sizeof(buf)-1) {
            ssize_t z=read(c,buf+got,sizeof(buf)-1-got);
            if(z<=0)break;
            got+=(size_t)z;
            if(memchr(buf,'\n',got))break;
        }
        char dir=0, mode=0; int ticks=0; long long born=0;
        bool ok=false;
        if(got>0 && memchr(buf,'\n',got) && sscanf(buf,"%c %c %d %lld",&mode,&dir,&ticks,&born)==4 &&
           (mode=='g'||mode=='m')&&(dir=='u'||dir=='d')&&ticks>=1&&ticks<=9) {
            int k=keyboard(),x,y; int64_t age=now_ms()-born;
            if(k>=0 && age>=0 && age<30 && neutral(k) && target(true,&x,&y)==0 &&
               now_ms()-born<30 && neutral(k)) ok=wheel(k,dir=='u'?1:-1,ticks)==0;
        }
        (void)send(c,ok?"OK\n":"SKIP\n",ok?3:5,MSG_NOSIGNAL);close(c);
    }
    close(s); unlink(path); if(input_fd>=0)close(input_fd);return 0;
}
int main(int argc,char **argv) {
    signal(SIGPIPE,SIG_IGN);
    if(argc==2&&!strcmp(argv[1],"--daemon"))return serve();
    if(argc==2&&!strcmp(argv[1],"--check")) {
        int x,y,k=keyboard(); if(k<0||target(false,&x,&y))return 1;
        printf("focused client center: %d,%d; xremap wheel output available; modifiers %s\n",x,y,neutral(k)?"clear":"held");return 0;
    }
    if(argc<2 || (strcmp(argv[1],"up")&&strcmp(argv[1],"down"))) {fprintf(stderr,"usage: xscroll up|down [1-9] [--guarded] | --check | --daemon\n");return 2;}
    int ticks=argc>2?atoi(argv[2]):3;
    if(ticks<1||ticks>9||argc>4||(argc==4&&strcmp(argv[3],"--guarded")))return 2;
    char path[sizeof(((struct sockaddr_un*)0)->sun_path)],buf[80],ack[8]={0};
    if(local_path(path,sizeof(path)))return 1;
    int fd=connect_path(path,75);if(fd<0)return 1;
    int n=snprintf(buf,sizeof(buf),"%c %c %d %lld\n",argc==4?'g':'m',argv[1][0],ticks,(long long)now_ms());
    int rc=transfer(fd,buf,(size_t)n,true);
    ssize_t got=rc?-1:read(fd,ack,sizeof(ack)-1);close(fd);
    return got==3&&!strcmp(ack,"OK\n")?0:1;
}
