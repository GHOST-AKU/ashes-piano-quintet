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
  mat=re.fullmatch(r'([A-Ga-grR0-9#,b]+)(?::(\d+|s|d))?([-.*~>()^=]*)',item)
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
# 1–8
w('R','R','@dolce,_espressivo p D4:2( Eb4 A4 F4:2)','R',
  '@con_pedale pp r:2 A4,E5:2- F4,D5:2','D2,A2:6')
w('R','r:4 pp D4:2(','< E4:2( D4 C4 D4:2)','pp Bb2:4( A2:2)',
  'r:2 A4,D5:3 F5','Bb1,F2:4 D3:2')
w('r:4 pp A4:2(','Eb4:2 D4:2 C4:2)','mp G4:3( F4 Eb4 D4)','G2:4( B2:2)',
  'r:2 G4,Bb4:2 E4,Bb4:2','G2,D3:4 r:2')
w('Bb4:2 E5:2 C#5:2)','E4:4( C#4:2)','> C#4:2( B3 p A3:3)','A2:6',
  'r:2 G4,Bb4:2 G4,A4:2','A1,E2:4 E3:2')
w('p D5:3( A4 D5 E5)','r:2 F4:3( E4','r:2 < D4( Eb4 A4:2)','F2:2( A2:2 D3:2)',
  'r F4( A4 E5 F5:2)','F2,C3:6')
w('< F5:2( Eb5 D5 C5 Bb4)','G4:2 F4:2 G4:2)','mp G4:2( F4:2 Eb4:2)','< Eb3:4( D3:2)',
  'p r:2 G4,D5:2 A4,Eb5:2','Eb2,Bb2:4 Bb2:2')
w('mp A4( Bb4 G5:2 F5:2)','< D4:2( G4:3 E4)','> D4:3( E4 Bb3:2)','mp G2:2( Bb2:2 E3:2)',
  'r D4( Bb4 D5 G5:2)','G2,D3:2 Bb2:2 E2:2')
w('> E5:3( D5 p C#5:2)','mp Bb4:2( A4:2 G4:2)','p A3:4 r:2','> A2:4 p r:2',
  'r:2 G4,Bb4,D5:2 E4,A4,C#5:2','A1,E2:4 A2:2')
# 9–16
w('@cantabile mp D5:2( Eb5 A5 F5:2)','p A4:3( G4 F4 E4)','p r A3-. r D4-. r A3-.','@pizz. mp D3:2 r:2 A2:2',
  'mp r:2 F4,A4,E5:2- F4,A4,D5:2','D2,A2:4 r:2')
w('E5:2( D5 C5 D5 F5)','D4:2( F4:2 A4:2)','r Bb3-. r F4-. r D4-.','Bb2:2 F3:2 r:2',
  'r:2 D4,F4,A4:2 C4,F4,Bb4:2','Bb1,F2:2 F3:2 D3:2')
w('< Bb5:3( A5 G5 F5)','< G4:3( A4 Bb4 D5)','r G3-. r D4-. r Bb3-.','G2:2 r:2 D3:2',
  'r D4 G4,Bb4:2 Bb4,F5:2','G2,D3:4 Bb2:2')
w('mf E5:2( G5 F5 E5 C#5)','mf C#5:2( Bb4:2 G4:2)','mp C#4:2( D4 E4 C#4:2)','A2:2 E3:2 A2:2',
  'r:2 G4,Bb4,E5:2 A4,C#5,E5:2','A1,E2:2 A2:2 G3:2')
w('D5:2( F5 A5 D6:2)','< F4:2( A4:2 C5:2)','< D4:3( C4 Bb3 A3)','@arco < F3:4( E3:2)',
  'mf r A4( D5 F5 A5 D6)','F2,C3:4 A2:2')
w('< C6:2( Bb5 A5 G5 F5)','Eb5:3( D5 C5 Bb4)','G3:2( Bb3:2 D4:2)','Eb3:3( F3 G3:2)',
  'r G4( Bb4 D5 F5 A5)','Eb2,Bb2:4 G2:2')
