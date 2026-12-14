from interpretation import *
from pathlib import Path
from scipy import signal as sg
from scipy.ndimage import gaussian_filter1d,map_coordinates
from functools import lru_cache
import soundfile as sf
import sys,os
S=44100
SIZE=180*S
dbamp=lambda x:10**(x/20)
def power(x):return np.sqrt(np.mean(x*x)+1e-14)
def fall(t):return np.sin(1.57079633*np.clip(t,0,1))**2
def filt(a,cut,mode='low',order=2):
 return sg.sosfilt(sg.butter(order,cut,fs=S,btype=mode,output='sos'),a,axis=0).astype('float32')
@dataclass
class Sample:
 file:Path
 key:float
 level:int
 rr:str
low=defaultdict(list)
for f in sorted(Path('pool').glob('*.wav')):
 ins,art,d,m,rr=f.stem.split('_')
 if art=='arco' and not f.with_suffix('.npz').is_file():continue
 if art=='key' and int(d) not in (3,6,9,13):continue
 low[ins,art].append(Sample(f,float(m),int(d),rr))
@lru_cache(48)
def load(f):
 a,s=sf.read(f,dtype='float32');assert s==S
 return a
@lru_cache(144)
def trk(f):
 with np.load(f.with_suffix('.npz')) as d:return {k:d[k] for k in d}
def pick(e,rng):
 ins=['vn','vn2','va','vc','pf','pf'][e.j]
 k=e.k
 if e.art=='sp2':ins='vn'
 if e.j==1 and e.art=='pizz':ins='vn'
 if e.art=='key':
  lane=np.interp(e.dynamic+(.9 if e.accent else 0),[-12,-7,-3,2.4,6],[3,5.1,7.5,10.2,13])+rng.normal(0,.46)
  return min(low['pf','key'],key=lambda z:abs(k-z.key)+abs(lane-z.level)*.65)
 lane=np.interp(e.dynamic+(.85 if e.accent else 0),[-11,-7,-4,-1,3,6],[.02,.31,.70,1.13,1.76,2])
 if 49<=e.n<=58:lane*=.75
 def cost(z):
  return abs(z.key-k)+abs(lane-z.level)*1.12+rng.uniform(0,.34)+(100 if ins=='vn2' and z.key in (86.62,87.86) else 0)
 return min(low[ins,e.art],key=cost)
def warp(a,index):
 if a.ndim==1:return map_coordinates(a,[index],order=3,mode='nearest')
 return np.column_stack([map_coordinates(a[:,i],[index],order=3,mode='nearest') for i in range(2)])
