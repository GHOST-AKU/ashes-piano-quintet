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
 for i,(pan,trim) in enumerate([(-.48,-.38),(-.185,-1.15),(.179,.54),(.43,.65),(-.035,1.20)]):
  src=sf.read(f'part{i}.wav',dtype='float32')[0]
  if i==4:
   src+=sf.read('part5.wav',dtype='float32')[0]*.926
   mono=src.mean(axis=1)
   direct=.49*src+.51*mono[:,None]
   src=mono
  else:
   direct=src[:,None]
  weights=([0,0,.5,.75,.5,1,.35,.9,0,0,0,0],
           [0,.55,0,.9,.55,.4,.5,.7,.3,.5,.4,0],
           [-1.65,-.4,-1,-.4,-.9,-.45,-.45,-.55,-.75,-.65,-.3,0],
           [.1,-.9,-.6,-.75,-.6,-.8,-.25,-.4,-2.1,-.55,-.3,0],
           [1.65,.5,.7,1.1,.85,.3,1.65,1.6,1.35,.8,.67,1.08])[i]
  points=[1,5,9,17,21,33,49,55,59,63,71,78]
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
 wet_trim=np.interp(t,[0,46,49,86,88,90,120,125,152,167,180],[.7,.6,-1.45,-1.45,1.75,2.6,2.8,1.05,.45,1.65,2.35])
 ambi*=dbamp(wet_trim-3.6)[:,None]
 result=mains+ambi
 print('dry wet',power(mains),power(ambi))
 # transparent gain rides for an intimate listening distance
 ride=[(1,1.0),(4,.75),(9,.05),(15,-.6),(17,.1),(20,0),(21,-.5),(33,-.6),(37,-.1),(44,-.5),(47,-1.4),(48,-1.5),(49,3.3),(51,3.5),(53,1.8),(55,.3),(58,1.5),(59,0),(63,-.2),(67,-1.1),(68,-1.45),(70,-.25),(71,-.2),(74,1.3),(76,2.25),(78,3.1)]
 result*=dbamp(np.interp(t,[start(n) for n,v in ride],[v for n,v in ride]))[:,None]
 # very gentle attenuation of bow edge
 result=filt(result,35,'high')
 result-=.105*filt(result,3750,'high')
 result*=fall((180-t)/.92)[:,None]
 print('peak',np.max(abs(result)),'rms',power(result),'crest',20*np.log10(np.max(abs(result))/power(result)))
 for a,b in [(1,4),(5,8),(9,16),(17,20),(21,28),(29,36),(37,40),(41,48),(49,52),(53,55),(56,58),(59,62),(63,66),(67,70),(71,74),(75,78)]:
  seg=slice(int(start(a)*S),int(start(b+1)*S))
  print(a,' '.join('%5.1f'% (20*np.log10(power(x[seg]))) for x in parts+[result]),'peak %4.1f'%np.max(abs(result[seg])))
 sf.write('full.wav',result/24,S,subtype='FLOAT')
if __name__=='__main__':mix()