w('f E5( F5 Bb5:2 A5:2)','f G4:2( D5:2 C5:2)','f E4:3( D4 C#4:2)','f Bb2:2( D3:2 A2:2)',
  'f G4,Bb4,E5:2> r E5,G5 Bb4,E5,A5:2>','Bb1,Bb2:2 E2,E3:2 A1,A2:2')
w('> G5:2( F5 E5 D5 C#5)','> Bb4:3( A4 G4:2)','> D4:2( Bb3:2 A3:2)','> D3:2( E3:2 C#3:2)',
  '> D5,F5:2 C#5,E5:2 G4,Bb4:2','D2,A2:2 E2:2 A1:2')
# 17–20
w('p D5:4 r:2','p F4:4( E4:2)','p A3:6','@espressivo mp D3:2( Eb3 A3 F3:2)',
  'p r:2 A4,D5:2 r E5','D2,A2:4 r:2')
w('r:2 pp A5:2( Bb5:2)','> D4:2( F4:2 pp G4:2)','Bb3:3( A3 G3:2)','> E3:2( D3 C3 D3:2)',
  'r:2 F4,A4:2 Eb4,G4:2','Bb1,F2:4 G2:2')
w('E5:4( Eb5:2)','A4:3( Bb4 A4:2)','> G3:2( C#4:2 pp D4:2)','p A2:4 r:2',
  'pp r:2 C#4,G4:2 D4,F4:2','A1,E2:4 r:2')
w('D5:2 r:4','F4:2 r:4','A3:2 r:4','r:4 @pizz. mp D3-. Eb3-.',
  'r:2 p A4,Eb5-. r A4,D5-. r','D2,A2:2 r:4')
def x(*v):M('78',*v)
def y(*v):M('58',*v)
# 21–24
x('r:4 @secco mf A5>. F5. r','r:2 @pizz. mf A4. r r Eb5. r',
  '@pizz. mf r D4. r Eb4. A3>. r F4.','f D3> r A2. r Eb3> D3. r',
  '@senza_ped. f D5> Eb5. A5> F5. r C#5. D5.','D2,A2>. r D3. r Eb2,Bb2>. r A2.')
x('D5> Eb5. A5> F5. r C#5( D5)','r D4. r A4. F4> r D4.',
  'D4> r A3. r Eb4. r r','D2> r A2. r F2. E2. Eb2.',
  'r:2 A4,Eb5>. r D4,A4,D5> r F4,A4.','D2>. r r A2. r C3. C#3.')
y('Bb4>. r r G5. E5.','G4. r Bb4> r r','r G3. E4. r Bb3.',
  'E2> r Bb2. r E3.','Bb4,E5>. r G4,D5> C#5. Bb4.','E2,B2> r Bb2. r G2.')
y('C#5. D5. A4:2> r','r E4. r A4. r','A3. r G3. r r',
  'A2. r E3. r C#3.','C#5,A5> r E5,G5. r C#5,E5.','A1,A2>. r r E2. r')
# 25–28
x('p r G5. r F#5. D5( Eb5) Bb4.','mp r Bb4. r G4. r:3',
  'G3> r D4. r Bb3. C4. C#4.','mp G2> r D3. r Eb3. r Bb2.',
  'mf r:2 G4,Bb4> A4. D5> Eb5. A5.','G1,G2> r D3. r r Bb2. r')
y('A4> Bb4. E5. r r','E4. r G4. r C#5.',
  'r E4. Bb3. r G3.','E2> r r Bb2. r',
  'G4,Bb4. r C#5,G5> E5. C#5.','E2> r Bb2. r E3.')
x('< F5( E5) D5. r A5:2> G5.','r F4. r E4. D4. r A4.',
  'mp D4. r A3. r F4> E4. D4.','D3> r C#3. r C3. r A2.',
  'D5,F5> r r A4,C#5. r D5,E5. r','D2,A2>. r E3. r F3. E3. D3.')
y('mf F5. E5. C#5:2> r','r D4. Eb4. r r','A3. r C#4. D4. r',
  'A2> r r:3','A4,Eb5>. r A4,D5>. r A4,C#5>.','A1,A2>. r r E2. r')