def strike(e,z,rng):
 rate=2**((e.k-z.key)/12)
 piano=e.art=='key'
 a=load(z.file)
 if piano:
  # Trim the mechanical pre-roll while preserving the hammer attack
  early=np.abs(a[:S//4]).max(axis=1)
  x=np.where(early>.035*early.max())[0][0]
  a=a[max(0,x-110):]
  rel=np.interp(e.k,[30,48,64,84],[.45,.31,.21,.17])
  if 21<=e.n<=48:rel*=.45
  if e.n==78:rel=1.32
  onset=e.sec0-.002
 else:
  scale=sg.sosfilt(sg.butter(1,13000,fs=S,output='sos'),a)
  gate=.06*np.max(np.abs(scale[:int(.45*S)]))
  attack=np.where(abs(scale)>gate)[0][0]
  a=a[max(0,attack-220):]
  rel=.09 if e.art=='sp2' else .17
  onset=e.sec0-(.022 if e.art=='sp2' else .006)
  rate*=2**(rng.normal(0,.025)/12)
 count=int(min(len(a)/rate-2,S*(e.duration+rel)))
 t=np.arange(count)/S
 out=warp(a[:int(count*rate)+40],t*(S*rate))
 env=fall(t/.002)*fall((t[-1]-t)/max(.01,min(t[-1]*.5,rel)))
 if piano:
  # Match first 200 ms, retaining natural dynamic and pitch response
  rms=power(out[:int(.19*S)])
  peak=np.max(np.abs(out[:int(.27*S)]))
  strength=(.83*rms+.17*peak/4.0)
  out=out/max(1.e-6,strength)
  if e.dynamic<-7:
   out=filt(out,7200+160*(e.dynamic+7))
  strength=dbamp(e.gain-.35-(.055*max(0,e.k-66)))
  return out*(env*strength)[:,None],onset
 else:
  rms=power(out[:int(.119*S)])
  peak=np.max(np.abs(out))
  strength=.79*rms+.21*peak/4.1
  out=out/max(1e-6,strength)
  if e.art=='pizz':
   out=filt(out,8100 if e.dynamic<-4 else 11000)
  return out*env*dbamp(e.gain),onset
# Extend a steady bow by joining two portions at the same phase.
def sustain(a,needed,pitch):
 length=len(a)
 if length>=needed:return a[:needed]
 fade=min(round(S*.135),length//6)
 if fade<24:raise ValueError((length,needed))
 per=S/(440*2**((pitch-69)/12))
 loc=int(length*.31)
 dis=int(per*1.35+10)
 corr=sg.correlate(a[loc:loc+fade+dis],a[-fade:],mode='valid',method='fft')
 loc+=np.argmax(corr)
 ext=a[loc:].copy()
 u=np.linspace(0,1,fade)
 tail=a[-fade:]
 den=np.clip(np.dot(tail,ext[:fade])/(power(tail)*power(ext[:fade])*fade),0,1)
 a0=np.sqrt(1-u);a1=np.sqrt(u)
 join=(a0*tail+a1*ext[:fade])/np.sqrt(1+2*den*a0*a1)
 return np.concatenate([a[:-fade],np.tile(np.r_[join,ext[fade:-fade]],int(np.ceil((needed-length)/(len(ext)-fade)))),tail])[:needed].astype(np.float32)
def bow(e,z,rng):
 q=trk(z.file)
 a=load(z.file)
 speed=2**((e.k-z.key)/12)
 t,level=q['t'],q['e']
 tg=t[q['good']]
 first,last=tg[0],tg[-1]
 quick=21<=e.n<=48
 cloud=49<=e.n<=58
 leg=bool(e.approach)
 soft=e.dynamic<-5
 attack=.036 if leg else (.026 if quick else (.116 if soft else .078))
 if e.accent:attack=.016 if quick else .043
 if cloud:attack=.19 if not leg else .074
 if e.n==78:attack=.17
 attack*=rng.uniform(.8,1.17)
 early=attack*(.5 if quick else .55)
 if e.connected:release=.062 if not quick else .044
 else:release=.075 if quick else (.18 if soft else .129)
 if e.n==78:release=.56
 release*=rng.uniform(.91,1.09)
 length=e.duration+early+release*.68
 n=int(S*length)
 T=np.arange(n)/S
 # Vary bow position and onset, with a more gradual contact on a new downbow
 buffer=min((last-first)*.14,.115)
 if leg or (e.j==0 and z.level==0):
  want=rng.uniform(.04,min(.70,(last-first)*.27))
  begin=first+want
 elif (e.j==0 and z.level==2 and not quick):
  begin=max(0,first-.055)
 elif quick and not e.accent:
  begin=max(0,first+rng.uniform(-.024,.076))
 else:
  begin=max(0,first-speed*attack*.84)
 stop=last-buffer
 if stop-begin<.35:begin=max(first-.12,0)
 assert stop-begin>.23,(e,z,first,last)
 # Center the recorded pitch without flattening the player's bow action.
 b=a[int(begin*S):int(stop*S)]
 tt=begin+np.arange(len(b))/S
 tune=q['corr']+(.63 if cloud else .12)*(q['pitch']-q['corr'])
 beta=np.interp(tt,t,2**((tune-z.key)/12))
 pos=beta.cumsum()
 vol=gaussian_filter1d(level,3)
 base=np.median(vol[q['good']])
 trim=np.clip((base/(vol+.035*base))**.68,.62,2.12)
 b=b*np.interp(tt,t,trim)
 b=np.interp(np.arange(int(pos[-1])),pos,b).astype('float32')
 b=sustain(b,int(n*speed*1.09+400),z.key)
 # Individual intonation, vibrato and a short left-hand transition inside slurs
 drift=rng.normal(0,.027)
 if e.n>=75:drift*=.45
 hz=[5.88,5.68,5.53,5.15][e.j]+rng.normal(0,.25)
 depth=np.interp(e.dynamic,[-15,-8,-2,5],[.10,.168,.204,.245])
 if quick:depth*=.52
 if e.j==0:depth*=.61
 if 49<=e.n<=58:depth*=.055
 if e.n==78:depth*=.46
 phase=rng.uniform(0,2*pi)+2*pi*hz*T+.35*np.sin(T*5.9)
 vib=np.sin(phase)*depth*fall((T+.055)/min(.42,e.duration*.78+.057))*(1+.14*np.sin(7*T))
 scoop=-.08 if not leg else np.sign(e.approach)*min(.49,abs(e.approach)*.105)
 if cloud:scoop*=.18
 trans=scoop*fall(1-T/(attack+.03))
 index=np.cumsum(speed*2**((drift+vib+trans)/12))
 out=warp(b[:int(index[-1])+20],index)
 out=filt(out,55 if e.j==3 else 100,'high',order=1)
 bright=np.interp(e.dynamic,[-16,-8,-3,4],[3300,5500,7900,11900])
 if cloud:bright*=.74
 if e.j==3:bright*=.86
 out=filt(out,bright)
 # A bow has a point of contact, a swell and a release.
 pos=np.clip((T-early)/e.duration,0,1)
 env=fall(T/attack)*fall((length-T)/release)
 form=1.04 if e.connected else 1.23
 wave=form*np.sin(pi*pos**.84)
 if e.accent:wave+=3.1*np.exp(-T/.09)-1.1*pos
 if not quick:wave+=.255*np.sin(phase+.96)+.28*np.sin(8*T+.3)
 if e.connected:wave+=.39*pos
 if ')' in e.x.flags:wave-=1.21*pos
 if e.n==78:wave-=2*pos*pos
 env*=dbamp(wave+e.gain+e.finish*pos-.91)
 # upper partials are perceptually more prominent high on the E string
 gain=dbamp(-.07*max(e.k-70,0)+(.48 if e.k<49 else 0))
 out*=gain/(.87*power(out)+.13*np.max(np.abs(out))/3.8)
 return out*env,e.sec0-early
def render(j):
 rng=np.random.default_rng(402792+j*100)
 stem=np.zeros((SIZE,2) if j>=4 else SIZE,dtype='float32')
 stats=[]
 for e in notes_for(j):
  z=pick(e,rng)
  out,when=bow(e,z,rng) if e.art=='arco' else strike(e,z,rng)
  i=round(when*S)
  assert 0<=i and i+len(out)<len(stem),(e,i,len(out))
  stem[i:i+len(out)]+=out
  stats.append(f'{e.n:2} {e.k:2} {e.art:5} {e.sec0:8.3f} {e.duration:5.2f} {e.gain:6.1f} {power(out):6.3f} {np.max(abs(out)):6.2f} {z.file.stem}')
 Path(f'part{j}.log').write_text('\n'.join(stats))
 sf.write('part'+str(j)+'.wav',stem,S,subtype='FLOAT')
 print(j, round(power(stem),3),round(np.max(np.abs(stem)),2),flush=True)
if __name__=='__main__':
 for j in sys.argv[1:]:render(int(j))
