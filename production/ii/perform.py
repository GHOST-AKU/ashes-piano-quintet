from interpretation import *
from pathlib import Path
from scipy import signal as sg
from scipy.ndimage import gaussian_filter1d,map_coordinates
from functools import lru_cache
import soundfile as sf
import sys,os
S=44100
SIZE=300*S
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
for f in sorted(Path('../pool').glob('*.wav')):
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
 with np.load(f.with_suffix('.npz') if f.parent.name=='pool' else Path('pool')/(f.stem+'.npz')) as d:return {k:d[k] for k in d}
for f in sorted(list(Path('../extra/clips').glob('*.wav'))+list(Path('../trem').glob('trem_*.wav'))):
 fields=f.stem.split('_')
 low['extra',fields[0]].append(Sample(f,float(fields[-1]),1 if len(fields)==2 else int(fields[1]),'0'))
def pick(e,rng):
 art=e.art
 if art=='hgliss':return low['extra','gliss'][0]
 if art in ['snap','col','harm','pont','trem']:
  lane=0 if e.dynamic<-4.5 else 2
  adj=e.k
  if art=='col':
   adj=max(e.k,59)+rng.uniform(-1.2,1.32)
   return min(low['extra','col'],key=lambda z:abs(z.key-adj)+(9 if z.key<58 else 0))
  if art=='trem' and e.j>1 and e.k<58:
   return min(low[['va','vc'][e.j-2],'arco'],key=lambda z:abs(z.key-adj)+abs(lane-z.level)*.77+rng.uniform(0,.33))
  return min(low['extra',art],key=lambda z:abs(z.key-adj)+abs(lane-z.level)*1.35+rng.uniform(0,.5))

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
  if 9<=e.n<=168 or 197<=e.n<=256:rel*=.35
  if e.n==264:rel=1.02
  onset=e.sec0-.002
 else:
  scale=sg.sosfilt(sg.butter(1,13000,fs=S,output='sos'),a)
  gate=.06*np.max(np.abs(scale[:int(.45*S)]))
  attack=np.where(abs(scale)>gate)[0][0]
  a=a[max(0,attack-220):]
  rel=.036 if e.art=='sp2' else .105
  onset=e.sec0-(.012 if e.art=='sp2' else .006)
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
def stick(e,z,rng):
 # Keep the click of the stick and the resonance of the stopped string independent.
 a=load(z.file)
 col=e.art=='col'
 rate=2**((e.k-z.key+rng.normal(0,.035))/12)
 tap=1 if col else 0
 peak=np.where(abs(a)>.068*np.max(abs(a[:4500])))[0][0]
 a=a[max(peak-140,0):]
 dur=min(e.duration+(.078 if col else .118),.42 if col else .64)
 T=np.arange(int(dur*S))/S
 def at(r):
  index=T*r*S
  return warp(a,index)*fall((len(a)-1-index)/250)
 y=at(rate)
 if col:
  # A brief layer of the original, untransposed bow attack supplies the wood sound.
  hit=at(rng.uniform(.85,1.17))
  y=.82*y+.55*hit*fall(1-T/.038)
  if e.k<55:y=filt(y,6200)
 else:
  y=.88*y+.41*at(rng.uniform(.93,1.07))*fall(1-T/.016)
 y*=fall(T/.0008)*fall((T[-1]-T)/min(.082,dur*.42))
 y*=dbamp(e.gain)/(.81*power(y[:int(.093*S)])+.19*abs(y).max()/3.6)
 return y,e.sec0-.003
@lru_cache(150)
def material(path,nom):
 # Resample each bow against its own measured drift, keeping much of its vibrato
 t=trk(path)
 good=t['t'][t['good']]
 start=good[0];end=good[-1]
 a=load(path)
 off=max(0,start-.081)
 wave=a[int(off*S):int((end-.03)*S)]
 tt=np.arange(len(wave))/S+off
 hz=t['corr']+.14*(t['pitch']-t['corr'])
 idx=np.cumsum(np.interp(tt,t['t'],2**((hz-nom)/12)))
 vol=gaussian_filter1d(t['e'],3)
 base=np.median(vol[t['good']])
 adj=np.clip((base/(vol+base*.038))**.62,.55,2.33)
 a=wave*np.interp(tt,t['t'],adj)
 return np.interp(np.arange(int(idx[-1])),idx,a).astype('float32'),start-off
def pick_trem(e,rng):
 return min(low['extra','trem'],key=lambda z:abs(z.key-(e.k+4))+abs(z.level-(0 if e.dynamic<-4 else 2)))
