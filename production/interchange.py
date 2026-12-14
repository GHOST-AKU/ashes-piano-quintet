from ashes import *
from lxml import etree as ET
from engrave import grids
from pathlib import Path
folder=Path('../shared/Valse-des-cendres')
destination=folder/'Valse-des-cendres.musicxml'
def add(el,tag,txt=None,**kwargs):
 e=ET.SubElement(el,tag,{k.replace('_','-'):str(v) for k,v in kwargs.items()})
 if txt is not None:e.text=str(txt)
 return e
doc=ET.Element('score-partwise',version="4.0")
add(add(doc,'work'),'work-title','灰烬圆舞曲')
add(doc,'movement-title','Valse des cendres')
enc=add(add(doc,'identification'),'encoding')
add(enc,'software','Valse des cendres · Piano quintet')
add(enc,'encoding-description','Full score for two violins, viola, cello and piano.')
defs=add(doc,'defaults')
scale=add(defs,'scaling')
add(scale,'millimeters',6.0);add(scale,'tenths',40)
page=add(defs,'page-layout')
add(page,'page-height',1980);add(page,'page-width',1400)
mg=add(page,'page-margins',type='both')
for k,v in zip(['left','right','top','bottom'],[93,87,80,87]):add(mg,k+'-margin',v)
for txt,y,sz,sty in [('灰烬圆舞曲',1885,22,'normal'),('Valse des cendres   ·   钢琴五重奏',1810,12,'italic')]:
 c=add(doc,'credit',page=1)
 add(c,'credit-type','title' if sz==22 else 'subtitle')
 add(c,'credit-words',txt,default_x=700,default_y=y,justify='center',valign='top',font_size=sz,font_style=sty)
lst=add(doc,'part-list')
ident=['strings.violin','strings.violin','strings.viola','strings.cello','keyboard.piano.grand']
for j in range(5):
 if j==0:
  g=add(lst,'part-group',number=1,type='start')
  add(g,'group-symbol','bracket');add(g,'group-barline','yes')
 if j==4:add(lst,'part-group',number=1,type='stop')
 section=add(lst,'score-part',id='P'+str(j+1))
 add(section,'part-name',names[j]);add(section,'part-abbreviation',short[j])
 iid=f'P{j+1}-I1'
 inst=add(section,'score-instrument',id=iid)
 add(inst,'instrument-name',names[j]);add(inst,'instrument-abbreviation',short[j]);add(inst,'instrument-sound',ident[j])
 m=add(section,'midi-instrument',id=iid)
 add(m,'midi-channel',j+1);add(m,'midi-program',[41,41,42,43,1][j]);add(m,'pan',[-34,-13,11,31,0][j])
def direction(bar,side,staff=None,soundattr=None):
 d=add(bar,'direction',placement=side)
 w=add(d,'direction-type')
 if staff:add(d,'staff',staff)
 if soundattr:add(d,'sound',**soundattr)
 return w
def beam(notes,meter):
 limits={'34':[0,2,4,6],'44':[0,2,4,6,8],'58':[0,2,5],'78':[0,2,4,7]}[meter]
 beams=defaultdict(list)
 for a,b in zip(limits,limits[1:]):
  run=[]
  def send():
   if len(run)>=2:
    for u,i in enumerate(run):
     beams[i].append((1,'begin' if u==0 else 'end' if u==len(run)-1 else 'continue'))
     if notes[i].length==.5:
      before=u>0 and notes[run[u-1]].length==.5
      after=u+1<len(run) and notes[run[u+1]].length==.5
      beams[i].append((2,('continue' if before else 'begin') if after else ('end' if before else 'backward hook')))
  for i,e in enumerate(notes):
   if not a<=e.beat<b:continue
   if e.pitches and e.length<2:run.append(i)
   else:send();run=[]
  send()
 return beams
