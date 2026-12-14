from ashes import *
import numpy as np
from math import sin,cos,pi,exp
from bisect import bisect_right
from dataclasses import dataclass
def tempo_map():
 times=[]
 stretch={1:1.032,2:1,3:.984,4:1.035,5:.984,6:.963,7:.985,8:1.063,
   9:1.03,10:.994,11:.978,12:1.012,13:.971,14:.963,15:1.03,16:1.076,
   17:1.,18:.975,19:1.02,20:1.02,21:1.018,28:1.025,32:.975,37:1.03,39:.978,40:.975,41:1.02,44:.99,45:.984,46:.987,47:1.008,48:1.10,
   49:1.043,50:1.012,51:1,52:.985,53:.977,54:.94,55:1.035,56:1.01,57:1.026,58:1.033,
   59:1.05,60:.99,61:.98,62:1.016,63:.99,64:.98,65:.965,66:.965,67:1.04,68:1.02,69:1.013,70:1.015,
   71:1.008,72:.977,73:.98,74:1.03,75:1.02,76:1.01,77:1.02,78:1.05}
 for n in bars:
  size=t0[n+1]-t0[n]
  for v in np.arange(0,size,.5):
   p=v/size
   base=15/clock(n)*stretch.get(n,1.0)
   if n<21 or n>=59:
    base*=1+.028*cos(2*pi*p+.43)+.009*sin(2*pi*v/2-.26)
    base*=1+.028*cos(2*pi*p-1.7) if n in [1,5,9,17,59,63,67,71,75] else 1
   elif 21<=n<=48:
    base*=1+.008*sin(2*pi*p)+.006*cos(pi*v)
   else:base*=1+.013*cos(p*2*pi)
   if n in [4,8,16,32,55,58,62,70,74] and p>=.62:base*=1+(.045 if n!=32 else .022)*(p-.6)/.4
   if n in [19,20]:base*=1+.14*((n-19+p)/2)**1.9
   if n in [69,70]:base*=1+.13*((n-69+p)/2)**1.6
   if n==77:base*=1+.19*p
   if n==78:base*=1+.39*p*p
   times.append(base)
 times=np.array(times)
 times*=177.18/times.sum()
 return .145+np.cumsum(np.r_[0,times])
times=tempo_map()
def sec(beat):return times[round(beat*2)]
def start(n):return sec(t0[n])
db={'ppp':-15.7,'pp':-11.7,'p':-7.5,'mp':-4.5,'mf':-1.2,'f':2.3,'ff':5.3}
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
def spot(n,j):
 if 1<=n<=4:v=[-1.6,-1.7,3.3,-1.1,-1,-1.6]
 elif 5<=n<=8:v=[.7,-2,1,-1.2,-1,-2]
 elif 9<=n<=16:v=[1.4,-1.75,-1.9,-.5,-1.5,-2]
 elif 17<=n<=20:v=[-2,-2,-2,3,-1,-1]
 elif 21<=n<=28:v=[1,.4,.6,1,.3,-.6]
 elif 29<=n<=32:v=[0,2,0,.5,0,-.5]
 elif 33<=n<=36:v=[.4,-1.8,2.2,-1,-1.5,-2]
 elif 37<=n<=40:v=[-2,-2,-2,-1,2.5,-1]
 elif 41<=n<=48:v=[.2,-.6,-.3,.1,-.9,-1]
 elif n<=58:v=[-1.8,-1.3,-.7,-.6,1,0]
 elif n<=62:v=[-2.6,-2.6,-2.2,3.4,-1.7,-1.7]
 elif n<=70:v=[1,-1.1,-1.8,-.6,-1.6,-1.65]
 elif n<=73:v=[-2,-2,2.4,-1,-1,-1]
 else:v=[.4,-.9,0,-.6,1.6,-.8]
 return v[j]
if __name__=='__main__':
 for j in range(6):dmap(j)
 for n in [*marks,N,t0.__len__()]:print(n,round(start(n),3))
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
 @property
 def n(self):return self.x.n
 @property
 def j(self):return self.x.part
