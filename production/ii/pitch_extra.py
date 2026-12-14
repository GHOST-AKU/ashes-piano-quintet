import sys
sys.path.append('..')
from tracking import *
from prepare import f0
for name in sorted(glob('../extra/clips/*wav')+glob('../trem/*wav')):
 p=Path(name)
 if p.stem.startswith('gliss'):continue
 key=float(p.stem.split('_')[-1]);audio=sf.read(p,dtype='float32')[0];s=len(audio)/S
 frames=min(len(audio),int(S*1.6))
 val=f0(audio[:frames],key-13,key+15)
 q=tracking(audio,key)
 result=''
 if q is not None:
  t,e,raw,corr,qual,valid=q
  good=valid&(e>.4*np.percentile(e,75))
  if good.sum():
   np.savez('pool/'+p.stem+'.npz',t=t,e=e,corr=corr,pitch=raw,good=good)
   result='pitch %.2f var %.2f %d%% stable %.2f–%.2f'%(np.median(corr[good]),np.std(raw[good]),100*valid.mean(),min(t[good]),max(t[good]))
 print(p.stem,'%.2fs %.2f'%(s,val),result,flush=True)
