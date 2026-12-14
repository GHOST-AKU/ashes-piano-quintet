from ashes import *
from lxml import etree as ET
from engrave import grids
from pathlib import Path
root = Path(__file__).resolve().parent
folder=root.parents[1] / 'shared' / 'Ash-Wood-White'
destination=folder/'II.musicxml'
section_titles={1:'沉重的灰', 73:'喧嚣的木', 169:'白色的恐怖'}
def add(el,tag,txt=None,**kwargs):
 e=ET.SubElement(el,tag,{k.replace('_','-'):str(v) for k,v in kwargs.items()})
 if txt is not None:e.text=str(txt)
 return e
doc=ET.Element('score-partwise',version="4.0")
add(add(doc,'work'),'work-title','灰烬圆舞曲')
add(doc,'movement-number','II')
add(doc,'movement-title','灰 · 木 · 白')
enc=add(add(doc,'identification'),'encoding')
add(enc,'software','MusicXML 4.0')
add(enc,'encoding-description','Full score for two violins, viola, cello and piano.')
defs=add(doc,'defaults')
scale=add(defs,'scaling')
add(scale,'millimeters',5.25);add(scale,'tenths',40)
page=add(defs,'page-layout')
add(page,'page-height',2263);add(page,'page-width',1600)
mg=add(page,'page-margins',type='both')
for k,v in zip(['left','right','top','bottom'],[107,99,91,99]):add(mg,k+'-margin',v)
for txt,y,sz,sty in [('灰烬圆舞曲　II. 灰 · 木 · 白',2160,22,'normal'),('Valse des cendres · II     /     钢琴五重奏',2078,12,'italic')]:
 c=add(doc,'credit',page=1)
 add(c,'credit-type','title' if sz==22 else 'subtitle')
 add(c,'credit-words',txt,default_x=800,default_y=y,justify='center',valign='top',font_size=sz,font_style=sty)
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
 limits={'24':[0,2,4],'98':[0,2,4,6,9],'34':[0,2,4,6],'44':[0,2,4,6,8],'58':[0,2,5],'78':[0,2,4,7]}[meter]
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
      beams[i].append((2,('continue' if before else 'begin') if after else ('end' if before else ('backward hook' if before or u>0 else 'forward hook'))))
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
 trem_seen=False
 gliss=defaultdict(bool)
 tied=defaultdict(set)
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
   if n in section_titles: words=section_titles[n]+'    '+words
   if key:add(direction(measure,'above'),'rehearsal',key,enclosure='square',font_weight='bold')
   add(direction(measure,'above'),'words',words,font_weight='bold',relative_x=21 if key else 0)
   if bpm:
    met=add(direction(measure,'above',soundattr=dict(tempo=bpm)),'metronome',parentheses='yes',relative_x=int(sum(13 if ord(c)>255 else 6.6 for c in words)+(23 if key else 4)))
    add(met,'beat-unit','quarter');add(met,'per-minute',bpm)
  if not part and n in remarks:
   add(direction(measure,'above'),'words',remarks[n],font_style='italic')
  for j in ([4,5] if piano else [part]):
   staff=j-3 if piano else None
   notes=voices[j]
   if j==5:add(add(measure,'backup'),'duration',(t0[n+1]-t0[n])*4)
   beams=beam(notes,meters[n])
   for r,e in enumerate(notes):
    expr=e.expr
    if 't' in e.flags and not trem_seen:
     expr = (expr + '  ·  ' if expr else '') + 'trem. non mis.'
     trem_seen=True
    if expr:
     snd=None
     where=expr.casefold()
     if 'pizz' in where:snd={'pizzicato':'yes'}
     elif any(w in where for w in ('arco','ord.', 'ordinario','col legno','sul pont','sul tasto','spicc','ricochet','bariolage')):snd={'pizzicato':'no'}
     add(direction(measure,'above',staff,snd),'words',expr,font_style='italic',font_size=10)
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
     stop_tie=p in tied[j]
     if stop_tie:
      add(note,'tie',type='stop')
      tied[j].remove(p)
     if '~' in e.flags:
      add(note,'tie',type='start')
      tied[j].add(p)
     add(note,'voice',5 if j==5 else 1)
     if not e.full:
      add(note,'type',{.5:'16th',1:'eighth',1.5:'eighth',2:'quarter',3:'quarter',4:'half',6:'half',8:'whole'}[e.length])
      if e.length in (1.5,3,6):add(note,'dot')
     if staff:add(note,'staff',staff)
     if k==0:
      for num,value in beams[r]:add(note,'beam',value,number=num)
     if stop_tie or '~' in e.flags or (k==0 and (e.flags or gliss[j] and p)):
      detail=add(note,'notations')
      if stop_tie:add(detail,'tied',type='stop')
      if '~' in e.flags:add(detail,'tied',type='start')
      if k==0:
       if ')' in e.flags:add(detail,'slur',type='stop',number=1)
       if '(' in e.flags:add(detail,'slur',type='start',number=1)
       if gliss[j] and p:
        add(detail,'glissando',type='stop',number=1)
        gliss[j]=False
       if 'g' in e.flags:
        add(detail,'glissando',type='start',number=1,line_type='solid')
        gliss[j]=True
       if 't' in e.flags:
        add(add(detail,'ornaments'),'tremolo',3,type='single')
       if 'o' in e.flags or 'b' in e.flags:
        tech=add(detail,'technical')
        if 'o' in e.flags:
         harmonic=add(tech,'harmonic')
         add(harmonic,'natural')
         add(harmonic,'sounding-pitch')
        if 'b' in e.flags:add(tech,'snap-pizzicato')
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
 assert not any(openhair.values()), (part,openhair)
 assert not any(gliss.values()),(part,gliss)
 assert not any(tied.values()),(part,tied)
docbytes=ET.tostring(doc,encoding='UTF-8',xml_declaration=True,pretty_print=True,doctype='<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">')
schemafile=root.parent/'schema/musicxml.xsd'
xml=ET.fromstring(schemafile.read_bytes().replace(b'http://www.musicxml.org/xsd/',b''),base_url=schemafile.absolute().as_uri())
sc=ET.XMLSchema(xml)
sc.assertValid(ET.fromstring(docbytes))
folder.mkdir(parents=True,exist_ok=True)
destination.write_bytes(docbytes)
print('MusicXML 4.0 validated:',destination)
print('Pitched notes:',[len(p.findall('measure/note/pitch')) for p in doc.findall('part')])