def notes_for(j):
 voice=flat[j]
 rng=np.random.default_rng(2817+109*j)
 dm=dmap(j)
 layer='arco'
 under=False;prev=None
 for i,x in enumerate(voice):
  n=x.n; p=x.pitches; fl=x.flags
  if x.expr.startswith('pizz'):layer='pizz'
  if x.expr in ('arco','ord.','ordinario'):layer='arco'
  if not p:prev=None;continue
  beat=t0[n]+x.beat
  quick=21<=n<=48
  cloud=49<=n<=58
  onset=sec(beat)
  dur=sec(beat+x.length)-onset
  endbar=start(n+1)
  di=dm(beat)
  swell=dm(beat+x.length-.01)-di
  gd=di+spot(n,j)+rng.normal(0,.62)
  if n==78 and j<4:swell=-11
  if n>=75:gd-=.45*(n-75)
  if cloud and j<4:gd-=.7
  if n<21 or n>58:
   gd+=.58*cos(pi*x.beat/3+.15)
   if n in [4,8,16,20,58,70,74,76] and x.beat>=3: gd-=1
  if j<4:
   delay=rng.normal(0,.006 if quick else .011)+[.002,.007,.002,-.005][j]
  else:delay=rng.normal(0,.0035)+(.005 if j==4 else -.004)
  accent=any(k in fl for k in ('>','^'))
  short='.' in fl
  if accent:gd+=3.3 if '^' in fl else 2.05
  if '-' in fl:gd+=.62
  if short and not accent:gd-=.65
  if j>=4:
   art='key'
   length=dur*.94
   if quick:
    length=dur*(.43 if short or accent else (.61 if x.length<=1 else .8))
    if n==48:length=.103
    if '(' in fl or under:length=.98*dur
    if j==5:gd+=.8
   else:
    if n==20:length=dur*.55
    elif cloud:
     length=max(length,min(endbar+.1-onset,dur+1.55))
     if n in (49,50,53,56):length+=.9
     if n==55:length=dur+.23
    elif n>=75:length=max(length,endbar+.24-onset)
    elif 59<=n<=66:
     length=max(length,min(endbar+.06-onset,2.05))
     if j==5:gd-=1.2
    else:
     length=max(length,min(endbar+.04-onset,dur+.41))
    if n==78:length=endbar-onset+.15
   dch=-3.7*np.log10(len(p))
   for q,k in enumerate(x.notes):
    roll=.004+(0 if quick else .005)*rng.random()
    chg= dch+.65*(q-(len(p)-1)*.5)+rng.normal(0,.45)
    if j==4 and k>=80:chg-=.5
    if j==5:chg+=.95
    yield Event(x,k,onset+delay+roll*q,length,gd+chg,0,di+chg,'key',0,False,accent)
  else:
   k=x.notes[0]
   if layer=='pizz':
    art='pizz';length=min(1.22,dur*1.36+.16);gd+=3.1 if quick else 2.25
    until=next((sec(t0[b.n]+b.beat)-onset for b in voice[i+1:] if b.pitches),3)
    length=min(length,until-.045)
   elif quick and j in (0,1) and not under and '(' not in fl and (short or accent or dur<.3):
    art='sp2';length=.182 if short else (.23 if dur<.3 else .315)
    gd+=.85
   else:
    art='arco'
    length=dur
    if quick and not under and '(' not in fl:
     if short or accent:length*=.61 if not accent else .79
     else:length*=.85
    elif short:length*=.5 if '-' not in fl else .69
    elif '(' in fl or under:length*=.998
    else:length*=.975
    if quick and j in (2,3):gd+=.5
    if n==48:length=.143
   conn=under or '(' in fl
   if '(' in fl:under=True
   if ')' in fl:under=False
   if under and not quick:swell+=.27
   if ')' in fl and not quick:gd-=.67
   yield Event(x,k,onset+delay,length,gd,swell,di,art,prev-k if prev is not None and conn else 0,under,accent)
   prev=k if under else None
  if j>=4:
   if '(' in fl:under=True
   if ')' in fl:under=False
