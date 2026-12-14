from pathlib import Path
from lxml import etree as ET
import verovio as vrv, sys, mido, base64, io
root = Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else root.parents[1]/'shared'/'Ash-Wood-White'/'II.musicxml'
data=ET.parse(str(src))
ov=vrv.toolkit()
ov.setOptions({'breaks':'encoded', 'pageWidth':2100,'pageHeight':2970,'scale':40})
assert ov.loadFile(str(src))
print(f'Verovio successfully imported {src.name} with {ov.getPageCount()} pages')
for p in range(1,ov.getPageCount()+1):
 img=ov.renderToSVG(p)
 assert '<svg' in img
 if p==1 and len(sys.argv)>2:
  Path(sys.argv[2]).write_text(img)
count=0
for part in data.iter('part'):
 for bar in part.findall('measure'):
  ts=bar.find('attributes/time')
  if ts is not None:size=32*int(ts.findtext('beats'))//int(ts.findtext('beat-type'))
  duration=sum(int(i.findtext('duration')) for i in bar.findall('note') if i.find('chord') is None)-sum(int(i.findtext('duration')) for i in bar.findall('backup'))
  assert duration==size,(part.get('id'),bar.get('number'),duration,size)
  count+=1
print(count,'part measures checked')
for symbol in ['glissando','harmonic','snap-pizzicato','tremolo','slur','wedge','rehearsal']:
 print(symbol,len(data.findall('.//'+symbol)))
mid=base64.b64decode(ov.renderToMIDI())
m=mido.MidiFile(file=io.BytesIO(mid))
print('MIDI duration and note counts',m.length,[sum(1 for e in t if e.type=='note_on' and e.velocity) for t in m.tracks])
