from inspect_trem import *
from scipy.ndimage import maximum_filter1d,uniform_filter1d
def proc(file):
 _,_,nt,v,_=file.stem.split('_')
 p=ref(nt)
 a,s=sf.read(file); assert s==S
 a=a.mean(1)
 a=sig.sosfilt(sig.butter(2,80,btype='high',fs=S,output='sos'),a)
 frames=a[:len(a)//441*441].reshape(-1,441)
 rms=np.sqrt((frames**2).mean(axis=-1))
 q=uniform_filter1d(rms,5)
 good=np.where(q>.115*np.percentile(q,79))[0]
 start=max(0,int(good[0]-1)*441)
 end=min(len(a),int(good[-1]+5)*441)
 b=a[start:end].copy()
 b[:128]*=np.linspace(0,1,128);b[-437:]*=np.linspace(1,0,437)
 F,T,w=sig.stft(b,S,nperseg=4096,noverlap=2048,nfft=8192)
 W=np.abs(w)**2
 W=W[:,W.sum(axis=0)>np.percentile(W.sum(axis=0),20)]
 ks=np.arange(1,min(int(13000/hz(p))+1,13))
 # determine local fundamental, relying on the first 12 harmonics including noisy double strokes
 bins=np.linspace(p-.5,p+.5,241)
 fit=np.zeros((len(bins),W.shape[1]))
 for k in ks:
  target=hz(bins)*k/F[1]
  lower=np.floor(target).astype(int)
  frac=(target-lower)[:,None]
  curve=(1-frac)*W[lower]+frac*W[lower+1]
  fit+=curve**.52/k**.25
 pred=bins[fit.argmax(axis=0)]
 mid=float(np.median(pred))
 dyn=0 if v=='v1' else 2
 out=Path('trem_%d_%.2f.wav'%(dyn,mid))
 sf.write(out,b,S,subtype='FLOAT')
 x,s=sf.read(out)
 print(out,'t=%.2f, rms=%.3f, first100ms-rms=%.3f, pitch q10-q90'%(len(b)/s,np.sqrt((b*b).mean()),np.sqrt((x[:4410]**2).mean())),np.round(np.quantile(pred,[.1,.9]),2))
 return dict(filename=str(out),origin=str(file),midi=round(mid,2),seconds=round(len(b)/s,3),dynamic=dyn)
if __name__=='__main__':
 data=[proc(f) for f in sorted(Path('source').glob('*.wav'))]
 Path('index.json').write_text(json.dumps(data,indent=2))
