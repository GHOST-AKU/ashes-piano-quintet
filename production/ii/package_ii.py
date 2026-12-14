from engrave import *
import fitz,zipfile,os
from interpretation import start
from pathlib import Path
import numpy as np
from lxml import etree as ET
out=Path('../../shared/Ash-Wood-White')
(out/'Parts').mkdir(exist_ok=True)
outfiles=[]
title='灰烬圆舞曲　II. 灰 · 木 · 白'
for i,l in enumerate(labels):
 src=fitz.open('sheet/'+l+'.pdf')
 grid=getgrid(i)
 assert len(src)==len(grid)
 toc=[]
 for n,v in marks.items():
  label,temp,tempo=v
  if not label:continue
  pn=next(j for j,s in enumerate(grid) if s[-1]>=n)
  y=next(j for j,b in enumerate(grid[pn]) if b>=n)
  sec=round(start(n))
  name=sections.get(n,temp)
  toc.append([1 if n in sections else 2,f'{label}　{name}    {sec//60}:{sec%60:02d}   |   第 {n} 小节',pn+1, max(0,round(y*790/len(grid[pn]))-8)])
 src.set_toc(toc)
 src.set_metadata({'title':title+'　'+ctitles[i],'subject':'Valse des cendres · II','creator':'LilyPond 2.24.3','keywords':'钢琴五重奏 · Piano Quintet'})
 target=out/('Parts/'+str(i)+'-'+l+'.pdf' if i else 'II-Score.pdf')
 src.save(target,garbage=4,deflate=True)
 with fitz.open(target) as check:
  assert check.get_toc()==[r[:3] for r in toc]
  for p in check:
   assert p.get_pixmap().digest==src[p.number].get_pixmap().digest
 print(l,len(src),'pages',toc[0],toc[5],toc[11],flush=True)
 outfiles.append((target,('分谱/'+str(i)+' '+ctitles[i] if i else '第二乐章 总谱')+'.pdf'))
for ext in ['mp3','musicxml']:
 f=out/('II.'+ext)
 outfiles.append((f,'第二乐章 灰·木·白.'+ext))
a=ET.parse(str(out/'II.musicxml'))
assert all(len(p.findall('measure'))==264 for p in a.findall('part'))
assert len(a.findall('.//pitch'))==7155
raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(out/'II.mp3'),'-f','f32le','-acodec','pcm_f32le','-'])
audio=np.frombuffer(raw,'<f4').reshape(-1,2)
print('decoded',len(audio)/44100,'peak',20*np.log10(np.max(abs(audio))))
assert len(audio)==300*44100 and np.isfinite(audio).all() and np.max(abs(audio))<1
outfiles.append((out/'Guide.pdf','排练与聆听指南.pdf'))
outfiles.append((out/'Credits.txt','录音素材来源.txt'))
z=out.with_suffix('.zip')
with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as archive:
 for f,nm in outfiles:archive.write(f,'灰烬圆舞曲 II/'+nm)
with zipfile.ZipFile(z) as a:
 assert a.testzip()==None
 for f,nm in outfiles:assert a.read('灰烬圆舞曲 II/'+nm)==f.read_bytes()
 print(z.resolve(),z.stat().st_size)
