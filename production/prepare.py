import numpy as np,soundfile as sf,re,math,os,sys
import scipy.signal as sig
from pathlib import Path
from glob import glob
from scipy.ndimage import uniform_filter1d
S=44100
out=Path('pool')
out.mkdir(exist_ok=True)
def hz(m):return 440.*2**((m-69)/12)
def note(s):return 12*(int(s[-1])+1)+'C D EF G A B'.index(s[0])-int('b' in s)+int('#' in s)
def f0(a,lo,hi,hint=None):
 n=min(len(a),S*2)
 w=np.abs(np.fft.rfft(a[:n]*np.hanning(n),S*4))
 m=np.arange(lo,hi+.002,.02)
 h=np.arange(1,11)[None,:]
 fs=hz(m[:,None])*h
 pw=np.interp(fs*4,np.arange(len(w)),w,right=0)
 scores=np.sum((pw/(w.max()+1e-8))**.68/h**.52,1)
 if hint is not None:scores*=np.exp(-.1*(hint-m)**2)
 k=m[scores.argmax()]
 return round(k,3)
def env(a):
 x=a[:len(a)//441*441].reshape(-1,441)
 return np.sqrt((x*x).mean(1)+1.e-13)
def save(v,art,dy,x,a,var='0'):
 a=a.astype(np.float32)
 if a.ndim>1: e=env(a.mean(1))
 else:e=env(a)
 mid=np.percentile(e,88)
 ix=np.where(e>max(mid*.045,e.max()*.009))[0]
 if not len(ix): return
 z=max(0,int(ix[0]*441-.012*S))
 b=a[z:min(len(a),int(ix[-1]*441+S*.105))]
 if len(b)<0.105*S:return
 sf.write(out/f'{v}_{art}_{dy}_{x:.2f}_{var}.wav',b,S,subtype='FLOAT')
def iowa():
 for f in sorted(glob("inst/*.aiff")):
  nm=Path(f).name.split('.')
  inst={'Violin':'vn2','Viola':'va','Cello':'vc'}[nm[0]]; art=nm[1]
  dd=next(d for d in nm if d in ['pp','mf','ff'])
  v={'pp':0,'mf':1,'ff':2}[dd]
  st=next(d for d in nm if d.startswith('sul'))[-1]
  base={'vn2':55,'va':48,'vc':36}[inst]+7*({'vn2':'GDAE','va':'CGDA','vc':'CGDA'}[inst].index(st))
  a,s=sf.read(f,always_2d=True); a=a.mean(1)
  assert s==S
  a=sig.sosfilt(sig.butter(2,45,fs=S,btype='high',output='sos'),a)
  e=env(a)
  pizz=art=='pizz'
  mask=uniform_filter1d(e,11) > e.max()*(.030 if pizz else .052)
  stops=np.where(np.diff(np.r_[0,mask,0].astype(int))!=0)[0].reshape(-1,2)
  joined=[]
  for a0,a1 in stops:
   if joined and a0-joined[-1][1]<.85*100:joined[-1][1]=a1
   else:joined.append([a0,a1])
  info=[]
  for i,(a0,a1) in enumerate(joined):
   if a1-a0<(6 if pizz else 75):continue
   b=a[max(0,a0-14)*441:(a1+15)*441] if not pizz else a[max(0,a0-12)*441:min(a0+265, joined[i+1][0]-20 if i<len(joined)-1 else len(e))*441]
   if len(b)<S*.2:continue
   c=b[:int(.8*S)] if pizz else b[int(.39*S):int(2.3*S)]
   m=f0(c,base-.7,min(base+23,98))
   info.append(f'{m:.2f}/{len(b)/S:.1f}')
   if abs(m-round(m))>.43 or m>base+(14 if st==('E' if inst=='vn2' else 'A') else 10):continue
   save(inst,art,v,m,b,st)
  print(Path(f).name,' '.join(info),flush=True)
def vsco():
 for f in sorted(glob('inst/LL*.wav')):
  _,art,n,d,*rr=Path(f).stem.split('_')
  v=0 if d in ('v1','p') else 2
  art={'ArcoVib':'arco','Pizz':'pizz','spic':'sp2'}[art]
  a,s=sf.read(f,always_2d=True); a=a.mean(1)
  assert s==S
  a=sig.sosfilt(sig.butter(2,88,fs=S,btype='high',output='sos'),a)
  m=note(n)+(12 if art=='sp2' else 0)
  x=f0(a[int(.4*S):] if art=='arco' else a[:int(.68*S)],m-1,m+1,m)
  print(Path(f).name,round(x,2),round(len(a)/S,2))
  save('vn',art,v,x,a,rr[0][-1] if rr else '0')
def piano():
 for f in sorted(glob('inst/*v*.flac')):
  n,v=Path(f).stem.split('v')
  if '%' in n:continue
  a,s=sf.read(f,always_2d=True,frames=48000*9)
  a=sig.resample_poly(a.astype(np.float32),147,160,axis=0)
  assert s==48000
  save('pf','key',v,note(n),a)
if __name__=='__main__':
 for func in sys.argv[1:]:globals()[func]()
