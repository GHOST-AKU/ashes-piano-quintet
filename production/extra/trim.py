import numpy as np,soundfile as sf, scipy.signal as ss
from pathlib import Path
S=44100
root=Path('clips')
root.mkdir(exist_ok=True)
def load(f):
 a,s=sf.read(f,always_2d=True)
 assert s==S
 return a.mean(1)
def save(key,hz,src,floor=50,fade=(.002,.022)):
 a=ss.sosfilt(ss.butter(7,floor,btype='highpass',fs=S,output='sos'),src)
 t=np.arange(len(a))/S
 env=np.sin(np.clip(t/fade[0],0,1)*np.pi/2)**2*np.sin(np.clip((t[-1]-t)/fade[1],0,1)*np.pi/2)**2
 a*=env
 m=69+12*np.log2(hz/440)
 fn=root/f'{key}_{m:.2f}.wav'
 a*=.84/abs(a).max()
 sf.write(fn,a,S,subtype='PCM_24')
 print(fn,'dur',round(len(a)/S,3),'peak_sec',round(np.argmax(abs(a))/S,3),'rms',round(np.sqrt(np.mean(a*a)),3))
def cut(a,t0,t1):return a[round(t0*S):round(t1*S)]
x=load('alex.ogg')
for t,hz in [(34.695,224),(35.181,251.7),(35.706,282.7),(36.234,299.5),(36.81,337),(37.33,377),(37.86,421),(38.394,445)]:
 save('col',hz,cut(x,t,t+.375),171,fade=(.002,.06))
for t0,t1,hz in [(42.215,43.223,877),(43.296,44.383,1312),(44.475,45.504,1756),(46.275,48.188,3599)]:
 save('harm',hz,cut(x,t0,t1),hz*.76,fade=(.024,.045))
save('gliss',440,cut(x,48.956,54.118),320,fade=(.02,.11))
for key,hz in [('pont',923),(10652,739.6),(10655,691.5),(10657,843.2),(10660,777),(10653,1427),(10658,1575)]:
 save('harm' if key in [10653,10658] else 'pont',hz,load(f'{key}.mp3'),hz*.71,fade=(.012,.064))
save('snap',78.67,cut(load('661854.mp3'),.206,.92),44,fade=(.001,.075))
