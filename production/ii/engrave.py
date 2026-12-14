"""Engraving of the second movement. Run after the notes have been written."""
from ashes import *
from pathlib import Path
import sys, json, subprocess, hashlib, re, math, functools
from concurrent.futures import ThreadPoolExecutor
base=Path(__file__).resolve().parent
root=base/'sheet'
proof=base/'proof'
labels=['Score','Violin-I','Violin-II','Viola','Cello','Piano']
ctitles=['总谱','第一小提琴','第二小提琴','中提琴','大提琴','钢琴']
bts=['Full score','Violin I','Violin II','Viola','Cello','Piano']
sections={1:'沉重的灰',73:'喧嚣的木',169:'白色的恐怖'}
sizes=[15.4,17.5,17.5,17.5,17.5,16.8]
perpage=[2,8,8,8,8,5]
typical=[3.5,4,5.7,5.7,5.7,4.65]
lengths={.5:'16',1:'8',1.5:'8.',1.75:'8..',2:'4',3:'4.',3.5:'4..',4:'2',6:'2.',7:'2..',8:'1'}
def lily(s):
 q=s[0].lower()+('is' if '#' in s else 'es' if 'b' in s else '')
 diff=int(s[-1])-3
 return q+("'"*diff if diff>=0 else ','*-diff)
def token(e):
 if e.full:s='R1*'+meters[e.n][0]+'/'+meters[e.n][1]
 else:
  p=' '.join(map(lily,e.pitches))
  s=(('<'+p+'>') if ' ' in p else p or 'r')+lengths[e.length]
 if 't' in e.flags:s+=':32'
 for k,v in [('-', '--'),('.', '-.'),('>', '->'),('^','-^'),('~','~'),('*',r'\fermata'),('o',r'\flageolet'),('b',r'\snappizzicato'),('(', '('),(')',')'),('g',r'\glissando')]:
  if k in e.flags:s+=v
 if e.dyn:s+='\\'+e.dyn
 if e.hair:s+='\\'+e.hair
 if e.expr:s+='^\\markup { \\small \\italic "'+e.expr+'" }'
 return s

def instruments(part):
 return list(range(6)) if part==0 else ([4,5] if part==5 else [part-1])
def end_silence(part,n):
 # Allow musicians time to turn pages after notes with unnotated decay.
 rows=instruments(part)
 def margin(j):
  res=0
  for k in range(n,max(n-2,0),-1):
   for e in reversed(bars[k][j]):
    if e.pitches:return res
    res+=e.length
  return res
 def pickup(j):
  res=0
  for k in range(n+1,min(N+1,n+3)):
   for e in bars[k][j]:
    if e.pitches:return res
    res+=e.length
  return res
 return min(margin(j) for j in rows)+min(pickup(j) for j in rows)
def predicted(part):
 ip=instruments(part)
 costs=[]
 for n in bars:
  vals=[]
  for j in ip:
   width=1.3
   for e in bars[n][j]:
    cost={.5:1.94,1:2.54,1.5:2.95,2:3.2,3:3.67,4:4.2,6:4.75,8:5.3}.get(e.length,5.1)
    if any(len(p)>2 for p in e.pitches):cost+=1.02
    if len(e.pitches)>1:cost+=.27
    width+=cost
   vals.append(width)
  cost=max(vals)+(1.65 if len(vals)>1 else 0)
  if n>1 and meters[n]!=meters[n-1]:cost+=3.5
  costs.append(cost)
 return costs
