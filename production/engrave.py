from ashes import *
from pathlib import Path
root=Path('sheet')
grids=[[[4,8],[12,16],[20,24],[28,32],[36,40],[44,48],[53,58],[62,66],[70,78]],
       [[8,14,20,26,32,37,43,48],[53,58,62,66,70,74,78]],
       [[5,10,15,20,24],[28,32,36,40,44,48],[54,58,62,66,70,78]]]
labels=['Score','Violin-I','Violin-II','Viola','Cello','Piano']
ctitles=['总谱','第一小提琴','第二小提琴','中提琴','大提琴','钢琴']
bts=['Full score','Violin I','Violin II','Viola','Cello','Piano']
def lily(s):
 q=s[0].lower()+('is' if '#' in s else 'es' if 'b' in s else '')
 diff=int(s[-1])-3
 return q+("'"*diff if diff>=0 else ','*-diff)
def token(e):
 if e.full:s='R1*'+meters[e.n][0]+'/'+meters[e.n][1]
 else:
  p=' '.join(map(lily,e.pitches))
  s=(('<'+p+'>') if ' ' in p else p or 'r')+{.5:'16',1:'8',1.5:'8.',2:'4',3:'4.',4:'2',6:'2.',8:'1'}[e.length]
 for k,v in [('-', '--'),('.', '-.'),('>', '->'),('^','-^'),('~','~'),('*',r'\fermata'),('(', '('),(')',')')]:
  if k in e.flags:s+=v
 if e.dyn:s+='\\'+e.dyn
 if e.hair:s+='\\'+e.hair
 if e.expr:s+='^\\markup { \\small \\italic "'+e.expr+'" }'
 return s
def globalvoice(part):
 grid=grids[0 if part==0 else 1 if part<=4 else 2]
 res=[]
 for n,m in meters.items():
  a=''
  if n==1 or m!=meters[n-1]:
   a='\\time '+({'78':'2,2,3 ','58':'2,3 '}.get(m,''))+m[0]+'/'+m[1]+' '
  if n in marks:
   key,h,bpm=marks[n]
   if key:a+=r'\tempo \markup { \override #\'(box-padding . 0.45) \box \bold "'+key+r'" \hspace #0.6 \bold "'+h+'" } '
   else:a+=r'\tempo "'+h+'" '
   if bpm:a+='4 = '+str(bpm)+' '
  if n in remarks:a+=r'\tempo \markup { \normal-text \italic "'+remarks[n]+'" } '
  a+='s1*'+m[0]+'/'+m[1]
  if n==N:a+=' \\bar "|."'
  elif n+1 in marks and marks[n+1][0]:a+=' \\bar "||"'
  if n in [l[-1] for l in grid][:-1]:a+=' \\pageBreak'
  elif n in list(chain(*grid)) and n<N:a+=' \\break'
  res.append('  '+a)
 return '\n'.join(res).replace("\\'(","'(")
def layout(part):
 score=not part; keys=part==5
 ssize=16.25 if score else (16.75 if keys else 18.25)
 role=ctitles[part]+'   /   '+bts[part]
 running='Valse des cendres'
 header='''\\version "2.24.3"
#(set-global-staff-size %s)
#(set-default-paper-size "a4")
\\header {
 title = \\markup \\override #'(font-name . "Noto Serif CJK SC Bold") \\fontsize #%s "灰 烬 圆 舞 曲"
 subtitle = \\markup \\normal-text \\italic \\fontsize #2 "Valse des cendres"
 subsubtitle = \\markup \\override #'(font-name . "Noto Serif CJK SC") \\fontsize #-1 "%s"
 tagline = ##f
}
\\paper {
  #(define fonts (set-global-fonts #:roman "TeX Gyre Schola" #:sans "TeX Gyre Heros" #:factor (/ staff-height pt 20)))
  left-margin = 14\\mm
  right-margin = 13\\mm
  top-margin = 12\\mm
  bottom-margin = 13\\mm
  indent = %s\\mm
  short-indent = %s\\mm
  page-count = #%s
  ragged-last = ##f
  ragged-bottom = ##f
  ragged-last-bottom = ##f
  print-first-page-number = ##f
  oddHeaderMarkup = \\markup \\unless \\on-first-page \\fill-line {
      \\fontsize #-1 \\italic "%s"
      \\fontsize #-2 \\smallCaps "%s"
      \\fontsize #-1 \\fromproperty #'page:page-number-string }
  evenHeaderMarkup = \\oddHeaderMarkup
  oddFooterMarkup = ##f
  evenFooterMarkup = ##f
  top-system-spacing = #'((basic-distance . 13) (minimum-distance . 9) (padding . 4) (stretchability . 15))
  markup-system-spacing = #'((basic-distance . 10) (minimum-distance . 8) (padding . 3) (stretchability . 8))
  system-system-spacing = #'((basic-distance . %s) (minimum-distance . 10) (padding . 2.0) (stretchability . 28))
  last-bottom-spacing = #'((basic-distance . 10) (minimum-distance . 6) (padding . 3) (stretchability . 10))
}
'''%(ssize,4 if score else 3,'钢琴五重奏      /      '+role,21 if score else 4,11 if score else 0,9 if score else (3 if keys else 2),running,bts[part],21 if score else 14)
 return header
def engraving(part):
 code=layout(part)
 code+='timing = {\n'+globalvoice(part)+'\n}\n'
 pn=['oneViolin','twoViolin','altoPart','celloPart','upper','lower']
 for j in range(6):
  if part and not (part-1==j or (part==5 and j==5)):continue
  code+=pn[j]+' = {\n  \\clef '+['treble','treble','alto','bass','treble','bass'][j]+'\n'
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
\\layout {
  \\context {
    \\Score
    autoBeaming = ##t
    \\override BarNumber.font-size = #-2
    \\override BarNumber.break-visibility = ##(#f #f #t)
    \\override BarNumber.padding = #1
    \\override MetronomeMark.padding = #2
    \\override MetronomeMark.font-size = #0
    \\override MetronomeMark.break-align-symbols = #'(left-edge staff-bar)
    \\override SpacingSpanner.uniform-stretching = ##f
    \\override DynamicLineSpanner.staff-padding = #1.2
    \\override TextScript.staff-padding = #1.4
    \\override StaffGrouper.staff-staff-spacing = #'((basic-distance . 13) (minimum-distance . 9) (padding . 1.4) (stretchability . 9))
    \\override StaffGrouper.staffgroup-staff-spacing = #'((basic-distance . 16) (minimum-distance . 10) (padding . 1.5) (stretchability . 13))
  }
  \\context { \\Staff \\accidentalStyle modern }
}
}
'''.replace('\\\\','\\')
 (root/(labels[part]+'.ly')).write_text(code)
if __name__=='__main__':
 for p in range(6):engraving(p)
