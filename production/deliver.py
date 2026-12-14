from pathlib import Path
import fitz,zipfile,subprocess,os,math
import numpy as np
from lxml import etree as ET
from engrave import labels,ctitles
from ashes import *
out=Path('../shared/Valse-des-cendres')
cn='灰烬圆舞曲'
anchor=['A　中提琴主题','B　小提琴的应答','C　跛行的舞步','D　错位的重音','E　半音卡农','F　大提琴再现主题','G　尾声']
pages=[(1,2,3,5,7,8,9),(1,1,1,1,2,2,2),(1,1,1,2,3,3,3)]
ct=[]
for j,lab in enumerate(labels):
 doc=fitz.open('sheet/'+lab+'.pdf')
 doc.set_metadata({'title':cn+' · '+ctitles[j],'subject':'Valse des cendres · 钢琴五重奏','creator':'LilyPond 2.24.3','keywords':'Piano Quintet, 室内乐, 钢琴五重奏'})
 if j==0:
  toc=[[1,f'{mark}    |    第 {bar} 小节',pg] for mark,bar,pg in zip(anchor,[1,9,21,33,49,59,71],pages[0])]
  toc[2].extend([440]);toc[6].extend([440])
  doc.set_toc(toc)
 path=out/(('Parts/'+str(j)+'-'+lab) if j else 'Valse-des-cendres-Score')
 final=path.with_suffix('.pdf')
 doc.save(final,garbage=4,deflate=True)
 test=fitz.open(final)
 assert len(test)==[9,2,2,2,2,3][j]
 for i,p in enumerate(test):
  pix=p.get_pixmap(matrix=fitz.Matrix(1,1))
  assert pix.digest==doc[i].get_pixmap(matrix=fitz.Matrix(1,1)).digest
 ct.append((final,'灰烬圆舞曲/'+('分谱/'+str(j)+' '+ctitles[j]+'.pdf' if j else '灰烬圆舞曲 - 总谱.pdf')))
 print(lab,len(test),final.stat().st_size)
part=out/'Valse-des-cendres.musicxml'
read=ET.parse(str(part))
assert all(len(p.findall('measure'))==N for p in read.findall('part'))
for m in read.iter('measure'):
 n=int(m.get('number'))
 val=sum(int(p.findtext('duration')) for p in m.findall('note') if p.find('chord') is None)-sum(int(p.findtext('duration')) for p in m.findall('backup'))
 assert val==(t0[n+1]-t0[n])*4
ct.append((part,'灰烬圆舞曲/灰烬圆舞曲 - 总谱.musicxml'))
mp3=out/'Valse-des-cendres.mp3'
raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(mp3),'-f','f32le','-acodec','pcm_f32le','-'])
a=np.frombuffer(raw,'<f4').reshape(-1,2)
print('decoded seconds',len(a)/44100,'peak dB',20*np.log10(np.max(abs(a))))
assert len(a)==180*44100 and np.isfinite(a).all() and np.max(abs(a))<1
ct.append((mp3,'灰烬圆舞曲/灰烬圆舞曲.mp3'))
info=out/'Notes.txt'
ct.append((info,'灰烬圆舞曲/演奏提示与音源说明.txt'))
z=out.with_suffix('.zip')
with zipfile.ZipFile(z,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=8) as wr:
 for src,f in ct:wr.write(src,f)
with zipfile.ZipFile(z,'r') as rd:
 assert rd.testzip()==None
 for src,f in ct:assert rd.read(f)==src.read_bytes()
 print(len(rd.namelist()),z.resolve(),z.stat().st_size)
