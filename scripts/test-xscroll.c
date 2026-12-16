/* Offline regression: stale compositor socket paths must not block recovery. */
#define main xscroll_main
#include "../dot_local/src/xscroll.c"
#undef main
#include <assert.h>

static int listener(const char *path) {
    struct sockaddr_un a;
    assert(address(&a,path)==0);
    int fd=socket(AF_UNIX,SOCK_STREAM|SOCK_CLOEXEC,0);
    assert(fd>=0);
    assert(bind(fd,(struct sockaddr*)&a,sizeof(a))==0);
    assert(listen(fd,8)==0);
    return fd;
}
int main(void) {
    char tmp[]="/tmp/xscroll-test-XXXXXX";
    assert(mkdtemp(tmp));
    char old[108], fresh[108], other[108];
    snprintf(old,sizeof(old),"%s/sway-ipc.%u.1.sock",tmp,(unsigned)getuid());
    snprintf(fresh,sizeof(fresh),"%s/sway-ipc.%u.2.sock",tmp,(unsigned)getuid());
    snprintf(other,sizeof(other),"%s/sway-ipc.%u.3.sock",tmp,(unsigned)getuid());
    assert(setenv("XDG_RUNTIME_DIR",tmp,1)==0);
    assert(setenv("SWAYSOCK",old,1)==0);
    int stale=listener(old); close(stale);
    assert(sway_connect()==-1);
    int live=listener(fresh);
    int fd=sway_connect(); assert(fd>=0); close(fd);
    assert(unsetenv("SWAYSOCK")==0);
    fd=sway_connect(); assert(fd>=0); close(fd);
    int second=listener(other);
    assert(sway_connect()==-1);
    assert(setenv("SWAYSOCK",fresh,1)==0);
    fd=sway_connect(); assert(fd>=0); close(fd);
    close(second); close(live);
    assert(unlink(old)==0 && unlink(fresh)==0 && unlink(other)==0);
    assert(rmdir(tmp)==0);
    puts("PASS: stale socket, unique live listener, ambiguous sessions, explicit session");
    return 0;
}
