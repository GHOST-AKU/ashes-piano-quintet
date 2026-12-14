from perform import *
from prepare import f0
for j in range(4):
 stem,_=sf.read(f'part{j}.wav')
 bad=[];errs=[]
 for e in notes_for(j):
  x=stem[round((e.sec0+.012)*S):round((e.sec0+min(e.duration*.95,.23 if e.art=='pizz' else e.duration))*S)]
  pitch=f0(x,max(32,e.k-15),min(102,e.k+22))
  errs.append(abs(e.k-pitch))
  if abs(e.k-pitch)>.51:
   bad.append((e.n,e.k, float(pitch), e.art))
 print(j,np.percentile(errs,[50,90,95,99]),len(bad),bad[:26])