# 29–32
x('r:2 mp Eb5( D5) A4( Bb4 F5)','@arco mf D4> Eb4. A4> F4. r C#4( D4)',
  'D4> r A3. r r F4. r','@arco mf D2:2> A2. A2. Eb3( D3) A2.',
  'mp r A4. r G4. F4,D5> r A4.','D2> r r A2. D3. r r')
x('G5( F5) D5. r Bb4( A4) F4.','G4. Ab4. D5> Bb4. r F#4. G4.',
  'G3. r D4. r Bb3. r:2','G2:2> D3. D3. Ab3( G3) D3.',
  'r Bb4. r D5. G4,Bb4> r F4.','G2> r r D3. G3. r r')
y('E4. F4. C5:2> Bb4.','C#4. D4. G4:2> F4.',
  'r C4. r G3. r','C3> r G2. A2. Bb2.',
  'mf r:2 E4,Bb4,E5> r C5.','C2,G2> r r G2. r')
w('A4:2( < G4 Bb4 C#5 E5)','r:2 A4. r G4. r',
  'A3> r r:4','A2> r E3. r C#3. r',
  'A4,C#5. r r Bb4,D5> r C#5,E5.','A1,A2> r r E2. r A2.')
# 33–36
x('f F5:3( E5 D5:2 A5)','mf r A4. D5. r C#5( D5) A4.',
  '@arco f D4> Eb4. A4> F4. r C#4( D4)','f D3> r A2. r Eb3> D3. r',
  'f F4,A4,F5> r r E4,Bb4,E5. r D4,A4,D5> r','D2,A2> r A2. r Eb2,Bb2> r D2,A2.')
y('Bb5:2( G5 F5 E5)','Bb4. A4. G4> r C#5.',
  'G4. F4. E4:2> r','G2. r Bb2> r A2.',
  'G4,D5>. r E4,Bb4> r G4,A4.','G1,G2> r E2. r A2.')
x('Eb5:2( D5 C5) G5:2> F5.','r Bb4. Eb5. r D5( Eb5) Bb4.',
  'Eb4> E4. Bb4> Gb4. r D4( Eb4)','Eb3> r Bb2. r E3> Eb3. r',
  'G4,Bb4,G5> r r Gb4,C5,F5. r Eb4,Bb4,Eb5> r','Eb2,Bb2> r Bb2. r E2,B2> r Eb2,Bb2.')
y('E5( Eb5) C#5:2> r','A4( G4) E4:2> r',
  'Bb3( A3) G3:2> r','A2> r E3. r C#3.',
  'A4,C#5,E5>. r r:2 G4,Bb4.','A1,A2> r r:2 E2.')
# 37–40
w('@ironico p r:2 F#5-. r F#5-. r','p r:2 D5-. r D5-. r',
  'p r:2 A3-. r A3-. r','mp D2:2- r:2 A2:2-',
  '@leggiero mp D5( Eb5 A5:2) F#5:2-.','D2,A2:2 r:2 A2:2')
w('r:2 G5-. r G5-. r','r:2 Eb5-. r Eb5-. r',
  'r:2 Bb3-. r Bb3-. r','Eb2:2- r:2 Bb2:2-',
  'Eb5( E5 Bb5:2) G5:2-.','Eb2,Bb2:2 r:2 Bb2:2')
w('r:2 < Ab5-. r G5-. r','r:2 < E5-. r D5-. r',
  'r:2 < B3-. r Bb3-. r','< E2:2- r:2 B2:2-',
  '< E5( F5 B5:2) Ab5( G5)','E2,B2:2 r:2 B2:2')
w('F#5. G5. Eb5. F#5. D5. Eb5.','D5. Eb5. Bb4. D5. A4. Bb4.',
  'A3. Bb3. G3. A3. F#3. G3.','Bb2> r G2> r A2> r',
  'F#5,A5> r Eb5,G5> r C#5,E5> r','Bb1,Bb2> r G1,G2> r A1,A2> r')
