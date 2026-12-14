from ashes import *
from math import cos,sin,exp,pi
import numpy as np
from dataclasses import dataclass
db={'ppp':-17,'pp':-12.5,'p':-8.7,'mp':-5.6,'mf':-2.1,'f':1.3,'ff':4.3,'fff':6.3,'sfz':5,'fp':2}
def tempo_map():
 dt=[]
 for n in bars:
  span=t0[n+1]-t0[n]
  d=15/clock(n)
  for i in range(span*2):
   a=i/(2*span)
   speed=1+.006*np.cos(2*pi*(n-1+a)/8)+.004*np.sin(a*2*pi)
   if n in [1,5,9,25,33,57,73,105,121,137,153,169,185,201,205,217,233,257]:speed+=.022*(1-a)
   if n in [4,8,24,40,56,72,88,104,120,136,152,168,184,200,216,232,248,256]:speed+=.014*a
   if 25<=n<=40 or 137<=n<=144 or 201<=n<=216:speed+=.014*np.cos(2*pi*a-.6)+.024*np.sin(2*pi*(n+a)/4)
   if 169<=n<=184:speed+=.022*np.cos(2*pi*(n+a)/8)
   if n>=261:speed+=.065*(n+a-261)
   dt.append(speed*d)
 return .13+np.cumsum(np.r_[0,dt])*297.21/np.sum(dt)
times=tempo_map()
def sec(beat):return times[round(beat*2)]
def start(n):return sec(t0[n])
def dmap(part):
 steps={}
 for x in flat[min(part,4)]:
  if x.dyn or x.hair:steps[t0[x.n]+x.beat]=(x.dyn,x.hair)
 ts=list(steps)
 dd=[];current=-9
 for i,t in enumerate(ts):
  d,h=steps[t]
  if d:current=db[d]
  if h:
   nx=ts[i+1]
   nxt=steps[nx][0]
   end=db[nxt] if nxt else current+(4.3 if h=='<' else -4.3)
   if (h=='<')!=(end>=current) or abs(end-current)<.01:
    print('hair',part,t,steps[t],steps[nx])
    end=current+(3.5 if h=='<' else -3.5)
   dd.extend([(t,current),(nx-.001,end)])
   current=end
  else:
   if len(dd):dd.append((t-.001,current))
   dd.append((t,current))
 a,b=np.array(dd).T
 return lambda t:np.interp(t,a,b)
@dataclass
class Event:
 x:Note
 k:int
 sec0:float
 duration:float
 gain:float
 finish:float
 dynamic:float
 art:str
 approach:int
 connected:bool
 accent:bool
 gl:int
 color:str
 @property
 def n(self):return self.x.n
 @property
 def j(self):return self.x.part
def notes_for(j):
 rng=np.random.default_rng(5673+j)
 dm=dmap(j)
 part=flat[j]
 col='normal'
 prev=None;slur=False
 for i,x in enumerate(part):
  n=x.n
  if x.expr.startswith('col legno'):col='col'
  if x.expr.startswith('sul pont'):col='pont'
  if x.expr.startswith('sul tasto'):col='tasto'
  if x.expr.startswith('pizz'):col='pizz'
  if x.expr.startswith(('ord','arco','flautando')):col='normal'
  if not x.pitches:prev=None;continue
  bt=t0[n]+x.beat
  tm=sec(bt)
  dur=sec(bt+x.length)-tm
  fl=x.flags
  onset=tm+rng.normal(0,[.0018,.0038,.004,.0043,.0022,.0028][j])+[0,.004,.002,-.002,-.002,-.004][j]
  dyn=dm(bt); swell=dm(bt+x.length-.012)-dyn
  last=n>=262
  if last:swell-=4 if n!=264 else 11
  v=dyn+rng.normal(0,.57)
  wood=73<=n<=168
  fast=x.length<=1
  short='.' in fl
  acc='>' in fl or '^' in fl
  if bt==t0[n]:v+=.67
  if '(' in fl:v+=.48
  if ')' in fl:v-=.62
  if acc:v+=1.72 if '^' in fl else 1.22
  if short:v-=.83
  if j==0:
   v+=1.65 if not 201<=n<=216 else -.3
   if 169<=n<181:v+=1.15
   if n<3:v-=1.2
  else:v-=[0,1,1.05,.4,.65,.4][j]
  if j>=4:
   if n<9 or 25<=n<=40 or 169<=n<=200 or 205<=n<=206 or n>=257:
    length=dur+min(.69,max(0,start(n+1)-tm-dur)+.06)
    if 169<=n<=184:length+=.65
    if short or acc and fast:length=min(length,.18)
   else:
    length=dur*(.52 if short else .74 if acc else .97)
    if wood:length*=.82
    if 9<=n<=24 and not short:length+=.047
   if n==264:length=dur+.08
   for q,k in enumerate(x.notes):
    s= .48*(q-.5*len(x.notes)) + rng.normal(0,.39)-4.5*np.log10(len(x.notes))
    if k<34:s-=1.1
    if n>=262:s+=2.1
    if wood:s+=.55
    yield Event(x,k,onset+.0027*q,length,v+s,0,dyn+s,'key',0,False,acc,0,'')
   continue
  k=x.notes[0]
  if j==0 and 177<=n<=179:
   if n==177 and x.beat==0:
    yield Event(x,k,onset,start(180)-tm,v+2,1,dyn,'hgliss',0,False,False,0,'')
   continue
  approach=prev-k if prev is not None else 0
  if '(' in fl:slur=True
  if ')' in fl:slur=False
  nextk=part[i+1].notes[0] if 'g' in fl else k
  if 'o' in fl: art='harm'
  elif 'b' in fl:art='snap'
  elif col in ['pizz','col']:art=col
  elif 't' in fl:art='trem'
  elif col=='pont' and j<=1:art='pont'
  elif j<=1 and fast and (short or acc or wood and not slur and not approach) and not 'g' in fl:art='sp2'
  else:art='arco'
  length=dur
  if art in ['snap','col','pizz','sp2']:
   sust={'snap':.41,'col':.218,'pizz':.31,'sp2':.142}[art]
   rest=part[i+1].length if i+1<len(part) and not part[i+1].pitches else 0
   length=min(dur*(1+rest/x.length),sust)
   v+=dict(snap=1.6,col=3.9,pizz=2.8,sp2=1.2)[art]
  elif short:length*=.62
  elif acc and not slur:length*=.86
  if 't' in fl:v-=.36
  if 'o' in fl:v-=.7
  if 49<=n<=56 and j==3:v-=1.3
  yield Event(x,k,onset,length,v,swell,dyn,art,approach,slur,acc,nextk-k,col)
  prev=k if slur else None
if __name__=='__main__':
 from collections import Counter
 for j in range(6):
  notes=list(notes_for(j));print(j,len(notes),Counter(e.art for e in notes))
 print([(k,round(start(k),2)) for k in [*marks,N,N+1]])
