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

# Confirmation must fail closed; all subprocess responses are mocked.
from unittest.mock import patch
import fcntl

confirm = m['confirm_termination']
choice = 'Terminate gaming processes'
for code, output, expected in [
    (0, 'Cancel\n', False), (1, choice+'\n', False), (0, '', False),
    (0, choice+'\n', True), (0, choice+' extra\n', False),
    (0, 'Cancel\n'+choice+'\n', False),
]:
    with patch.object(subprocess, 'run', return_value=subprocess.CompletedProcess([], code, output, '')) as mocked:
        assert confirm() == expected
        assert mocked.call_args.kwargs['input'].splitlines() == ['Cancel', choice]
        argv = mocked.call_args.args[0]
        assert argv[argv.index('--select-index')+1] == '0'
for exc in [OSError('menu missing'), subprocess.TimeoutExpired('menu', 20)]:
    with patch.object(subprocess, 'run', side_effect=exc):
        assert not confirm()
print('PASS: cancel-first confirmation, exact response, failure and timeout guards')

# Exercise main with fake targets and a private runtime lock, never live signals.
main = m['main']
namespace = main.__globals__
with tempfile.TemporaryDirectory(prefix='killgame-guard-') as runtime:
    target = (12345, 1, 'fixture', 'gaming compatibility prefix', 'S', 1)
    with patch.dict(os.environ, {'XDG_RUNTIME_DIR': runtime}), patch.object(sys, 'argv', ['killgame', '--confirm']), patch.dict(namespace, {'discover': lambda: [target], 'confirm_termination': lambda: False, 'terminate': lambda *_: (_ for _ in ()).throw(AssertionError('unexpected signal'))}):
        assert main() == 0
    with (Path(runtime)/'killgame.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        with patch.dict(os.environ, {'XDG_RUNTIME_DIR': runtime}), patch.object(sys, 'argv', ['killgame', '--confirm']), patch.dict(namespace, {'discover': lambda: (_ for _ in ()).throw(AssertionError('duplicate discovery'))}):
            assert main() == 0
print('PASS: cancelled main sends no signals; concurrent confirmation rejected')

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


# Workspace traversal includes floating containers, not scratchpad/other workspace.
tree = {'type':'root','nodes':[
    {'type':'workspace','num':4,'nodes':[{'id':10,'pid':111}], 'floating_nodes':[{'id':11,'pid':112}]},
    {'type':'workspace','num':2,'nodes':[{'id':12,'pid':113}]},
    {'type':'workspace','num':-1,'nodes':[{'id':13,'pid':114}]}]}
rows = list(m['window_rows'](tree))
assert rows == [(4,10,111),(4,11,112),(2,12,113),(-1,13,114)]
print('PASS: workspace and floating window enumeration')

# Generic scope names, no LARP-specific identity; shared scopes and PIDs cannot
# be stopped wholesale when an outside workspace also owns a window.
plan = m['workspace_plan']; g = plan.__globals__
keys = ('parent_chain','ancestors','identity','cgroup','scope_identity','descendants','workspace_prefix_members')
saved = {k:g[k] for k in keys}
prefix = f"/user.slice/user-{m['UID']}.slice/user@{m['UID']}.service/app.slice/"
scope_a = prefix+'arbitrary-cnf.scope'
scope_b = prefix+'another.scope'
mapping = {111:scope_a,112:scope_b,113:scope_b,114:'',999:prefix+'caller.scope'}
try:
    g.update(parent_chain=lambda p:set(p), ancestors=lambda:{999},
             identity=lambda p,r:(p,1,'fixture',r,'S',1),
             cgroup=lambda p:mapping.get(p,''),
             scope_identity=lambda root,unit:'fixture-invocation',
             workspace_prefix_members=lambda selected,protected:[],
             descendants=lambda p,protected:[(p,1,'fixture','descendant','S',1)])
    selected, groups, targets=plan(rows,4)
    assert selected==[(10,111),(11,112)]
    assert groups=={scope_a:('arbitrary-cnf.scope','fixture-invocation')}
    assert set(targets)=={112}
    selected, groups, targets=plan(rows+[(2,14,111),(2,15,112)],4)
    assert not groups and not targets
    assert plan(rows,5)==([],{}, {})
    print('PASS: generic dedicated scopes selected; shared scope and cross-workspace PID protected; empty workspace safe')
finally:
    g.update(saved)

# Detached workers can be owned by the same exact prefix with no ancestry link.
# Exercise the real prefix resolver against disposable processes, not real games.
with tempfile.TemporaryDirectory(prefix='killgame-prefix-fixture-') as tmp:
    prefix = m['PREFIX_ROOTS'][0] / 'killgame-prefix-regression-A'
    other = m['PREFIX_ROOTS'][0] / 'killgame-prefix-regression-B'
    def env_for(path):
        return dict(base_env, STEAM_COMPAT_DATA_PATH=str(path), WINEPREFIX=str(path/'pfx'))
    fixtures = []
    try:
        leader = spawn(['/usr/bin/sleep','30'], env_for(prefix)); fixtures.append(leader)
        detached = spawn(['/usr/bin/sleep','30'], env_for(prefix)); fixtures.append(detached)
        foreign = spawn(['/usr/bin/sleep','30'], env_for(other)); fixtures.append(foreign)
        conflict = spawn(['/usr/bin/sleep','30'], dict(env_for(prefix), WINEPREFIX=str(other/'pfx'))); fixtures.append(conflict)
        prefix_fn = m['game_prefix']
        wait_for(lambda: prefix_fn(leader.pid))
        wait_for(lambda: prefix_fn(detached.pid))
        wait_for(lambda: prefix_fn(foreign.pid))
        assert prefix_fn(leader.pid) == prefix_fn(detached.pid)
        assert prefix_fn(conflict.pid) is None
        members = m['workspace_prefix_members']
        discovered = [identify(x.pid) for x in fixtures]
        assert all(discovered)
        with patch.dict(members.__globals__, {'discover':lambda:discovered}):
            selected = [(10,leader.pid)]
            assert {x[0] for x in members(selected,set())} == {leader.pid,detached.pid}
            assert members(selected,{detached.pid}) == []
            assert members(selected,{leader.pid}) == []
            assert members([],set()) == []
            assert {x[0] for x in members(selected,{foreign.pid})} == {leader.pid,detached.pid}
        print('PASS: exact selected prefix includes detached sibling; conflicting/shared/foreign prefix and empty workspace guarded')
    finally:
        for child in fixtures:
            if child.poll() is None:
                child.terminate()
            child.wait(timeout=4)