# 41–48
x('mf D5> Eb5. A5> F5. D6:2> C6.','mf r D4> Eb4. A4> F4. D5:2',
  'mf r:2 D4> Eb4. A4> F4. r','mf D2:2> r D3> Eb3. A3> F3.',
  'mf r:2 A4,D5> r A4,Eb5> r A4,D5.','D2,A2>. r r D3. r Eb3. r')
x('B5:2( A5 G5) F5( Eb5 D5)','r B4> C5. F#5> D5. B4:2',
  'r:2 B3> C4. F#4> D4. r','B2:2> r B2> C3. F#3> D3.',
  'r:2 F#4,B4> r F#4,C5> r F#4,B4.','B1,F#2>. r r B2. r C3. r')
y('< C#5( D5) A5:2> F5.','< Bb4:2> A4( G4 E4)',
  '< G3. A3. E4:2> D4.','< G2> r Bb2> r E3.',
  '< G4,Bb4,D5> r E4,Bb4,C#5> r A4.','G1,G2> r E2. r E3.')
y('E5( F5) Bb5:2> G5.','C#5:2> D5( E5 C#5)',
  'C#4. D4. G4:2> E4.','A2> r C#3> r G3.',
  'A4,C#5,E5> r Bb4,D5,G5> r E5.','A1,A2> r E2. r C#3.')
x('f F5:s( G5:s A5) D6> C#6. Bb5( A5) G5.','f A4. Bb4. F5> E5. D5:2> A4.',
  'f D4:2> A3. C#4. D4( Eb4) F4.','f D2. A2. D3> C#3. D3( Eb3) F3.',
  'f D4,A4,D5> r r E4,A4,E5> F4,A4,F5> r A4.','D2,D3> r r A1,A2> D2,D3> r C2,C3.')
y('F5:s( G5:s Ab5) Eb6> D6. C6.','Bb4. C5. G5> F5. Eb5.',
  'Eb4:2> G4( F4 Eb4)','Eb2. Bb2. Eb3> D3. C3.',
  'Eb4,Bb4,Eb5> r G4,C5,G5> r F4,Bb4,F5.','Eb2,Eb3> r C2,C3> r Bb1,Bb2.')
x('ff Bb5( A5) E6:2> Eb6( D6) C#6.','ff G5( F5) Bb5:2> A5( G5) E5.',
  'ff E4( F4) Bb4:2> A4( G4) E4.','ff E2> r Bb2> E3. A2> E3. C#3.',
  'ff E4,Bb4,E5> r G4,C#5,G5> r A4,E5,A5> r G4,C#5,G5.','E2,E3> r Bb1,Bb2> r A1,A2> r E2,E3.')
y('D6^ r Eb6^ r:2','A5^ r Bb5^ r:2','F4^ r E4^ r:2','D2^ r Eb2^ r:2',
  'D5,F5,A5,D6^ r Eb5,G5,Bb5,Eb6^ r:2','D2,D3^ r Eb2,Eb3^ r:2')
# 49–58
h('R','R','R','R','@una_corda,_con_pedale ppp r:2 D6,Eb6:4 r:2','r:2 D2,A2:6')
h('@sul_tasto,_senza_vibr. ppp A4:4( Bb4:2 Ab4:2)',
  'r:4 @sul_tasto ppp A4:3( Bb4)','R','R','r:4 A5:4','R')
h('A4:3( G4 Ab4:2 Gb4:2)','Ab4:2( A4:2 G4:3 Ab4)',
  '@sul_tasto ppp A4:2( Bb4:3 Ab4 A4:2)','r:4 @sul_tasto ppp A3:2( Bb3:2)',
  'R','R')
h('< G4:2( F#4 F4 E4:3 F4)','< Gb4:3( G4 F4:2 E4:2)',
  '< G4:2( Ab4 Gb4 G4:3 F4)','< Ab3:3( A3 G3:2 Ab3:2)',
  'pp r:2 F5,Gb5:4 E5:2','C#3,G3:6 r:2')
h('p E4( F4 Gb4 G4) Ab4:2( A4 Bb4)','p Eb4:2( E4 F4 Gb4 G4 Ab4:2)',
  'p E4:3( F4 Gb4:2 G4 Ab4)','p Gb3:2( G3 F3) E3:2( F3 Gb3)',
  'r:4 C#6,D6:4','R')
