import numpy as np, soundfile as sf
from pathlib import Path
import scipy.signal as sig
import json
S=44100
def hz(m):return 440*2**((m-69)/12)
def nn(f):return 69+12*np.log2(f/440)
def ref(a):return (int(a[1])+2)*12+'C D EF G A B'.index(a[0])
def scan(a):
 f,psd=sig.welch(a,S,nperseg=11025,noverlap=8820,nfft=88200,scaling='spectrum')
 f0=f[np.argmax(psd)]
 peak=sig.find_peaks(psd,distance=35)[0]
 tops=np.argsort(psd[peak])[::-1]
 strongest=f[peak[tops[:5]]]
 return strongest,psd
def analyze():
 for file in sorted(Path('source').glob('*.wav')):
  _,_,nt,v,_=file.stem.split('_')
  p=ref(nt)
  a,s=sf.read(file)
  a=a.mean(1)
  f,psd=scan(a)
  print(nt,v,p,' '.join('%5.2f'%j for j in nn(f)), 'relative partials',' '.join('%5.2f'%j for j in f/hz(p)), 'dur',round(len(a)/S,2),'rms', round((a**2).mean()**.5,4))
if __name__=='__main__':analyze()
