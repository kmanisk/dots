import os,pathlib,subprocess,tempfile,time,json,shutil,signal
from PIL import Image
root=pathlib.Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix='paste-test-') as directory:
 p=pathlib.Path(directory); home=p/'home'; runtime=p/'run'; runtime.mkdir(mode=0o700)
 bindir=home/'.local/bin';bindir.mkdir(parents=True); (home/'.config/foot').mkdir(parents=True)
 (home/'.config/foot/foot.ini').write_text('[main]\nfont=monospace:size=10\n[key-bindings]\nclipboard-paste=Control+Shift+v\n')
 for name,subdir in [('paste-smart','clipboard'),('wtype-paste','terminal')]:
  shutil.copy(root/f'dot_config/scripts/{subdir}/executable_{name}',bindir/name);(bindir/name).chmod(0o755)
 config=p/'sway.conf';config.write_text('xwayland disable\noutput * mode 1280x720\nseat seat0 fallback true\n')
 env={k:v for k,v in os.environ.items() if k not in ('WAYLAND_DISPLAY','DISPLAY','SWAYSOCK','DBUS_SESSION_BUS_ADDRESS','XDG_CONFIG_HOME','XDG_DATA_HOME','XDG_CACHE_HOME','XDG_STATE_HOME','WLR_BACKENDS','WLR_RENDERER','WLR_DRM_DEVICES','XDG_RUNTIME_DIR')}
 env.update(HOME=str(home),PATH=str(bindir)+':/usr/bin:/bin',XDG_RUNTIME_DIR=str(runtime),XDG_CONFIG_HOME=str(home/'.config'),XDG_DATA_HOME=str(home/'.local/share'),XDG_CACHE_HOME=str(home/'.cache'),XDG_STATE_HOME=str(home/'.local/state'),WLR_BACKENDS='headless',WLR_RENDERER='pixman',WLR_HEADLESS_OUTPUTS='1',WLR_LIBINPUT_NO_DEVICES='1',GDK_BACKEND='wayland',GSK_RENDERER='cairo',GTK_A11Y='none',NO_AT_BRIDGE='1',XDG_CURRENT_DESKTOP='sway')
 jobs=[]
 def spawn(args,name):
  with (p/(name+'.log')).open('wb') as f: pr=subprocess.Popen(args,env=env,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
  jobs.append(pr);return pr
 def wait(fn,desc,seconds=7):
  end=time.monotonic()+seconds
  while time.monotonic()<end:
   r=fn()
   if r:return r
   time.sleep(.05)
  raise RuntimeError(desc)
 def cmd(*args,input=None):return subprocess.check_output(args,env=env,timeout=5,input=input)
 def focus():
  tree=json.loads(cmd('swaymsg','-r','-t','get_tree'))
  def walk(n):
   if n.get('focused') and n.get('app_id'):return n
   for x in n.get('nodes',[])+n.get('floating_nodes',[]):
    r=walk(x)
    if r:return r
  return walk(tree) or {}
 try:
  spawn(['/usr/bin/sway','--unsupported-gpu','-c',str(config)],'sway')
  env['SWAYSOCK']=str(wait(lambda:next(iter(runtime.glob('sway-ipc.*.sock')),None),'sway socket'))
  env['WAYLAND_DISPLAY']=wait(lambda:next((x.name for x in runtime.glob('wayland-*') if not x.name.endswith('.lock')),None),'Wayland socket')
  assert pathlib.Path(env['SWAYSOCK']).parent==runtime
  spawn(['/usr/bin/wtype','-s','60000'],'keyboard');time.sleep(.25)
  terminal=p/'terminal.py';terminal.write_text('import os,sys,tty\nfrom pathlib import Path\ntty.setraw(0)\ndata=b""\nwhile True:\n data+=os.read(0,4096);Path(sys.argv[1]).write_bytes(data)\n')
  termout=p/'terminal.txt'
  spawn(['/usr/bin/foot','--app-id=scratch-notes','/usr/bin/python3',str(terminal),str(termout)],'terminal')
  wait(lambda:focus().get('app_id')=='scratch-notes','terminal focus')
  time.sleep(.35)
  value='fixture text — 123'.encode()
  cmd('wl-copy','--type','text/plain;charset=utf-8',input=value)
  cmd(str(bindir/'paste-smart'),'--terminal')
  wait(lambda:termout.exists() and termout.read_bytes()==value,'text paste')
  print('PASS terminal text via Ctrl+Shift+V',flush=True)
  img=p/'image.png';Image.new('RGB',(32,16),'red').save(img);image=img.read_bytes()
  cmd('wl-copy','--type','image/png',input=image)
  cmd(str(bindir/'paste-smart'),'--terminal')
  wait(lambda:termout.read_bytes()==value+b'\x16','native Ctrl+V image trigger')
  assert cmd('wl-paste','--type','image/png','--no-newline')==image
  print('PASS terminal image triggers native Ctrl+V, exact PNG retained',flush=True)
  gui=p/'gui.py';gui.write_text('import sys,gi\ngi.require_version("Gtk","4.0")\nfrom gi.repository import Gtk,Gio,Gdk\nfrom pathlib import Path\na=Gtk.Application(application_id="org.test.ImagePaste",flags=Gio.ApplicationFlags.NON_UNIQUE)\ndef start(app):\n w=Gtk.ApplicationWindow(application=app);w.set_title("Image paste fixture"); e=Gtk.Entry();w.set_child(e);e.connect("changed",lambda entry:Path(sys.argv[1]).write_text(entry.get_text()));c=Gtk.EventControllerKey();c.set_propagation_phase(Gtk.PropagationPhase.CAPTURE)\n def done(cb,res):\n  t=cb.read_texture_finish(res)\n  if t:Path(sys.argv[2]).write_text(str(t.get_width())+"x"+str(t.get_height()))\n def key(c,k,code,mods):\n  if k==Gdk.KEY_v and mods&Gdk.ModifierType.CONTROL_MASK and not mods&Gdk.ModifierType.SHIFT_MASK and e.get_clipboard().get_formats().contain_mime_type("image/png"):\n   e.get_clipboard().read_texture_async(None,done);return True\n  return False\n c.connect("key-pressed",key);w.add_controller(c);w.present();e.grab_focus()\na.connect("activate",start);a.run([])\n')
  guiout=p/'gui.txt';imgout=p/'image.txt'
  spawn(['/usr/bin/python3',str(gui),str(guiout),str(imgout)],'gui')
  wait(lambda:focus().get('name')=='Image paste fixture','GUI focus')
  time.sleep(.25)
  cmd(str(bindir/'wtype-paste'))
  wait(lambda:imgout.exists() and imgout.read_text()=='32x16','GUI image paste')
  assert cmd('wl-paste','--type','image/png','--no-newline')==image
  print('PASS GUI Ctrl+V reads PNG texture, exact bytes retained',flush=True)
  cmd('wl-copy','--type','text/plain;charset=utf-8',input=value)
  cmd(str(bindir/'wtype-paste'))
  wait(lambda:guiout.exists() and guiout.read_bytes()==value,'GUI text paste')
  print('PASS GUI text via Ctrl+V',flush=True)
  cmd(str(bindir/'paste-smart'),'--terminal')
  time.sleep(.15);assert guiout.read_bytes()==value
  print('PASS terminal-only request suppressed in GUI',flush=True)
 except Exception:
  for log in p.glob('*.log'):
   print(log.name,log.read_text(errors='replace')[-2500:],flush=True)
  print('focused',focus(),flush=True)
  raise
 finally:
  for pr in reversed(jobs):
   try:os.killpg(pr.pid,signal.SIGTERM)
   except ProcessLookupError:pass
  for pr in reversed(jobs):
   try:pr.wait(timeout=2)
   except subprocess.TimeoutExpired:
    try:os.killpg(pr.pid,signal.SIGKILL)
    except ProcessLookupError:pass
  for pr in jobs:
   if pr.returncode not in (None,0,-15,-9):
    pass
