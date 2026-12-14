import verovio as vrv
from pathlib import Path
t=vrv.toolkit()
t.setOptions({'breaks':'encoded','pageWidth':2100,'pageHeight':2970,'scale':35,'adjustPageHeight':False})
p=Path('../shared/Valse-des-cendres/Valse-des-cendres.musicxml')
assert t.loadFile(str(p))
print('Verovio read OK,', t.getPageCount(), 'pages')
for page in range(1,t.getPageCount()+1):
 svg=t.renderToSVG(page)
 assert '<svg' in svg
 Path('pre/xml%d.svg'%page).write_text(svg)
Path('pre/check.mid').write_bytes(__import__('base64').b64decode(t.renderToMIDI()))
import mido
m=mido.MidiFile('pre/check.mid')
print(m.length,[sum(1 for e in t if e.type=='note_on' and e.velocity) for t in m.tracks])