def make_grid(part,widths):
 # Plan each section independently, with the measured uncompressed width
 # of each bar, the clefs, indents, and page turns taken into account.
 size=sizes[part]
 pages=[]
 pp=perpage[part]
 hint=typical[part]
 intervals=[n for n in sections if n<=N]+[N+1]
 available=(183-(11 if part==0 else 0))*72.27/(25.4*size)*4-6
 acc=[0]
 for u in widths:acc.append(acc[-1]+u)
 for left,right in zip(intervals,intervals[1:]):
  first=left-1
  stop=right-1
  count=stop-first
  bound=6 if part==0 else (7 if part in [1,5] else 7)
  preferred=.945 if part==0 else .935
  factor=(.89 if part==0 else .915)
  goal=max(count/hint*.87,factor*(acc[stop]-acc[first])/available/preferred)
  ideal=max(math.ceil(count/bound),round(goal))
  if part==0:ideal=max(2,round(goal/2)*2)
  if part==0:possible=[r for r in range(max(2,ideal-2),min(ideal+10,count+1),2)]
  else:possible=range(max(1,ideal-1),min(ideal+7,count+1))
  if part==5 and first==0:possible=[11]
  @functools.lru_cache(None)
  def turns(n):return end_silence(part,n)
  best=(math.inf,[])
  for lines in possible:
   sheets=round(lines/pp) if part else int(lines/2)
   if part:
    sheets=max(1,sheets,math.ceil(lines/(pp+(.0 if part==1 else 1))))
   distribution=[lines//sheets+int(p>=sheets-lines%sheets) for p in range(sheets)]
   breaks=set()
   n=0
   for p in distribution:
    n+=p;breaks.add(n)
   # Every candidate scales gently in both directions. A width larger
   # than 1.03 has a strong penalty to avoid congested runs.
   dp={first:(0.,[])}
   for i in range(1,lines+1):
    out={}
    for n,(cost,old) in dp.items():
     for j in range(max(n+1,stop-bound*(lines-i)),min(stop-(lines-i),n+bound)+1):
      target=available-((7.8 if not part else 3.) if n==0 else 0)
      w=(acc[j]-acc[n])+(2.6 if n!=0 and j<N and meters[j+1]!=meters[j] else 0.)
      rel=factor*w/target
      c=cost+((rel-preferred)*5.7)**2+max(0,rel-1.035)**2*470
      c+=.055*(j-n-hint)**2
      if j-n==1:c+=2.6
      if j+1 in marks:c-=.63
      if i in breaks and part and i<lines:
       c+=max(0,6-turns(j))*(2.45 if part==1 else 1.15)
      if j not in out or c<out[j][0]:out[j]=(c,old+[j])
    dp=out
   if stop not in dp:continue
   c,ends=dp[stop]
   if part:
    c+=sum(max(0,num-pp)**2*.28+max(0,pp-1-num)**2*1.1 for num in distribution)
   if c<best[0]:
    n=0;arr=[]
    for p in distribution:arr.append(ends[n:n+p]);n+=p
    best=(c,arr)
  pages+=best[1]
 return pages
@functools.lru_cache(None)
def rawhash(part):
 val=(meters,marks,remarks,[(n,[[token(e) for e in bars[n][j]] for j in instruments(part)]) for n in bars])
 return hashlib.sha256(repr(val).encode()).hexdigest()
def cached(part):
 cache=proof/(labels[part]+'.json')
 if cache.exists():
  o=json.loads(cache.read_text())
  if o['hash']==rawhash(part) and len(o['data'])==N:return o['data']
 return None
@functools.lru_cache(None)
def getgrid(part):return make_grid(part,cached(part) or predicted(part))
# Keep the previous API for the MusicXML exporter.
grids=[getgrid(0),getgrid(1),getgrid(5)]
def globalvoice(part,measuring=False):
 grid=getgrid(part) if not measuring else []
 res=[]
 ends={page[-1] for page in grid[:-1]}
 lines=set(chain(*grid))
 for n,m in meters.items():
  a=''
  if n==1 or m!=meters[n-1]:
   a='\\time '+({'78':'2,2,3 ','58':'2,3 ','98':'2,2,2,3 '}.get(m,''))+m[0]+'/'+m[1]+' '
  if n in marks:
   key,h,bpm=marks[n]
   a+=r'\tempo \markup { '
   if key:a+=r'\override #\'(box-padding . 0.44) \box \bold "'+key+r'" \hspace #0.5 '
   if n in sections:a+=r'\override #\'(font-name . "Noto Serif CJK SC Bold") "'+sections[n]+r'" \hspace #0.8 '
   a+=r'\bold "'+h+'" } '
   if bpm:a+='4 = '+str(bpm)+' '
  if n in remarks:a+=r'\tempo \markup { \normal-text \italic "'+remarks[n]+'" } '
  a+='s1*'+m[0]+'/'+m[1]
  if n==N:a+=' \\bar "|."'
  elif n+1 in marks and marks[n+1][0]:a+=' \\bar "||"'
  if n in ends:a+=' \\pageBreak'
  elif n in lines and n<N:a+=' \\break'
  elif not measuring and n<N:a+=' \\noBreak'
  res.append('  '+a)
 return '\n'.join(res).replace("\\'(","'(")
def layout(part,measuring=False):
 score=not part;keys=part==5
 ssize=sizes[part]
 role=ctitles[part]+'   /   '+bts[part]
 running='Valse des cendres  ·  II'
 header=r'''\version "2.24.3"
#(set-global-staff-size %s)
#(set-default-paper-size "a4")
\header {
 title = \markup \override #'(font-name . "Noto Serif CJK SC Bold") \fontsize #%s "灰 烬 圆 舞 曲    II.   灰 · 木 · 白"
 subtitle = \markup \normal-text \italic \fontsize #2 "Valse des cendres   ·   II"
 subsubtitle = \markup \override #'(font-name . "Noto Serif CJK SC") \fontsize #-1 "%s"
 tagline = ##f
}
\paper {
  #(define fonts (set-global-fonts #:roman "TeX Gyre Schola" #:sans "TeX Gyre Heros" #:factor (/ staff-height pt 20)))
  left-margin = 14\mm
  right-margin = 13\mm
  top-margin = 12\mm
  bottom-margin = 13\mm
  indent = %s\mm
  short-indent = %s\mm
  %s
  ragged-last = ##f
  ragged-bottom = ##f
  ragged-last-bottom = ##f
  print-first-page-number = ##f
  oddHeaderMarkup = \markup \unless \on-first-page \fill-line {
      \fontsize #-1 \italic "%s"
      \fontsize #-2 \smallCaps "%s"
      \fontsize #-1 \fromproperty #'page:page-number-string }
  evenHeaderMarkup = \oddHeaderMarkup
  oddFooterMarkup = ##f
  evenFooterMarkup = ##f
  top-system-spacing = #'((basic-distance . 13) (minimum-distance . 9) (padding . 4) (stretchability . 15))
  markup-system-spacing = #'((basic-distance . 10) (minimum-distance . 8) (padding . 3) (stretchability . 8))
  system-system-spacing = #'((basic-distance . %s) (minimum-distance . 10) (padding . 2.0) (stretchability . 28))
  last-bottom-spacing = #'((basic-distance . 10) (minimum-distance . 6) (padding . 3) (stretchability . 10))
}
'''%(ssize,3 if score else 2,'钢琴五重奏      /      '+role,21 if score else 4,11 if score else 0,'page-breaking = #ly:one-line-breaking' if measuring else 'page-count = #'+str(len(getgrid(part))),running,bts[part],21 if score else 14)
 return header
def engraving(part,measuring=False):
 code=layout(part,measuring)
 code+='timing = {\n'+globalvoice(part,measuring)+'\n}\n'
 pn=['oneViolin','twoViolin','altoPart','celloPart','upper','lower']
 for j in instruments(part):
  code+=pn[j]+' = {\n  \\clef '+['treble','treble','alto','bass','treble','bass'][j]+'\n'
  if measuring and j==instruments(part)[0]:
   code+=r'''\override Staff.BarLine.after-line-breaking = #(lambda (g) 
   (ly:message "@BAR ~a" (ly:grob-relative-coordinate g (ly:grob-system g) X)))
'''
  for n in bars:
   code+='  '+' '.join(token(e) for e in bars[n][j])+' | % '+str(n)+'\n'
  code+='}\n'
 def nameblock(j):
  return ' \\with { instrumentName = \\markup \\small "'+names[j]+'" shortInstrumentName = \\markup \\small "'+short[j]+'" }' if not part else ''
 def st(j):
  return '  \\new Staff'+(nameblock(j) if j<4 else '')+' << '+('\\timing ' if j==max(0,part-1) else '')+'\\'+pn[j]+' >>\n'
 code+='\\score {\n<<\n'
 if not part:code+=' \\new StaffGroup <<\n'+''.join(st(i) for i in range(4))+' >>\n'
 if part in [0,5]:code+=' \\new PianoStaff'+nameblock(4)+' <<\n'+st(4)+st(5)+' >>\n'
 else:code+=st(part-1)
 code+=r'''>> 
\layout {
  \context {
    \Score
    autoBeaming = ##t
    \override BarNumber.font-size = #-2
    \override BarNumber.break-visibility = ##(#f #f #t)
    \override BarNumber.padding = #1
    \override MetronomeMark.padding = #2
    \override MetronomeMark.font-size = #0
    \override MetronomeMark.break-align-symbols = #'(left-edge staff-bar)
    \override SpacingSpanner.uniform-stretching = ##f
    \override DynamicLineSpanner.staff-padding = #1.2
    \override TextScript.staff-padding = #1.4
    \override StaffGrouper.staff-staff-spacing = #'((basic-distance . 13) (minimum-distance . 9) (padding . 1.4) (stretchability . 9))
    \override StaffGrouper.staffgroup-staff-spacing = #'((basic-distance . 16) (minimum-distance . 10) (padding . 1.5) (stretchability . 13))
  }
  \context { \Staff \accidentalStyle modern }
}
}
'''
 dest=proof if measuring else root
 dest.mkdir(parents=True, exist_ok=True)
 (dest/(labels[part]+'.ly')).write_text(code)
def run(part,measuring):
 dest=proof if measuring else root
 label=labels[part]
 cmd=['lilypond','-dno-point-and-click']
 if measuring:cmd+=['-dno-print-pages']
 cmd+=[label+'.ly']
 res=subprocess.run(cmd,cwd=dest,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 o=res.stdout.decode('utf-8','replace')
 (dest/(label+'.log')).write_text(o)
 if res.returncode:
  print('!!',label,o[:1200]);raise Exception(label)
 if measuring:
  pos=[float(v) for v in re.findall('@BAR ([0-9.]+)',o)]
  assert len(pos)==N,(label,len(pos),N)
  w=[pos[0]-7.5]+[v-u for u,v in zip(pos,pos[1:])]
  assert min(w)>0,(label,min(w))
  (proof/(label+'.json')).write_text(json.dumps({'hash':rawhash(part),'data':w}))
  getgrid.cache_clear()
 print(dest,label,'warnings',o.count('warning:'),'pages',len(getgrid(part)),flush=True)
def produce(part):
 if cached(part) is None:
  engraving(part,True)
  run(part,True)
 engraving(part)
 if '--run' in sys.argv:run(part,False)
if __name__=='__main__':
 pool=ThreadPoolExecutor(3)
 sel=[int(s) for s in sys.argv[1:] if s.isdigit()] or [0,1,5,2,3,4]
 list(pool.map(produce,sel))
