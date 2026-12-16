#define _GNU_SOURCE
#include <systemd/sd-bus.h>
#include <systemd/sd-event.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <errno.h>
#include <fcntl.h>
#include <unistd.h>
#include <assert.h>
#include "bt-audio-reconnect.h"
int main(void) {
    AudioDevice valid={.paired=true,.trusted=true,.audio=true,.powered=true,.selected=true};
    assert(audio_eligible(&valid));
    assert(!audio_transport_busy("idle"));
    assert(audio_transport_busy("active"));
    assert(audio_transport_busy("pending"));
    assert(audio_transport_busy(""));
    assert(audio_outgoing_allowed(false,false));
    assert(!audio_outgoing_allowed(true,false));
    assert(!audio_outgoing_allowed(false,true));
    assert(!audio_outgoing_allowed(true,true));
    static const unsigned expected[]={2,4,8,15,30,60,120,300,300};
    for(unsigned i=0;i<sizeof(expected)/sizeof(expected[0]);i++) {
        assert(audio_retry_delay(i,false)==expected[i]);
        assert(audio_retry_delay(i,true)==60);
    }
    assert(audio_retry_delay(UINT32_MAX,false)==300);

    for (int i=0;i<7;i++) {
        AudioDevice d=valid;
        switch(i) {
            case 0:d.paired=false;break;
            case 1:d.trusted=false;break;
            case 2:d.audio=false;break;
            case 3:d.powered=false;break;
            case 4:d.selected=false;break;
            case 5:d.blocked=true;break;
            case 6:d.connected=true;break;
        }
        assert(!audio_eligible(&d));
    }
    assert(audio_uuid("0000110b-0000-1000-8000-00805f9b34fb"));
    assert(!audio_uuid("00001812-0000-1000-8000-00805f9b34fb"));
    AudioReconnect a={0};AudioDevice dev[2]={0};
    strcpy(dev[0].address,"00:11:22:33:44:55");strcpy(dev[1].address,"AA:BB:CC:DD:EE:FF");
    strcpy(a.selection,"/tmp/bt-policy-test-XXXXXX");
    int fd=mkstemp(a.selection);assert(fd>=0);
    const char *line="aa:bb:cc:dd:ee:ff # speaker\n";
    assert(write(fd,line,strlen(line))==(ssize_t)strlen(line));close(fd);
    assert(audio_selection(&a,dev,2)==0);assert(!dev[0].selected&&dev[1].selected);
    assert(truncate(a.selection,0)==0);
    dev[0].selected=dev[1].selected=false;
    assert(audio_selection(&a,dev,2)==0);assert(!dev[0].selected&&!dev[1].selected);
    assert(unlink(a.selection)==0);
    assert(audio_selection(&a,dev,2)==0);assert(dev[0].selected&&dev[1].selected);
    AudioReconnect idle={.suspended=true};
    assert(audio_schedule(&idle,1)==0 && !idle.timer);
    bool keyboard_busy=true;
    AudioReconnect waiting={.keyboard_busy=&keyboard_busy};
    assert(audio_tick(NULL,0,&waiting)==0 && !waiting.call);
    idle.suspended=false;idle.owner_absent=true;
    assert(audio_schedule(&idle,1)==0 && !idle.timer);
    puts("PASS: eligibility exclusions, UUID discrimination, selection/empty/missing policy");
}
