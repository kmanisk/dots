#define main reconnect_program_main
#include "../dot_local/bin/bt-keyboard-reconnect.c"
#undef main
#include <assert.h>
int main(void) {
    App a = {0};
    for (int i=0;i<100;i++) assert(recovery_decision(&a,false,false)==RECOVERY_ABSENT);
    assert(recovery_decision(&a,true,false)==RECOVERY_GRACE);
    assert(recovery_decision(&a,true,false)==RECOVERY_ONCE);
    for (int i=0;i<100;i++) assert(recovery_decision(&a,true,false)==RECOVERY_BACKOFF);
    assert(recovery_decision(&a,true,true)==RECOVERY_ATTACHED);
    assert(recovery_decision(&a,true,false)==RECOVERY_BACKOFF);
    assert(recovery_decision(&a,false,false)==RECOVERY_ABSENT);
    assert(recovery_decision(&a,true,true)==RECOVERY_ATTACHED);
    assert(recovery_decision(&a,true,false)==RECOVERY_GRACE);
    assert(recovery_decision(&a,true,false)==RECOVERY_ONCE);
    assert(recovery_decision(&a,true,false)==RECOVERY_BACKOFF);
    AudioDevice d={.paired=true,.trusted=true,.hid=true,.powered=true};
    strcpy(d.name,"Katana S K2");strcpy(d.path,"/org/bluez/hci0/dev_test");
    assert(keyboard_eligible(&d));
    for(int i=0;i<6;i++){
        AudioDevice x=d;
        switch(i){case 0:x.paired=false;break;case 1:x.trusted=false;break;
        case 2:x.blocked=true;break;case 3:x.hid=false;break;
        case 4:x.audio=true;break;case 5:strcpy(x.name,"Unknown");break;}
        assert(!keyboard_eligible(&x));
    }
    for(int i=1;i<=3;i++) {
        snprintf(d.name,sizeof d.name,"Katana S K%d",i);
        assert(keyboard_eligible(&d));
    }
    strcpy(d.name,"kAtAnA S K4");assert(keyboard_eligible(&d));
    strcpy(d.name,"Renamed keyboard");strcpy(d.device_name,"Katana S K1");
    assert(keyboard_eligible(&d));
    strcpy(d.device_name,"NotKatana");assert(!keyboard_eligible(&d));
    assert(!katana_name("Katanax"));assert(katana_name("Katana S K3 Keyboard"));
    AudioDevice profiles[3];
    for(int i=0;i<3;i++) {
        profiles[i]=d;
        strcpy(profiles[i].name,"Katana");
        snprintf(profiles[i].path,sizeof profiles[i].path,"/org/bluez/hci0/dev_%d",i+1);
    }
    char cursor[256]="";
    for(int round=0;round<9;round++) {
        AudioDevice best={0};
        for(int i=2;i>=0;i--) {
            if(keyboard_preferred(&profiles[i],&best,cursor))best=profiles[i];
        }
        assert(!strcmp(best.path,profiles[round%3].path));
        strcpy(cursor,best.path);
    }
    profiles[0].connected=true;
    assert(keyboard_preferred(&profiles[0],&profiles[1],cursor));
    profiles[0].powered=false;
    assert(!keyboard_preferred(&profiles[0],&profiles[1],cursor));
    profiles[0].powered=true;profiles[1].connected=true;profiles[1].resolved=true;
    assert(keyboard_preferred(&profiles[1],&profiles[0],cursor));
    App inflight={.connecting=true};
    strcpy(inflight.keyboard_path,profiles[0].path);
    /* No real bus needed to prove the pending-path guard. */
    inflight.system_bus=(sd_bus *)1;
    assert(discover_keyboard_path(&inflight));
    assert(!strcmp(inflight.keyboard_path,profiles[0].path));
    assert(keyboard_change_flag("RSSI")==0);
    assert(keyboard_change_flag("ServicesResolved")==KC_RESOLVED);
    assert(keyboard_change_flag("Blocked")==KC_POLICY);
    assert(keyboard_change_flag("Connected")==KC_CONNECTED);
    App busy={.connecting=true};
    assert(connect_once(&busy)==0);
    busy.connecting=false;busy.audio.call=(sd_bus_slot *)1;
    assert(connect_once(&busy)==0);
    busy.audio.call=NULL;busy.sleeping=true;
    assert(connect_once(&busy)==1);
    busy.sleeping=false;busy.bluez_absent=true;
    assert(connect_once(&busy)==1);

    App pending={.connecting=true,.retry_interval=2};
    retry_after_attempt(&pending,0);
    assert(pending.retry_interval==2&&!pending.reconnect_timer);
    pending.connecting=false;pending.sleeping=true;
    retry_after_attempt(&pending,-EIO);
    assert(pending.retry_interval==2&&!pending.reconnect_timer);
    assert(next_keyboard_delay(2)==5&&next_keyboard_delay(5)==10&&
           next_keyboard_delay(10)==30&&next_keyboard_delay(30)==60&&next_keyboard_delay(60)==60);
    puts("PASS: trusted HID selection, K1/K2/K3 and future names, fair profile rotation, connected/powered preference, relevant property filtering");
    puts("PASS: absent HID 100 checks, grace, one restart, 100 backoff checks, attachment and reappearance");
    return 0;
}