def bow(e,z,rng):
 if e.art=='hgliss':
  a=load(z.file)[round(S*.723):round(S*4.61)]
  T=np.arange(len(a))/S
  out=filt(a,9500)
  out*=fall(T/.07)*fall((T[-1]-T)/.147)
  return out*(dbamp(e.gain-.68)/power(out)),e.sec0-.02
 d=e.duration
 quick=d<.20
 extreme=d<.104
 soft=e.dynamic<-5
 glass=e.art=='harm'
 near=e.color=='pont' or e.art=='pont'
 tr=e.art=='trem'
 leg=bool(e.approach)
 rate=2**((e.k-z.key)/12)
 mat,first=material(z.file,z.key)
 attack=(.010 if leg else .015 if e.accent else .024) if quick else (.019 if leg else .032 if e.accent else .078 if soft else .047)
 if glass:attack=.062
 if e.n in [262,263,264]:attack=.10
 if e.x.length>=4 and soft:attack+=.034
 attack=min(.37*d,attack*rng.uniform(.85,1.13))
 early=attack*.57
 release=(.018 if e.connected else .023) if extreme else (.023 if e.connected else .043) if quick else (.044 if e.connected else .144 if soft else .086)
 if e.gl:release=.041
 if e.n==264:release=.49
 n=int((d+early+release*.57)*S)
 T=np.arange(n)/S
 pos=np.clip((T-early)/d,0,1)
 init=first+(.18 if e.j==0 and z.level==0 else 0)
 avail=len(mat)/S-init
 if quick or leg or tr or glass or near or e.j==0 and z.level==0:
  begin=init+rng.uniform(.012,max(.03,min(avail*.28,1.65)))
 else:begin=max(0,first-attack*.8)
 vibrato=[5.94,5.71,5.46,5.24][e.j]+rng.normal(0,.26)
 v_width=.052 if quick else .17 if e.dynamic<-3 else .216
 if glass or tr:v_width*=.06
 if e.color in ('pont','tasto') or 169<=e.n<=196:v_width*=.19
 if e.j==0:v_width*=.75
 phase=rng.random()*2*pi+T*2*pi*vibrato+.17*np.sin(T*8)
 vib=v_width*np.sin(phase)*fall((T+.035)/min(.37,d+.07))
 touch=np.sign(e.approach)*min(.34,.065*abs(e.approach)) if leg else -.06
 scoop=touch*fall(1-T/(attack*1.35))
 # A slow initial shift, accelerating through the middle of the slide
 glide=e.gl*fall((pos-.14)/.86)
 idx=np.cumsum(rate*2**((glide+scoop+vib+rng.normal(0,.028 if not glass else .012))/12))
 full=int(idx[-1])+40
 begin=min(int(begin*S),max(0,len(mat)-full))
 a=mat[begin:begin+full]
 if len(a)<full:a=sustain(a,full,z.key)
 out=warp(a,idx)
 out=filt(out,48 if e.j==3 else 99,'high',1)
 cutoff=np.interp(e.dynamic,[-16,-8,-3,5],[4350,5700,7850,11400])
 if e.color=='tasto':cutoff*=.56
 if e.j==3:cutoff*=.81
 if near:
  cutoff=12700
  out=out+.42*filt(out,2100,'high')
 if e.j==0 and e.n<=4:cutoff*=.76
 out=filt(out,cutoff)
 if tr and z.file.parent.name=='pool':
  # Let the low strings keep their own body resonances; modulate bow pressure at irregular intervals.
  angle=rng.uniform(12.4,14.7)*np.pi*T+.28*np.sin(11*T)+rng.uniform(0,np.pi)
  out*=.55+.51*abs(np.sin(angle))
  frag=pick_trem(e,rng)
  noise=load(frag.file)
  rt=2**((e.k-frag.key)/12)
  grain=warp(noise,np.arange(n)*rt+int(.3*S))
  out=.87*out+.23*grain*power(out)/power(grain)
 if tr and near:out*=1+.09*np.sin(T*118.4)
 env=fall(T/attack)*fall((T[-1]-T)/release)
 shape=.76*np.sin(np.pi*pos)+e.finish*pos
 if e.accent:shape+=2.4*np.exp(-T/.062)-.65*pos
 if e.connected:shape+=.4*pos
 if ')' in e.x.flags:shape-=.8*pos
 if not quick:shape+=.27*np.sin(phase+.7)
 if e.gl:shape+=.95*np.sin(np.pi*pos)
 if e.n==264:shape-=3*pos**2
 adj=-max(e.k-72,0)*.083-(.6 if glass else 0)
 amp=dbamp(shape+e.gain-.68+adj)
 out*=amp*env/(.88*power(out)+.12*max(abs(out))/3.6)
 return out,e.sec0-early
def render(j):
 rng=np.random.default_rng(402792+j*100)
 stem=np.zeros((SIZE,2) if j>=4 else SIZE,dtype='float32')
 stats=[]
 for e in notes_for(j):
  z=pick(e,rng)
  out,when=stick(e,z,rng) if e.art in ('snap','col') else strike(e,z,rng) if e.art in ('pizz','sp2','key') else bow(e,z,rng)
  i=round(when*S)
  assert 0<=i and i+len(out)<len(stem),(e,i,len(out))
  stem[i:i+len(out)]+=out
  stats.append(f'{e.n:2} {e.k:2} {e.art:5} {e.sec0:8.3f} {e.duration:5.2f} {e.gain:6.1f} {power(out):6.3f} {np.max(abs(out)):6.2f} {z.file.stem}')
 Path(f'part{j}.log').write_text('\n'.join(stats))
 sf.write('part'+str(j)+'.wav',stem,S,subtype='FLOAT')
 print(j, round(power(stem),3),round(np.max(np.abs(stem)),2),flush=True)
if __name__=='__main__':
 for j in sys.argv[1:]:render(int(j))
