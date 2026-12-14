from perform import *
from prepare import f0
for j in range(4):
 stem,_=sf.read(f'part{j}.wav')
 bad=[];errs=[]
 for e in notes_for(j):
  x=stem[round((e.sec0+.007)*S):round((e.sec0+min(e.duration*.95,.24 if e.art=='pizz' else e.duration))*S)]
  pitch=f0(x,e.k-.9,e.k+.91)
  errs.append(abs(e.k-pitch))
  if abs(e.k-pitch)>.38:
   bad.append((e.n,e.k, pitch, e.art))
 print(j,np.percentile(errs,[50,90,95,99]),len(bad),bad[:30])
