from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,sys,time,statistics,tempfile
tmp=tempfile.TemporaryDirectory(prefix="screen-ocr-test-")
p=Path(tmp.name)
helper=Path(__file__).resolve().parents[1]/'dot_local/bin/executable_screen-ocr'
font=subprocess.check_output(['fc-match','-f','%{file}','Iosevka Nerd Font Mono'],text=True)
cases=[
 ('single-tight', (380,22), 13, '#181818','#dcdcdc', [(1,1,'sudo pacman -S --needed git')]),
 ('dark-terminal',(440,100),14,'#10151c','#a9c7d7',[(4,3,'fn main() {'),(4,24,'    let value = 42;'),(4,45,'    println!("{}", value);'),(4,66,'}')]),
 ('light-small',(440,84),11,'#f6f3e9','#38342e',[(2,3,'Compiler design: syntax analysis'),(2,20,'State space search and heuristic functions'),(2,37,'Deadline: 11 December 2026')]),
 ('sparse',(600,180),15,'#111111','#dddddd',[(12,8,'Connection status'),(320,74,'Disconnected'),(20,145,'Retry in 30 seconds')]),
 ('normal',(500,120),20,'white','black',[(10,8,'The quick brown fox jumps'),(10,39,'over the lazy dog.'),(10,70,'Total: 123.45 USD')]),
 ('muted',(390,72),12,'#2a2937','#8c829f',[(1,1,'NetworkManager: active'),(1,21,'IPv4 route metric 50'),(1,41,'WireGuard MTU 1280')]),
]
def norm(s):return ' '.join(s.split())
def distance(a,b):
 row=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  n=[i]
  for j,y in enumerate(b,1):n.append(min(n[-1]+1,row[j]+1,row[j-1]+(x!=y)))
  row=n
 return row[-1]
tot=[0,0]; lengths=0; times=[[],[]]
for name,size,fs,bg,fg,lines in cases:
 im=Image.new('RGB',size,bg);d=ImageDraw.Draw(im);f=ImageFont.truetype(font,fs)
 for x,y,s in lines:d.text((x,y),s,font=f,fill=fg)
 file=p/(name+'.png');im.save(file)
 expected=norm(' '.join(s for _,_,s in lines));lengths+=len(expected)
 for i,cmd in enumerate([['tesseract',str(file),'stdout','-l','eng'],[sys.executable,str(helper),str(file)]]):
  t=time.monotonic();r=subprocess.run(cmd,capture_output=True,text=True,timeout=30,check=True);elapsed=time.monotonic()-t;times[i].append(elapsed);err=distance(expected,norm(r.stdout));tot[i]+=err
  print(name,('old','new')[i],err,len(expected),round(elapsed,3),repr(norm(r.stdout)),flush=True)
print('TOTAL',tot,'chars',lengths,'CER',[round(t/lengths*100,2) for t in tot],'median_s',[round(statistics.median(t),3) for t in times],flush=True)


assert tot[1] < tot[0], (tot, 'OCR regression')
blank=p/'blank.png'
Image.new('RGB',(160,80),'white').save(blank)
assert subprocess.check_output([sys.executable,str(helper),str(blank)],timeout=15)==b''
print('PASS: OCR accuracy regression and empty image')
