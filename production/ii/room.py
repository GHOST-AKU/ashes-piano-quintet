from perform import *
import scipy.signal as sig
def room(idx,pan):
 rng=np.random.default_rng(2554+idx*51)
 t=np.arange(round(2.68*S))/S
 # high frequencies decay faster, with reflections becoming dense after 70 ms
 response=[]
 diffuse=rng.normal(0,1,len(t))
 early_lags=np.array([.0106,.0162,.0217,.0276,.0305,.0352,.042,.053,.061,.072,.083])
 early_lags+=rng.uniform(-.0014,.0014,len(early_lags))
 loc=rng.uniform(-1,1,len(early_lags))
 for side in [-1,1]:
  early=np.zeros(len(t))
  for i,delay in enumerate(early_lags):
   pt=round(S*(delay-.00038*side*(.3*pan+.7*loc[i])))
   early[pt]=(-1 if i in (3,6,7,10) else 1)*(1+.49*side*loc[i])*exp(-17*delay)*rng.uniform(.81,1.13)
  early=filt(early,6200,order=1)
  early/=np.sqrt(np.sum(early*early))
  noise=rng.normal(0,1,len(t))+.41*diffuse
  slow=filt(noise,680)
  middle=filt(noise,4900)-slow
  fast=filt(noise,11500)-slow-middle
  decay=slow*1.2*np.exp(-t*3.06)+middle*.83*np.exp(-t*3.95)+fast*.36*np.exp(-t*5.88)
  decay*=fall((t-.024)/.054)
  decay/=np.sqrt(np.sum(decay*decay))
  response.append((.48*early+.882*decay).astype('float32'))
 return np.stack(response,axis=1)
def mix():
 mains=np.zeros((SIZE,2),np.float32)
 ambi=np.zeros_like(mains)
 parts=[];t=np.arange(SIZE,dtype=np.float32)/S
 for i,(pan,trim) in enumerate([(-.28,-.7),(-.55,-.45),(.27,.48),(.46,.45),(-.01,.69)]):
  src=sf.read(f'part{i}.wav',dtype='float32')[0]
  if i==4:
   src+=sf.read('part5.wav',dtype='float32')[0]*.926
   mono=src.mean(axis=1)
   direct=.49*src+.51*mono[:,None]
   src=mono
  else:
   direct=src[:,None]
  points=[1,9,25,41,57,73,89,105,121,137,153,161,169,177,181,185,201,217,233,241,249,257,262]
  weights=[
  [-.5,0,-.8,-.45,0,-.2,-.7,-.4,-.35,-.8,0,.6,1,-.75,.25,.85,1.5,.2,0,.5,.5,.5,1],
  [0,.5,.45,1,-.9,1,1,0,.75,.5,.4,-.9,1.5,0,0,-.25,0,-.55,.75,0,-.5,0,0],
  [.5,.1,0,.5,-.7,.5,-.9,0,.2,.15,-.3,-1.2,0,-.6,.35,-.4,0,-1,.75,0,-.6,-.4,0],
  [0,.85,-.25,.8,-.3,-1.8,2,.5,-2.1,0,0,1,.5,.4,.75,.2,0,0,1.65,.4,-.6,0,-1],
  [0,.75,0,1,.5,1,.5,.25,0,.8,0,.2,1.5,.5,.25,-.15,0,.25,0,.5,-.4,-1,1]
  ][i]
  starts=[start(n) for n in points]
  fac=dbamp(np.interp(t,np.array([[x-.35,x+.15] for x in starts]).ravel(),[q for r,v in enumerate(weights) for q in (weights[max(0,r-1)],v)])).astype('float32')
  direct=direct*fac[:,None]
  src=src*fac
  xy=np.sqrt(np.array([1-pan,1+pan],dtype='float32')*.5)*dbamp(trim)
  mains+=direct*xy
  send=src*dbamp(trim + [-10.7,-10.3,-10.2,-10.3,-11.9][i])*.7071
  ir=room(i,pan)
  for ch in [0,1]:
   wet=sig.oaconvolve(send,ir[:,ch])[:SIZE]
   ambi[:,ch]+=wet
  parts.append(src*dbamp(trim))
  print(i, power(src),power(wet))
 # keep the rooms of the bass and treble clear
 ambi=filt(ambi,95,'high',1)
 wet_trim=np.interp(t,[0,65,89,93,150,186,189,190,210,212,227,241,245,262,288,292,293,300],[0,0,-1,-2.4,-2,-1,-1,3.8,3,1,0,1,0,-1,.6,.6,3,3])
 ambi*=dbamp(wet_trim-3.45)[:,None]
 result=mains+ambi
 print('dry wet',power(mains),power(ambi))
 ride=[(1,.7),(8,.45),(9,-.1),(16,0),(20,-.2),(24,-.7),(25,-.25),(34,-.25),(40,-.65),(41,0),(55,-.3),(57,-1),(71,-1.65),
 (72,-1.35),(73,.95),(85,.2),(89,.35),(101,-.65),(105,0),(120,-.4),(121,.25),(136,0),(137,1),(145,0),(153,-.8),(168,-1.15),
 (169,2.5),(174,2),(177,.2),(185,0),(192,-.25),(200,-1),(201,.55),(206,1.15),(212,.2),(217,-.55),(232,-1.2),(233,-.8),(249,-1.15),(256,-1.6),(257,-.85),(261,-.5),(262,3.45),(264,4.1)]
 result*=dbamp(np.interp(t,[start(n) for n,v in ride],[v for n,v in ride]))[:,None]
 result=filt(result,32,'high')
 result-=.159*filt(result,3900,'high')
 result*=fall((300-t)/.84)[:,None]
 print('peak',np.max(abs(result)),'rms',power(result),'crest',20*np.log10(np.max(abs(result))/power(result)))
 for a,b in zip(marks,list(marks)[1:]+[265]):
  seg=slice(int(start(a)*S),int(start(b)*S))
  print(a,' '.join('%5.1f'% (20*np.log10(power(x[seg]))) for x in parts+[result]),'peak %4.1f'%np.max(abs(result[seg])))
 sf.write('full.wav',result/32,S,subtype='FLOAT')
if __name__=='__main__':mix()
