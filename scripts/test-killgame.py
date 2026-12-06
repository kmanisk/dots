#!/usr/bin/env python3
"""Regression test using only disposable, locally spawned processes."""
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import time

root = Path(__file__).resolve().parent.parent
source = Path(sys.argv[1]) if len(sys.argv) > 1 else root / 'dot_config/scripts/gaming/executable_killgame'
m = runpy.run_path(str(source))
identify, terminate, active = (m[k] for k in ('identify', 'terminate', 'active'))
stat = m['proc_stat']
proc = m['PROC']
base_env = {k: v for k, v in os.environ.items() if k not in ('WINEPREFIX', 'STEAM_COMPAT_DATA_PATH', 'SteamAppId')}
children = []
def spawn(args, env):
    p = subprocess.Popen(args, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    children.append(p)
    return p

def wait_for(fn, timeout=4):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        value = fn()
        if value:
            return value
        time.sleep(.05)
    raise AssertionError('condition timed out')

with tempfile.TemporaryDirectory(prefix='killgame-test-') as tmp:
    tmp = Path(tmp)
    (tmp / 'threads.c').write_text('''#include <pthread.h>\n#include <unistd.h>\nstatic void *worker(void *arg) { (void)arg; for (;;) sleep(1); return 0; }\nint main(void) { pthread_t t; if(pthread_create(&t, 0, worker, 0)) return 1; pthread_exit(0); }\n''')
    subprocess.run(['cc', '-pthread', str(tmp/'threads.c'), '-o', str(tmp/'threads')], check=True)
    try:
        env = dict(base_env, STEAM_COMPAT_DATA_PATH=str(m['PREFIX_ROOTS'][0] / 'killgame-regression-fixture'))
        z = spawn([str(tmp/'threads')], env)
        wait_for(lambda: (s := stat(proc/str(z.pid))) and s[0] == 'Z' and s[2] > 1)
        target = identify(z.pid)
        assert target is not None and target[4] == 'Z' and target[5] > 1, target
        print('PASS: zombie leader with surviving worker is discovered from task evidence')
        stale = (target[0], target[1]+1, *target[2:])
        terminate(stale)
        assert active(target)
        print('PASS: stale process identity refused')
        normal = spawn(['/usr/bin/sleep', '30'], env)
        n = wait_for(lambda: identify(normal.pid))
        ordinary = spawn(['/usr/bin/sleep', '30'], dict(base_env, WINEPREFIX=str(tmp/'unrelated-wine')))
        # A misleading command line must not be treated as game ownership.
        misleading = spawn(['/usr/bin/bash', '-c', 'exec -a "steam robocop wineserver" /usr/bin/sleep 30'], base_env)
        time.sleep(.15)
        assert identify(ordinary.pid) is None and identify(misleading.pid) is None
        print('PASS: unrelated Wine prefix and misleading argv excluded')
        terminate(target)
        terminate(n)
        assert z.wait(timeout=4) == -9
        assert normal.wait(timeout=4) == -9
        assert not active(target) and not active(n)
        assert ordinary.poll() is None and misleading.poll() is None
        print('PASS: pidfd SIGKILL terminates full thread group; unrelated processes survive')
    finally:
        for p in children:
            if p.poll() is None:
                p.kill()
            p.wait(timeout=4)
