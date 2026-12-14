from perform import *
from scipy.fft import rfft
def pitch(x,k):
 n=max(16384,2**int(np.ceil(np.log2(len(x)))))
 y=np.abs(rfft(x*np.hanning(len(x)),n))
 # instantaneous pitch estimates, including the octave above and below
 mid=np.arange(-14,15,.035)+k
 f=440*2**((mid-69)/12)
 h=np.arange(1,8)
 P=np.interp((f[:,None]*h).ravel()*(n/S),np.arange(len(y)),y,right=0).reshape(-1,len(h))
 scr= (P**.65/h**.5).sum(1)
 pk=mid[np.argmax(scr)]
 near=np.where(abs(mid-k)<.90)[0]
 ne=mid[near[scr[near].argmax()]]
 def fundamental(m):
  return max(y[(np.arange(len(y))*S/n>m*.968) & (np.arange(len(y))*S/n<m*1.032)])/np.max(y)
 return pk,ne,fundamental(440*2**((k-69)/12))
for j in range(4):
 a=sf.read(f'part{j}.wav',dtype='float32')[0]
 counts=defaultdict(list);bad=[]
 for e,line in zip(notes_for(j),open(f'part{j}.log')):
  if e.gl or e.art=='hgliss':continue
  start=e.sec0+min(.037,e.duration*.13)
  end=e.sec0+min(.31,e.duration*.9)
  pk,ne,h=pitch(a[round(S*start):round(S*end)],e.k)
  counts[e.art].append(abs(ne-e.k))
  if abs(ne-e.k)>.49 or abs(pk-e.k)>8 and h<.028:bad.append((e.n,e.k, round(float(pk),2),round(float(ne),2),round(float(h),3),line.split()[-1]))
 print(j,{k:np.round(np.percentile(a,[50,95,99]),2) for k,a in counts.items()},len(bad),bad[:20],flush=True)