h('< B4( C5 Db5 D5) Eb5:3( D5)','< A4( Bb4 B4 C5) Db5:2( D5 Eb5)',
  '< A4:2( Bb4 B4 C5:2 Db5 C5)','< G3:3( Ab3 A3 Bb3 B3:2)',
  'r:2 < A4,Bb4:2 C5,Db5:2 D5,Eb5:2','A2,E3:4 Bb2,F3:4')
h('mf E5:4( > Eb5 D5 Db5 C5)','mf D5:2( Eb5 D5 > C5:3 B4)',
  'mf B4:3( Bb4 > A4:2 Ab4 G4)','mf C4:4( > B3:2 Bb3:2)',
  'mp C5,D5,Eb5,E5:4 r:4','C3,G3:4 r:4')
h('p B4:2( A4:2 Ab4:2 G4:2)','p Bb4:3( A4 G4:3 F#4)',
  'p F#4:2( F4 E4 Eb4:4)','p A3:3( Ab3 G3:2 F#3:2)',
  'r:4 pp D6:2 Eb6:2','R')
h('> F#4:3( F4 E4:4)','> F4:2( E4 Eb4 D4:4)','> D4:4( C#4:2 D4:2)',
  '> F3:2( E3:2 Eb3:2 D3:2)','A5:4 F5:4','pp A2,E3:4 r:4')
h('pp Eb4:4( D4:2) r:2','pp C#4:2( D4:2) r:4','pp A3:4 r:4',
  'pp A2:4 r:2 @ord. mp A2( C#3)','r:4 pp E5,A5:2 C#5,G5:2','A1,E2:4 r:4')
# 59–62
w('@ordinario p r:2 F5:3( E5','r:4 @ord. p A4:2(','@ord. p F4:4( E4:2)',
  '@molto_cantabile mf D3:2( Eb3 A3 F3:2)','@tre_corde,_legato mp r F4( A4 D5 F5 A5)','Bb1 F2 D3:4')
w('D5:2 C5:2 Bb4:2)','Bb4:2 A4:2 G4:2)','D4:3( Eb4 D4:2)',
  'E3:2( D3 C3 D3:2)','r G4( Bb4 D5 E5 G5)','G1 D2 Bb2:4')
w('< A4:2( D5 G5 F5 E5)','< A4:4( G4:2)','< C4:2( E4:2 G4:2)',
  '< G3:3( F3 Eb3 D3)','r E4( G4 C5 E5 G5)','C2 G2 C3:4')
w('mf F5:3( E5 D5 C#5)','mf C5:2( Bb4:2 A4:2)','mf A4:2( G4:2 E4:2)',
  'f C#3( D3 E3:2 A2:2)','< r F4( A4 C5 E5 G5)','F2 C3 A2:2 E3:2')
# 63–70
w('D5:2( Eb5 A5 F5:2)','mp r:2 D5:2( Eb5 A5)','mp D4:2( F4:3 E4)',
  'mf F3:4( E3:2)','mf r A4( D5 F5 A5 D6)','D2 A2 F3:2 A2:2')
w('E5:2( D5 C5 D5 F5)','F5:2( E5:2 D5:2)','D4:2( C4:2 Bb3:2)',
  'D3:2( F3:2 Bb3:2)','r F4( Bb4 D5 F5 A5)','Bb1 F2 D3:2 F2:2')
w('< Bb5:3( A5 G5 F5)','< D5:3( C5 Bb4 A4)','< G3:2( Bb3 D4 G4:2)',
  '< G3:2( F3:2 Eb3:2)','< r G4( Bb4 D5 G5 Bb5)','G1 D2 Bb2:2 D3:2')
w('E5( F5 G5 Bb5 A5 G5)','C#5:2( E5 G5 F5 E5)','E4:2( G4:2 C#4:2)',
  'E3:2( G3 F3 E3 C#3)','r G4( Bb4 C#5 E5 G5)','A1 E2 A2:2 C#3:2')
