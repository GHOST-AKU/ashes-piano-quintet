from dataclasses import dataclass
import re
from itertools import chain
from collections import defaultdict
def midi(s):return 12*(int(s[-1])+1)+'C D EF G A B'.index(s[0])+s.count('#')-s.count('b')
def name(n):return ('C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B')[n%12]+str(n//12-1)
@dataclass
class Note:
 n:int
 part:int
 beat:float
 length:float
 pitches:list
 flags:str=''
 dyn:str=''
 hair:str=''
 expr:str=''
 full:bool=False
 @property
 def notes(self):return [midi(p) for p in self.pitches]
dynamics=['ppp','pp','p','mp','mf','f','ff','fff','sfz','fp']
def parse(n,part,s,count):
 result=[]; beat=0;dyn=hair=expr=''
 for item in s.split():
  if item in dynamics: dyn=item;continue
  if item in ('<','>','!'):hair=item;continue
  if item.startswith('@'):expr=item[1:].replace('_',' ');continue
  mat=re.fullmatch(r'([A-Ga-grR0-9#,b]+)(?::(\d+|s|d))?([-.*~>()^=togb]*)',item)
  assert mat,(item,n)
  chord,d,flags=mat.groups()
  duration=count if chord=='R' else (.5 if d=='s' else 1.5 if d=='d' else int(d or '1'))
  pitches=[] if chord in ['r','R'] else chord.split(',')
  for p in pitches:assert re.fullmatch('[A-G][#b]?[0-8]',p),(p,item)
  result.append(Note(n,part,beat,duration,pitches,flags,dyn,hair,expr,chord=='R'))
  beat+=duration;dyn=hair=expr=''
 if beat!=count:print('BEATS',n,part,beat,count,s)
 assert not (expr or dyn or hair),s
 return result
meters={};bars={};t0={1:0}
def M(ts,*v):
 assert len(v)==6
 n=len(bars)+1
 meters[n]=ts
 count=int(ts[0])*8//int(ts[1])
 bars[n]=[parse(n,i,part,count) for i,part in enumerate(v)]
 t0[n+1]=t0[n]+count
def w(*v):M('34',*v)
def h(*v):M('44',*v)
names=['Violino I','Violino II','Viola','Violoncello','Pianoforte','Pianoforte']
short=['Vl. I','Vl. II','Vla.','Vc.','Pf.','Pf.']
marks={1:('A','Presto pesante',184),9:('B','Implacabile',192),25:('C','Cantabile, ma presto',184),41:('D','Più mosso',196),57:('E','Feroce',200),
73:('F','Prestissimo secco',204),89:('G','Incalzando',210),105:('H','Volante',216),121:('I','Meccanico',212),137:('J','Valzer grottesco',204),153:('K','Rabbioso',220),
169:('L','Gelido',192),185:('M','Stretto',208),201:('N','Cadenza, a tempo',216),217:('O','Allucinato',220),233:('P','Precipitando',228),249:('Q','Senza respiro',228),257:('','Largo il gesto',208)}
remarks={7:'cresc. molto',21:'con furia',37:'stringendo',65:'martellato',81:'sottovoce',117:'sempre più forte',149:'senza rall.',165:'secco',181:'cresc.',197:'con forza',213:'quasi gridando',229:'al limite',253:'tutta forza',263:'morendo'}
def clock(n):return [v[2] for k,v in marks.items() if k<=n and v[2]][-1]
def no(n):return name(n) if isinstance(n,int) else n
def nt(n,d=1,f=''):
 if type(n)==tuple or type(n)==list:n=','.join(map(name,sorted(set(n))))
 return (no(n) if n else 'r')+('' if d==1 and "b" not in f else ':s' if d==.5 else ':d' if d==1.5 else ':'+str(d))+f
def seq(*parts):return ' '.join(parts)
def group(v,d=.5,s='slur'):
 return seq(*(nt(x,d,('(' if i==0 else ')' if i==len(v)-1 else '') if s=='slur' else ('>' if i==0 else '.' if s=='bite' else '') if s in ['bite','push'] else s) for i,x in enumerate(v)))
def tup(q,a=0):return [x+a for x in q]
def fig(root,k=0,t='slur'):
 return group(tup(pattern[k],root),.5,t)
pattern=[
 [0,1,7,3],[0,1,3,7],[7,5,3,1],[0,-1,0,3],[0,3,7,8],[7,3,1,0],[0,-2,-3,-5],[0,2,3,5],
 [0,1,0,-1],[0,3,1,0],[0,-1,-5,-6],[0,4,7,10],[0,-1,5,1],[0,5,4,5],[0,-1,-3,-4],[0,1,3,4],
 [0,2,4,6],[0,-3,-6,-9],[0,7,0,7],[0,6,0,5],[0,0,1,0],[0,2,5,8],[0,1,-1,0],[0,3,6,9],
 [0,1,5,6],[0,-2,-4,-6],[0,2,1,3],[0,5,3,1],[0,2,5,7],[0,-2,-5,-7],[0,1,2,3],[0,-1,-2,-3]]
def line(*cells):
 return seq(*(fig(*e) if type(e)==tuple else e for e in cells))
def tune(keys,durs,flags=''):
 return seq(*(nt(k,d,flags[i] if i<len(flags) else '') for i,(k,d) in enumerate(zip(keys,durs))))
def pad(k,l=8,fl=''):return nt(k,l,fl)
def gap(n):
 return {0:'',1:'r',2:'r:2',3:'r:2 r',4:'r:4',5:'r:4 r',6:'r:6',7:'r:4 r:2 r',8:'r:8',9:'r:6 r:3'}[n]
def hits(l,pts,notes,flag='.',acc=()):
 if not pts:return 'R'
 res=[];u=0
 for ix,a in enumerate(pts):
  assert a>=u and a<l,(a,pts,l)
  if a>u:res.append(gap(a-u))
  res.append(nt(notes[ix%len(notes)],1,'>' if a in acc else flag))
  u=a+1
 if u<l:res.append(gap(l-u))
 return seq(*res)
def A(q,f=''):return nt(q,2,f)
def half(q,f=''):return nt(q,4,f)
def fx(*v):return seq(*v)
def octv(n):return (n,n+12)
def U(k,dist=7):return (k,k+dist)
def tr(k):return (k,k+1,k+7)
def rest(l):return gap(l)
def one(s):return s.split('|')
# 1–8. A falling bass and the compressed cell from the waltz
h('ff @solo,_sul_G '+line((62,0),(65,8),(62,0),(65,14)),'R','R','R','R','R')
h(line((62,0),(65,3),(70,6),'A4> r'),'R','R','ff D2:6> r:2','R','ff D1,D2:6> r:2')
h(line((62,3),(65,1),(72,8),(72,14)),'R','p < Eb4:8t','p < D2:8','p @con_ped. r:4 D4,Eb4:4','D2,A2:8')
h('A4:2> Ab4:2g D5:2^ r:2','pp A4:8t','mp D4:8t','mp C#2:8','r:2 A4,D5:2 r:4','C#2,G#2:8')
h('p @sul_pont. D5:4t < Eb5:4t','Bb4:8t','C#4:8t','C2:6 r:2','r:4 Eb4,A4:4','C2,G2:4 r:4')
h(line((74,8),(75,8),(76,8),(77,8)),'< B4:8t','< C4:8t','< F#2:4 F2:4','< r:2 C4,F#4:2 D4,G4:2 Eb4,A4:2','F#1,F#2:4 F1,F2:4')
h('f @ord. '+line((74,0),(77,0),(80,0),(83,0)),'f C5:4t C#5:4t','f B3:4t Bb3:4t','f E2:4 Eb2:4','f E4,Bb4:2> r:2 G4,C#5:2> r:2','E1,E2:4 Eb1,Eb2:4')
h('A6:2^ Ab6:2g D5^ r r:2','D5:2^ r:2 Eb4^ r r:2','A3:2^ r:2 D4^ r r:2','D2:2^ r:2 Eb2^ r r:2',
 'F4,A4,D5:2^ r:2 D4,Eb4,A4^ r r:2','D1,D2:2^ r:2 Eb1,Eb2^ r r:2')
# 9–24. Fragmented ritornello
base=[38,38,46,45,43,39,40,45,38,41,44,47,46,43,40,39]
cont=[69,65,65,64,62,67,67,64,69,72,75,78,77,74,71,70]
soli=[
line((74,0),(77,6),(72,3),(74,14)),
line((69,9),(71,8),'A4:2> r', 'F4.'),
line((70,0),(73,14),(69,0),(72,8)),
'E5:3( D5 C#5:2) A4> r',
line((67,1),(74,0),(77,3),(79,6)),
line((75,9),(75,5),'G4( A4 Bb4 D5)'),
line((76,8),(76,0),(79,2),(76,14)),
'C#5( D5 E5 G5) Bb5> A5. G5. E5.',
line((74,0),(77,6),(74,0),(77,3)),
line((77,0),(80,6),(77,0),(80,3)),
line((80,0),(83,6),(80,0),(83,3)),
'B5:2> C6:2g F#6:2^ r:2',
line((89,31),(85,31),(81,31),(77,31)),
line((74,8),(74,6),(69,0),(72,6)),
line((67,9),(66,9),(65,9),(64,9)),
'D4:2> Eb4:2 A4> F4. r:2']
for i,(b,q,lead) in enumerate(zip(base,cont,soli)):
 r=b+12
 k=[0,3,6] if i%4==0 else [2,5] if i%4==1 else [0,4,7] if i%4==2 else [0,2,4]
 v2=half(q,'-')+' '+A(q+1,'(')+' '+A(q-2,')') if i%2==0 else line((q,0),(q+3,6),'r:4')
 va=hits(8,[(p+1)%8 for p in k if p<7],[r+7,r+8,r+6],'-')
 vc=nt(b,6,'>')+' '+A(b-1,'-') if i%2==0 else hits(8,k,[b,b+7,b+1],'-',[k[0]])
 rh=hits(8,k,[U(q-2,6),tr(q-2),U(q,6)],'.',k[::2])
 lh=nt(octv(b-12),4,'>')+' '+half(b+7) if i%2==0 else hits(8,k,[octv(b-12),b+7,octv(b-13)],'.',k[:1])
 if i==7:va=line('A3:4', (57,1),(64,5))
 if i==11:v2='D5:4 F#5:2^ r:2';va='B3:4 C4:2^ r:2'
 if i==15: v2=va='r:4 A4> F4. r:2';vc='Eb2:4 D2^ r r:2';rh='r:4 Eb4,A4^ r r:2';lh='Eb1,Eb2:4 D1,D2^ r r:2'
 h(lead,v2,va,vc,rh,lh)
# 25–40. Slow melody across a furious pulse
roots=[46,43,38,45,41,39,40,45,46,43,48,45,46,47,48,49]
thirds=[4,3,3,4,4,4,3,4,4,3,4,4,4,3,3,4]
mel=one('D5:4( Eb5:2 A5:2)|F5:6( E5:2)|D5:3( C5 D5:2 F5:2)|E5:4( C#5:4)|A5:4( G5:2 F5:2)|Eb5:6( D5:2)|E5:2( G5:2 Bb5:2 A5:2)|G5:4 C#5:2( E5:2)|F5:6( A5:2)|Bb5:4( A5:2 G5:2)|E5:3( F5 G5:2 Bb5:2)|A5:2 G5:2( F5 E5 D5 C#5)')
for i,b in enumerate(roots):
 q=b+12;u=q+thirds[i];f=q+(6 if i in [6,13] else 7)
 if i<12:
  lead=mel[i]
  v2=seq(half(f+5,'t'),half(f+4,'t')) if i in [1,3,5,7,10] else tune([f+5,f+7,f+8],[4,2,2],['(','',')'])
  va=pad(u,8,'-') if i%3!=1 else tune([u,q,q-1],[3,1,4],['(','',')'])
  vc=seq(half(b),A(b+7,'('),A(b+5,')'))
  rh=group([f,u+12,q+12,u+12,f+12,u+12,q+12,u+12],1)
  lh=seq(A(b-12),group([b-5,b,u-12,f-12,u-12,b],1))
 else:
  z=70+i-12
  lead=line((z,1),(z+7,4),(z+15,14),(z+10,2))
  v2=group([z-5,z-4,z+2,z-2],2)
  va=seq(half(u,'t'),half(u-1,'t'))
  vc=tune([b-2,b,b+7,b],[2]*4,['>','.','>','.'])
  rh=group([q+12,q+13,f+12,u+12],2,'push')
  lh=seq(half(octv(b-12),'>'),half(U(b)))
 if i==15:vc='C#3:2> A2. r E3:2> r:2';lh='C#2,C#3:4 A1,A2:2> r:2'
 h(lead,v2,va,vc,rh,lh)
# 41–56. A stretto, each answer a beat closer
D=[62,65,68,71,69,66,63,60,62,63,64,65,67,68,69,73]
for i,r in enumerate(D):
 b=r-24 if r<=71 else 37
 p=[0,3,6] if i%3==0 else [1,4,7] if i%3==1 else [0,2,5]
 if i<8:
  lead=line((r,0),(r+3,1),(r+10,9),A(r+10,'>')) if i%2==0 else line((r+12,5),(r+12,14),A(r+7,'-'),(r+3,8))
  v2=line('r:2',(r,0),(r+3,1),A(r+10,'>')) if i%2==0 else line((r+7,14),half(r+3,'t'),'r:2')
  va=line('r:4',(r-5,0),(r-2,6)) if i%2==0 else tune([r-5,r-6,r-12],[4,2,2],['>','(',')'])
  vc=seq(half(b,'>'),'r:2',A(b+7,'-'))
  rh=hits(8,p,[U(r+3,6),U(r+4,7),U(r+3,5)],'.',p[:1])
  lh=hits(8,p,[octv(b-12),b+7,b+1],'.',p[:1])
 else:
  lead=line((r,3),(r+3,4),(r+11,8),(r+11,1))
  v2=group([r+3,r+2,r+1,r+6,r,r+1,r+7,r+3],1)
  va=hits(8,p,[r-7,r-6,r-8],'-',p)
  vc=pad(b,8,'t')
  rh=hits(8,[1,3,5,7],[U(r+1,6),U(r+2,6)],'.')
  lh=seq(half(U(b-12,12),'>'),half(U(b-11,12),'>'))
 if i==15: lead='A5:2g E6:2> Eb6:2^ r:2';v2='D5:4 A5:2^ r:2';rh='C#5,A5:4 Eb5,Bb5:2^ r:2'
 h(lead,v2,va,vc,rh,lh)
# 57–72. Wedges collapse into low D
for i,b in enumerate([38,45,46,39,40,41,42,43,44,43,42,41,40,39,38,38]):
 z=[74,69,70,75,76,77,78,79,80,79,78,77,76,75,74,74][i]
 if i<8:
  lead=line((z,0,'push'),(z+3,5),(z-2,3),(z,8)) if i%2==0 else line((z,0),(z+3,4),(z+11,14),A(z+7,'^'))
  v2=seq(nt(z-7,3,'>'),nt(z-6,1),half(z-5,'t'))
  va=tune([b+19,b+20,b+19,b+13],[2]*4,['>','.','>','.'])
  vc=seq(half(b,'>'),A(b+7,'-'),A(b+1,'-'))
  rh=seq(A(U(z-7),'>'),'r',nt(U(z-6),1,'>'),'r:2',A(U(z-8),'>'))
  lh=hits(8,[0,3,6],[octv(b-12),b+7,octv(b-12)],'-',[0,3])
 elif i<14:
  lead=line((z+7,14),(z+3,6),(z-2,9),(z-2,6)) if i%2==0 else line((z-7,7),(z-2,1),half(z+5,'t'))
  v2=half(z-1,'t')+' '+half(z+1,'t')
  va=pad(b+14,8,'t');vc=pad(b,8,'>')
  rh=hits(8,[0,2,5],[tr(z-9),tr(z-8),tr(z-9)],'.',[0,5])
  lh=seq(half(octv(b-12),'>'),half(U(b,6)))
 elif i==14:
  lead='D6:2> Eb6:2g A5:2 F5:2>';v2='D5:8t';va='Eb4:8t';vc='D2:8t';rh='D4,Eb4,A4:4> D5,Eb5,A5:4>';lh='D1,D2:8>'
 else:
  lead='D5^ r r:2 r:4';v2=va='R';vc='D2^ r r:2 r:4';rh='D4,Eb4,A4^ r r:2 r:4';lh='D1,D2^ r r:2 r:4'
 h(lead,v2,va,vc,rh,lh)
def wood(l,*v):M({4:'24',5:'58',6:'34',7:'78',8:'44',9:'98'}[l],*v)
def onsets(l,off=0):return [p for p in range(l) if (p-off)%3==0]
def G(l):return {4:[0,2],5:[0,2],6:[0,2,4],7:[0,2,4],8:[0,3,6],9:[0,2,4,6]}[l]
def spoke(l,a,z,kind='.'):
 u=onsets(l,a)
 return hits(l,u,z,kind, [u[-1]] if len(u)>2 else [])
def si(q,n=0):
 return [q,q+1,q+7,q+3,q-1,q,q-6,q-2][n%8]
# 73–88. A wooden clock with three hands
for i,l in enumerate([7,7,5,7,8,8,7,5,9,7,9,7,8,8,7,5]):
 z=[62,62,65,64,67,67,68,69,74,74,75,75,76,77,78,79][i]
 b=[38,38,41,40,43,43,44,45,38,38,39,39,40,41,42,43][i]
 pts=G(l)
 if i<4:
  lead='R' if i<2 else ('r:2 F5:2> E5.' if i==2 else 'D5. Eb5. A5> F5. C#5( D5) r')
 elif i<8:
  lead=line((z,0,'bite'),(z+3,3),group([z+7,z+1,z,z-1][:l-4],1,'bite'))
 elif i<12:
  lead=seq(hits(l-4, [0,2],[z,z+1],'.',[0]),fig(z+7,14),fig(z+3,8))
 else:
  lead=seq(fig(z,0),fig(z+3,6),group([z-2,z+1,z+7,z+3][:l-4],1,'bite'))
 v2=spoke(l,i%3,[62,63,69,65] if i<8 else [69,70,76,72])
 va=spoke(l,(i+1)%3,[55,62,60,56])
 vc=spoke(l,(i+2)%3,[b,b+7,b+1])
 rh=hits(l,pts,[U(z,6),z+7,U(z+1,6),z],'.',[pts[-1]]) if i>=4 else 'R'
 lh=hits(l,[0,l-2],[b-12,b+7],'.',[0]) if i>=3 else 'R'
 if i==15: v2=va=vc='R';lead='G5. Ab5. D6> r:2'
 wood(l,lead,v2,va,vc,rh,lh)
# 89–104. Hocket, leaping minor ninths
for i,l in enumerate([8,8,7,7,8,8,9,7,8,8,7,7,8,8,9,5]):
 z=[62,65,69,72,74,72,69,65,63,66,70,73,75,78,81,82][i]
 b=[38,41,45,48,38,48,45,41,39,42,46,49,39,42,45,46][i]
 pts=G(l);off=i%2
 tail={4:seq(A(z+6,'-'),A(z+2,'-')),3:group([z+7,z+5,z+3],1,'bite'),5:line((z+4,0),'r',A(z+7,'^')),1:'r'}[l-4]
 lead=line((z,0),(z+3,8),tail) if not off else line(group([z+7,z+6,z,z+1],1,'bite'),fig(z+2,5),group([z+1,z-1][:l-6],1,'push'))
 if i==15: lead='Bb5^ r r:2 r'
 v2=seq('r:2',fig(z-5,0),gap(l-4)) if not off else seq(fig(z-5,8),nt(z-3,1,'>'),gap(l-3))
 va=hits(l,[p for p in range(l) if (p+i)%4 in (0,2)],[b+19,b+13,b+14],'.',[2])
 vc=hits(l,[0,4] if l>5 else [0],[b,b+7],'b')
 rh=hits(l,[1,l-2],[U(z+1,6),U(z-2,7)],'.')
 lh=spoke(l,i,[b,b+7,b+6])
 if i in (6,14):rh=seq(half(tr(z-2),'>'),nt(U(z,6),3,'>'),'r:2')
 if i==15:va=vc='R';v2='Eb5^ r r:2 r'
 wood(l,lead,v2,va,vc,rh,lh)
# 105–120. Flying bow, the old pitches collide against the open E string
for i,l in enumerate([8,8,8,8,8,8,8,8,7,7,9,9,8,8,7,5]):
 p=[69,70,72,73,74,73,70,69,68,69,70,71,72,73,74,75][i]
 a=[69,70,72,73,74,73,72,70,69,68,69,70,72,73,74,75,76,77,78]
 if i<8:
  lead=seq(*(group([a[i+k],76,a[i+k+1],76],.5,'slur') for k in (0,1,2,1)))
 elif i<12:
  lead=seq(fig(p,18),fig(p+1,19),fig(p+2,18),nt(p+7,1,'>'),(fig(p+3,3) if l==9 else ''))
 else:
  lead=seq(fig(p,4),fig(p+8,31),fig(p+4,6),gap(l-6)) if l>5 else 'Eb6^ r r:2 r'
 b=p-24
 v2=seq(half(p-6,'t'),nt(p-7,l-4,'t')) if l in [8,7,5] else seq(pad(p-6,6,'t'),nt(p-7,3,'t'))
 va=hits(l,[0,l-3],[b+12,b+13],'-',[0])
 vc=hits(l,G(l)[::2],[b-7,b,b+1],'-',[0])
 rh=spoke(l,2-i,[U(p+3,7),U(p+1,6),U(p+3,7)])
 lh=hits(l,[0,l-3],[octv(b-12),b+5],'.',[0]) if i>=4 else 'R'
 if i==15:va=vc=v2=lh='R';rh='Eb5,E5,Bb5^ r r:2 r'
 wood(l,lead,v2,va,vc,rh,lh)
# 121–136. Five, seven and three strokes phased against the barline
for i,l in enumerate([8,8,8,8,8,8,8,8,9,7,9,7,8,8,7,5]):
 phase=[0,1,7,3,6,0,-1,5,1,4,0,1,3,7,8,7,5,3,1,0]
 z=[74,74,74,74,77,77,77,77,79,79,78,78,77,76,75,74][i]
 pts=G(l)
 lead=group([z+phase[(i*8+j)%20] for j in range(l)],1,'bite') if i<8 else seq(fig(z,22),fig(z+3,5),group([z+1,z-1,z+4,z+3,z][:l-4],1,'bite'))
 if i in (3,7):lead=line((z,0),(z+3,3),(z+6,12),'r:2')
 if i==15:lead='D5:2^ r:2 r'
 def gear(m,phase,keys):
  barsum=t0[121+i]-t0[121]
  t=[j for j in range(l) if (barsum+j)%m in phase]
  return hits(l,t,keys,'.',t[:1])
 v2=gear(5,[0,2],[69,75,74])
 va=gear(7,[0,3,4],[55,56,62])
 vc=gear(3,[0],[38,45,39])
 rh=gear(5,[1,3,4],[U(z,6),z+1,z+3])
 lh=gear(7,[0,2,5],[26,38,33])
 if i==15:v2=va=vc='R';rh='A4,D5^ r r:2 r';lh='D2^ r r:2 r'
 wood(l,lead,v2,va,vc,rh,lh)
# 137–152. The ash waltz ambushed in triple time
ww=one('D5:2( Eb5 A5 F5:2)|E5:2( D5 C5 D5:2)|G5:3( F5 Eb5 D5)|C#5:2( B4 A4) A5-. r|D6:2( Eb6 A5 F5:2)|E5:2( F5 G5 Bb5:2)|A5:2( Ab5 G5 F#5 F5)|E5> r Eb5> r D5> r')
for i,b in enumerate([38,46,43,45,38,39,40,45,38,39,40,41,42,43,44,45]):
 z=74+i%8
 if i<8:
  lead=ww[i]
  v2=seq('r:2',nt(b+24,1,'.'),'r',nt(b+25,1,'.'),'r')
  va=seq('r:2',nt(b+19,1,'.'),'r',nt(b+18,1,'.'),'r')
  vc=hits(6,[0,5],[b,b+7],'.',[0])
  rh=hits(6,[2,4],[U(b+25,6),U(b+24,7)],'.')
  lh=hits(6,[0],[octv(b-12)],'-')
 else:
  lead=line((z,0),(z+3,3),(z+6,14))
  v2=group([z-12,z-11,z-5,z-9,z-10,z-12],1,'push')
  va=hits(6,[(i+1)%2,3,5],[b+19,b+20,b+14],'.')
  vc=hits(6,[0,3],[b,b+7],'-',[0])
  rh=hits(6,[1,4],[U(z-5,6),tr(z-4)],'.',[4])
  lh=hits(6,[0,3],[octv(b-12),b+6],'.',[0])
 w(lead,v2,va,vc,rh,lh)
# 153–168. The wood splits
for i,l in enumerate([7,7,8,8,9,7,8,8,9,7,9,7,8,8,7,4]):
 b=[38,38,39,40,41,43,44,45,46,45,44,43,42,41,40,38][i]
 z=b+36
 if i<8:
  lead=seq(fig(z,0,'push'),fig(z+3,4),fig(z+11,14),group([z+7,z+3,z+1][:l-6],1,'bite'))
  v2=seq('r:2',fig(z-12,0),fig(z-9,4),gap(l-6))
  va=spoke(l,i,[b+19,b+20,b+14])
  vc=hits(l,[0,l-3],[b,b+7],'.',[0])
  rh=spoke(l,1-i,[U(z-4,6),U(z-2,7)])
  lh=spoke(l,2-i,[octv(b-12),b+1])
 elif i<15:
  lead=seq(half(z+7,'t'),fig(z+7,31),group([z+3,z+1,z][:l-6],1,'bite'))
  v2=seq(fig(z-7,0),fig(z-4,6),gap(l-4))
  va=hits(l,G(l),[b+19,b+13,b+12],'.',G(l))
  vc=hits(l,[0,l-3],[b,b+1],'b')
  rh=hits(l,G(l),[tr(z-9),tr(z-8)],'.',G(l)[::2])
  lh=seq(half(octv(b-12),'>'),gap(l-4))
 else:
  lead='D6^ r r:2';v2='Eb5^ r r:2';va='A4^ r r:2';vc='D2:1b r r:2'
  rh='D4,Eb4,A4,D5^ r r:2';lh='D1,D2^ r r:2'
 wood(l,lead,v2,va,vc,rh,lh)
# 169–184. Frost: exposed harmonics, silent gaps, glassy oscillations.
H=one('A5:8o|E6:6o r:2|A6:4o E6:4o|A5:2o r:2 A6:4o|E6:3o A5o E6:2o A6:2o|B6:4o A6:2o E6:2o|D6:4o A5:4o|G5:4o r:4|A4:2g A5:2og E6:4og|A6:4og E6:4og|A5:4og A4:4|r:4 E6:4o|E6:4t F6:4t|F#6:4t G6:4t|Ab6:2t G6:2t F#6:2t F6:2t|E6:4g A5:2> r:2')
for i,lead in enumerate(H):
 v2='R' if i<2 else ['A5:8o','D6:8o','E6:8o','G5:8o'][i%4] if i<8 else seq(half(69+(i-8),'t'),half(70+(i-8),'t'))
 va='R' if i<4 else pad(62+(i-4)//2,8,'t') if i<12 else seq(half(66+i-12,'t'),half(67+i-12,'t'))
 vc='R' if i<6 else pad(50-(i-6)//2,8) if i<12 else seq(half(48+i-12),half(49+i-12))
 rh=['R','r:4 D6,Eb6:4','R','r:6 A5:2','r:2 E6,F6:4 r:2','R','A5,Bb5:6 r:2','R','D6:8','R','Eb6:8','r:6 E6:2','F5,B5:4 r:4','r:2 F#5,C6:4 r:2','G5,C#6:2 Ab5,D6:2 A5,Eb6:2 Bb5,E6:2','B5,C6,F6:4> r:4'][i]
 lh=['R','D1:8','R','R','Eb1:8','R','A1:8','R','D2,A2:8','R','Eb2,Bb2:8','R','E2,B2:8','F2,C3:8','F#2,C#3:4 G2,D3:4','Ab2,Eb3:4 r:4'][i]
 h(lead,v2,va,vc,rh,lh)
# 185–200. Expanding chromatic canon in unequal durations
def chrom(z,i):
 shape=[0,1,3,2,4,5,6,4,5,7,8,9,7,6,4,3,1,2,0,-1]
 return z+shape[i%len(shape)]
for i in range(16):
 b=[72,73,74,75,74,73,72,71,70,71,72,73,74,75,76,77][i]
 def weave(k,lens,phase):
  notes=[chrom(k,phase+f) for f in range(len(lens))]
  return tune(notes,lens,['(']+['']*(len(lens)-2)+[')'])
 lead=seq(*(weave(b,[.5]*4,i*16+4*j) for j in range(4))) if i%4!=3 else seq(weave(b,[.5]*4,i*16),weave(b,[.5]*4,i*16+4),half(b+8,'t'))
 v2=weave(b-3,[1]*8,i*8-3) if i%3!=2 else weave(b-3,[1,2,2,1,2],i*8-3)
 va=weave(b-13,[2,1,1,2,1,1],i*6-5)
 vc=weave(b-26,[3,1,2,2],i*4-6)
 rh=hits(8,[i%4,4+i%4],[U(b+1,6),U(b+2,6)],'-') if i in [1,4,6,8,10,11] else 'R'
 lh=pad(octv(b-48),8) if i in [0,4,8,10] else 'R'
 if i>=12:
  rh=hits(8,[0,3,6],[tr(b-6),tr(b-5),tr(b-4)],'.',[0,6])
  lh=hits(8,[0,3,6],[octv(b-48),octv(b-47),octv(b-46)],'.',[0,6])
 if i==15:
  lead='A6:2^ Ab6:2g D5^ r r:2';v2='E5:4 Eb5^ r r:2';va='Bb4:4 A4^ r r:2';vc='Eb3:4 D3^ r r:2'
  rh='Eb4,A4:4 D4,Eb4,A4^ r r:2';lh='Eb1,Eb2:4 D1,D2^ r r:2'
 h(lead,v2,va,vc,rh,lh)
# 201–216. Solo cadenza at speed
C=[
line((62,0),(65,3),(68,3),(71,3)),
line((74,0),(77,6),(72,3),(74,4)),
line((82,8),(82,14),(78,14),(74,14)),
line((70,12),(71,12),(72,12),(73,12)),
'D5:3( Eb5 A5:2 F5:2)',
line((76,6),(71,8),(70,6),(65,9)),
line((62,23),(74,23),(86,17),(74,17)),
'D4> r r:2 A5:4o',
line((69,18),(70,19),(69,18),(68,19)),
line((67,21),(76,21),(85,10),(79,10)),
line((73,30),(77,30),(81,30),(85,30)),
'A6:2g Eb6:2g A5:2> r:2',
line((74,0),(77,0),(80,0),(83,0)),
line((89,8),(89,31),(85,31),(81,31)),
line((77,3),(80,3),(83,3),(86,3)),
'A6:4t Ab6:2g D6:2>']
for i,lead in enumerate(C):
 v2=va=vc=rh=lh='R'
 if i in [3,7,11]:
  q=[38,39,45][i//4]
  vc=hits(8,[0],[q],'b')
  lh=nt(octv(q-12),1,'>')+' r r:2 r:4'
 if i in [4,5]:
  v2=['A4:8','Bb4:8'][i-4];va=['F4:8','G4:8'][i-4]
  rh=['r:2 A4,E5:2 F4,D5:4','r:2 G4,D5:2 Eb4,Bb4:4'][i-4]
 if i>=12:
  z=[62,65,68,71][i-12]
  v2=pad(z+7,8,'t');va=pad(z,8,'t');vc=pad(z-24,8,'t')
  rh=hits(8,[0,4] if i<14 else [0,2,4,6],[U(z+1,6),U(z+2,6)],'.',[0])
  lh=half(octv(z-36),'>')+' r:4'
 h(lead,v2,va,vc,rh,lh)
# 217–232. Glissandi cut across the pulse
for i,b in enumerate([38,41,44,47,46,43,40,37,38,39,40,41,43,44,45,46]):
 z=b+36
 if i<8:
  lead=seq(A(z,'g'),A(z+7,'>'),fig(z+7,14),fig(z+3,6)) if i%2==0 else line((z-7,4),(z+1,4),A(z+9,'g'),A(z+1,'^'))
  v2=seq(half(z-6,'g'),half(z-9,'t'))
  va=tune([b+19,b+20,b+13,b+14],[2]*4,['>','.','>','.'])
  vc=pad(b,8,'t')
  rh=group([z-7,z-6,z-1,z-3,z-6,z-5,z,z-2],1,'push')
  lh=hits(8,[0,3,6],[octv(b-12),b+7,octv(b-11)],'.',[0])
 else:
  lead=line((z,1),(z+7,9),(z,8),(z,1)) if i%2==0 else line((z+7,8),(z+7,14),half(z+3,'t'))
  v2=group([z-5,z-4,z,z-4,z-6,z-5,z+1,z-3],1,'slur')
  va=seq(half(b+18,'t'),half(b+19,'t'))
  vc=seq(half(b,'g'),half(b+4,'-'))
  rh=hits(8,[i%3,3+i%3,6],[tr(z-8),U(z-6,6)],'.',[6])
  lh=hits(8,[0,4],[octv(b-12),octv(b-11)],'.',[0])
 if i==15:
  lead='A6^ r r:2 r:4';v2='Bb5^ r r:2 r:4';va='E4^ r r:2 r:4';vc='Bb2^ r r:2 r:4'
  rh='E5,F5,B5^ r r:2 r:4';lh='Bb1,Bb2^ r r:2 r:4'
 h(lead,v2,va,vc,rh,lh)
# 233–248. A compressed threefold return
for i,b in enumerate([38,45,46,43,38,45,46,43,38,39,40,41,42,43,44,45]):
 z=b+24 if b>40 else b+36
 if i<8:
  lead=line((z,0),(z+3,8),(z,0),(z+3,14)) if i<4 else line((z,0),(z+3,4),(z+11,14),(z+7,6))
  v2=spoke(8,i,[62,63,69,65])
  va=spoke(8,i+1,[55,56,62])
  vc=hits(8,[0,4],[b,b+7],'b')
  rh=hits(8,[2,5],[U(z,6),U(z+1,6)],'.',[2]);lh=hits(8,[0,3,6],[octv(b-12),b+7,b+1],'.',[0])
  if i==7:v2=va=vc='R'
 else:
  z=b+36
  lead=line((z,0),(z+3,3),(z+6,8),A(z+6,'>'))
  v2=seq('r:2',fig(z-12,0),fig(z-9,3),A(z-6,'>'))
  va=seq('r:4',group([z-19,z-18,z-12,z-16],1,'push'))
  vc=tune([b,b+1,b+7,b+3],[2]*4,['>','.','>','.'])
  rh=hits(8,[0,3,6],[tr(z-11),U(z-10,6),tr(z-9)],'.',[6])
  lh=hits(8,[0,3,6],[octv(b-12),b+7,b+1],'.',[0])
 h(lead,v2,va,vc,rh,lh)
# 249–256. All four strings close ranks
for i,z in enumerate([74,75,77,78,80,81,83,86]):
 b=z-36
 lead=line((z,0),(z+3,14),(z-1,30),(z+3,14)) if i<7 else 'D6:2^ Eb6:2^ A6:2^ F6:2^'
 v2=group([z-12,z-11,z-5,z-9,z-12,z-11,z-5,z-9],1,'push')
 va=group([z-19,z-18,z-12,z-16],2,'push')
 vc=group([b,b+1,b+7,b+3],2,'push')
 rh=seq(*(A(y,'>') for y in [U(z-12,7),U(z-11,7),U(z-5,7),U(z-9,7)]))
 lh=seq(A(octv(b-12),'>'),'r:2',A(octv(b-11),'>'),'r:2')
 if i==7:
  v2='D5:2^ Eb5:2^ A5:2^ F5:2^';va='D4:2^ Eb4:2^ A4:2^ F4:2^'
  lh=group([octv(38),octv(39),octv(45),octv(41)],2,'^')
 h(lead,v2,va,vc,rh,lh)
# 257–264. The sound bleaches out
h('D6:8t','Eb5:8t','A4:8t','D2:8t','D4,Eb4,A4,D5:8>','D1,D2:8>')
h('Eb6:8t','D5:8t','Ab4:8t','Eb2:8t','D5,Eb5,A5:8','Eb1,Eb2:8')
h('E6:4t F6:4t','C#5:8t','G4:8t','E2:8t','E5,F5,B5:8','E1,E2:8')
h('F#6:2t G6:2t Ab6:2t A6:2t','C5:8t','F#4:8t','F2:8t','F5,F#5,C6:8','F1,F2:8')
h('A6^ r r:2 r:4','Eb5^ r r:2 r:4','A4^ r r:2 r:4','D2^ r r:2 r:4','D4,Eb4,A4,D5^ r r:2 r:4','D1,D2^ r r:2 r:4')
h('r:4 A6:4o','R','R','R','r:2 D6,Eb6:6','R')
h('E6:4o A5:4o','R','R','R','R','R')
h('D6:8o*','R','R','R','D6:8*','D2,A2:8*')
from expression import expressive
expressive(bars)
N=len(bars)
flat=[list(chain(*(bars[n][j] for n in bars))) for j in range(6)]
def check():
 for j,voice in enumerate(flat):
  slur=tie=hair=None
  notes=[]
  for x in voice:
   n=x.n; f=x.flags
   if x.dyn or x.hair:hair=None
   if x.hair in ['<','>']:hair=(n,x.hair)
   if '(' in f:
    if slur: print('nested',j,slur,n)
    slur=n
   if ')' in f:
    if not slur: print('no slur',j,n)
    slur=None
   if tie:assert x.pitches==tie,(j,n)
   tie=x.pitches if '~' in f else None
   if x.pitches:
    k=x.notes
    assert k==sorted(set(k))
    assert max(k)-min(k)<=12,(j,n,k)
    assert min(k)>=[55,55,48,36,21,21][j],(j,n,k)
    if j<4:assert len(k)==1
    notes+=k
   else:
    if slur:print('slur over rest',j,n)
  if slur or tie or hair:print('open',j,slur,tie,hair)
  print(names[j],len(notes),name(min(notes)),name(max(notes)))
 d=0
 for n in bars:
  if n in marks:print(n,marks[n],round(d,2))
  d+=(t0[n+1]-t0[n])*30/clock(n)
 print(N, d)
if __name__=='__main__':check()