sysend=list(chain(*grids[0]))
pgend=[page[-1] for page in grids[0]]
for part in range(5):
 el=add(doc,'part',id='P'+str(part+1))
 piano=part==4
 openhair={}
 for n,voices in bars.items():
  measure=add(el,'measure',number=n)
  if n-1 in sysend:
   add(measure,'print',**({'new_page':'yes'} if n-1 in pgend else {'new_system':'yes'}))
  if n==1 or meters[n]!=meters[n-1]:
   attr=add(measure,'attributes')
   if n==1:
    add(attr,'divisions',8)
    add(add(attr,'key'),'fifths',0)
   ts=add(attr,'time')
   add(ts,'beats',meters[n][0]);add(ts,'beat-type',meters[n][1])
   if n==1:
    if piano:add(attr,'staves',2)
    for cnt,j in enumerate(([4,5] if piano else [part]),1):
     clef=add(attr,'clef',**({'number':cnt} if piano else {}))
     add(clef,'sign','GGCFGF'[j]);add(clef,'line',[2,2,3,4,2,4][j])
  if part==0 and n in marks:
   key,words,bpm=marks[n]
   if key:add(direction(measure,'above'),'rehearsal',key,enclosure='square',font_weight='bold')
   add(direction(measure,'above'),'words',words,font_weight='bold',relative_x=21 if key else 0)
   if bpm:
    met=add(direction(measure,'above',soundattr=dict(tempo=bpm)),'metronome',parentheses='yes',relative_x=int(len(words)*6.6+(23 if key else 4)))
    add(met,'beat-unit','quarter');add(met,'per-minute',bpm)
  if not part and n in remarks:
   add(direction(measure,'above'),'words',remarks[n],font_style='italic')
  for j in ([4,5] if piano else [part]):
   staff=j-3 if piano else None
   notes=voices[j]
   if j==5:add(add(measure,'backup'),'duration',(t0[n+1]-t0[n])*4)
   beams=beam(notes,meters[n])
   for r,e in enumerate(notes):
    if e.expr:
     snd=None
     if e.expr=='pizz.':snd={'pizzicato':'yes'}
     if e.expr=='arco':snd={'pizzicato':'no'}
     add(direction(measure,'above',staff,snd),'words',e.expr,font_style='italic',font_size=10)
    if e.dyn or e.hair:
     if openhair.get(j):
      add(direction(measure,'below',staff),'wedge',type='stop',number=1)
      openhair[j]=False
     if e.dyn:
      dy=add(direction(measure,'below',staff),'dynamics')
      add(dy,e.dyn)
     if e.hair and e.hair!='!':
      add(direction(measure,'below',staff),'wedge',type='crescendo' if e.hair=='<' else 'diminuendo',number=1)
      openhair[j]=True
    for k,p in enumerate(e.pitches or [None]):
     note=add(measure,'note')
     if k>0:add(note,'chord')
     if p:
      pitch=add(note,'pitch')
      add(pitch,'step',p[0])
      if 'b' in p or '#' in p:add(pitch,'alter',-1 if 'b' in p else 1)
      add(pitch,'octave',p[-1])
     else:add(note,'rest',**({'measure':'yes'} if e.full else {}))
     add(note,'duration',int(e.length*4))
     add(note,'voice',5 if j==5 else 1)
     if not e.full:
      add(note,'type',{.5:'16th',1:'eighth',1.5:'eighth',2:'quarter',3:'quarter',4:'half',6:'half',8:'whole'}[e.length])
      if e.length in (1.5,3,6):add(note,'dot')
     if staff:add(note,'staff',staff)
     if k==0:
      for num,value in beams[r]:add(note,'beam',value,number=num)
      if e.flags:
       detail=add(note,'notations')
       if '(' in e.flags:add(detail,'slur',type='start',number=1)
       if ')' in e.flags:add(detail,'slur',type='stop',number=1)
       if '*' in e.flags:add(detail,'fermata',type='upright')
       if any(c in e.flags for c in '-.>^'):
        art=add(detail,'articulations')
        if '.' in e.flags and '-' in e.flags:add(art,'detached-legato')
        else:
         if '.' in e.flags:add(art,'staccato')
         if '-' in e.flags:add(art,'tenuto')
        if '>' in e.flags:add(art,'accent')
        if '^' in e.flags:add(art,'strong-accent',type='up')
  if n==N or (n+1 in marks and marks[n+1][0]):
   add(add(measure,'barline',location='right'),'bar-style','light-heavy' if n==N else 'light-light')
 assert not any(openhair.values())
ET.ElementTree(doc).write(str(destination),encoding='UTF-8',xml_declaration=True,pretty_print=True,doctype='<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">')
schemafile=Path('schema/musicxml.xsd')
xml=ET.fromstring(schemafile.read_bytes().replace(b'http://www.musicxml.org/xsd/',b''),base_url=schemafile.absolute().as_uri())
sc=ET.XMLSchema(xml)
read=ET.parse(str(destination))
sc.assertValid(read)
print('MusicXML 4.0 schema passed')