w('f F5:2( A5 D6 F6:2)','f D5:2( F5 A5 D6:2)','f D4:2( F4 A4 C5:2)',
  'f D3:2( F3 A3 D4:2)','f D5,F5,A5:2> r A5 D6,F6:2','D2,D3:2 A2:2 F3:2')
w('ff E6:2( D6 C6 D6:2)','ff C6:2( Bb5 A5 Bb5:2)','ff G4:2( A4 Bb4 A4 F4)',
  'ff G3:2( A3 Bb3 A3 G3)','ff G4,C5,E5:2> Bb4,D5,F5:2 D5,F5,Bb5:2','C2,C3:2 Bb1,Bb2:2 A1,A2:2')
w('> C6( Bb5 A5 G5 F5 Eb5)','> A5:3( G5 F5:2)','> Eb4:2( F4:2 G4:2)',
  '> Eb3:3( F3 G3:2)','> G4,Bb4,Eb5:2 F4,A4,D5:2 Eb4,G4,C5:2','Eb2,Eb3:2 Bb2:2 C3:2')
w('mf E5:3( D5 C#5:2)','mf G5:2( F5:2 E5:2)','mf Bb4:2( G4:2 E4:2)',
  'mf A3:2( G3 E3 C#3:2)','mf C#4,G4,Bb4:2 E4,A4,D5:2 E4,G4,C#5:2','A1,A2:4 E3:2')
# 71–78
w('mp D5:4( A4:2)','mp F5:3( E5 D5:2)','@come_all’inizio mp D4:2( Eb4 A4 F4:2)',
  'mp D3:4( C3:2)','mp r:2 A4,E5:2- F4,D5:2','D2,A2:6')
w('> Bb4:3( A4 G4:2)','> C5:2( Bb4:2 F4:2)','> E4:2( D4 C4 D4:2)',
  '> Bb2:4( A2:2)','r:2 F4,A4:2 D4,Bb4:2','Bb1,F2:4 D3:2')
w('p A4:4( F4:2)','p G4:2( E4:2 D4:2)','p Bb3:3( A3 G3:2)',
  'p G2:4( E2:2)','p r:2 D5( Eb5 A5 F5)','G2,D3:4 E2:2')
w('E4:2 r:4','C#4:2 r:4','A3:4 r:2','A2:4 r:2',
  '> E5:2( D5 C5 C#5:2)','A1,E2:4 r:2')
w('pp r:2 D5:2( Eb5 A5)','pp A4:6','pp F4:4( E4:2)',
  'pp D3:6','pp r:2 F4,A4:2 D4,A4:2','D2,A2:6')
w('F5:2( E5:2 D5:2)','> Bb4:2( A4:4)','Eb4:4( D4:2)',
  '> Bb2:4( A2:2)','r:4 A5:2','Bb1,F2:4 A1,E2:2')
w('> Eb5:4( D5:2)','ppp A4:4 r:2','> A3:4 r:2',
  'ppp D3:4 r:2','ppp D6:2 Eb6:2 A5:2','D2,A2:6')
w('ppp D5:6*','R','ppp D4:6*','ppp D2:6*',
  '@lasciar_vibrare F5:2( E5:2 D5:2*)','D2,A2:6*')
N=len(bars)
flat=[list(chain(*(bars[n][j] for n in bars))) for j in range(6)]
marks={1:('A','Andante, quasi un valzer',72),9:('B','Poco più mosso',80),17:('','Meno mosso',72),
 21:('C','Allegro secco',124),33:('D','Più mosso',132),37:('','Sempre in tempo',None),
 49:('E','Sospeso',68),59:('F','Tempo di valzer',74),67:('','Con fuoco',78),
 71:('G','Ritenuto',68),75:('','Lento',56)}
remarks={19:'poco rit.',47:'marcatissimo',57:'calando',69:'allargando',77:'rit. molto'}
names=['Violino I','Violino II','Viola','Violoncello','Pianoforte','Pianoforte']
short=['Vl. I','Vl. II','Vla.','Vc.','Pf.','Pf.']
def clock(n):
 return [v[2] for k,v in marks.items() if k<=n and v[2]][-1]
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
