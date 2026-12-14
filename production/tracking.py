import numpy as np, soundfile as sf, os, sys
from scipy.ndimage import median_filter, gaussian_filter1d
from scipy import signal as sg
from scipy.fft import rfft,irfft
from glob import glob
from pathlib import Path
S=44100
def hz(m):return 440*2**((m-69)/12)
def tracking(audio,p):
 step=S//50
 # Normalized autocorrelation at the local fundamental
 T=S/hz(p)
 half=round(max(.034*S,3.9*T))
 d1,d2=int(round(T*2**(-.85/12)))-1,int(round(T*2**(.85/12)))+2
 wins=np.lib.stride_tricks.sliding_window_view(np.pad(audio,half),half*2)[::step]
 size=int(2**np.ceil(np.log2(half*2+d2)))
 F=rfft(wins,n=size)
 energy=np.cumsum(wins**2,axis=1)
 r=irfft(F.real**2+F.imag**2,n=size)[:,d1:d2]
 both=np.arange(d1,d2)
 a=energy[:,::-1][:,both];b=energy[:,[-1]]-energy[:,both-1]
 c=r/np.sqrt(np.maximum(a*b,1e-15))
 im=np.argmax(c,axis=1)
 ind=np.arange(len(im))
 x=c[ind,np.maximum(0,im-1)];y=c[ind,im];z=c[ind,np.minimum(len(both)-1,im+1)]
 u=np.where((im>0)&(im<len(both)-1),.5*(x-z)/np.minimum(x+z-2*y,-1e-8),0.)
 mid=p+12*np.log2(T/(both[im]+u))
 rms=np.sqrt(energy[:,-1]/(2*half))
 valid=(y>.61)&(rms>np.percentile(rms,80)*.12)&(np.abs(mid-p)<.79)
 if valid.sum()<2:return None
 fund=np.interp(ind,ind[valid],mid[valid])
 pitch=median_filter(fund,3)
 corr=gaussian_filter1d(pitch,4.6)
 return ind/50,rms,pitch,corr,y,valid
if __name__=='__main__':
 tags=[]
 for f in sorted(glob('pool/*arco*')):
  inst,a,v,p,s=Path(f).stem.split('_')
  m=float(p)
  if m>89:continue
  x=sf.read(f,dtype='float32')[0]
  tr=tracking(x,m)
  if tr is None:
   print('none',f)
   continue
  t,e,pitch,corr,y,valid=tr
  good=(e>np.percentile(e,75)*.48)&valid
  if not good.sum():continue
  dur=t[good][-1]-t[good][0]
  vib=np.std((pitch-corr)[good])
  drift=np.std(corr[good])
  print(Path(f).stem, 'start %.2f end %.2f' %(t[good][0],t[good][-1]),'hit %.2f vibr %.2f drift %.2f mean %.2f'%(valid.mean(),vib,drift,corr[good].mean()))
  np.savez(f[:-4]+'.npz',t=t,e=e,pitch=pitch,corr=corr,good=good)
