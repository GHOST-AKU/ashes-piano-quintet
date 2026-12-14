import fitz,sys
from pathlib import Path
for stem in sys.argv[1:]:
 pdf=fitz.open('sheet/'+stem+'.pdf')
 print(stem,len(pdf))
 for i,p in enumerate(pdf):
  p.get_pixmap(matrix=fitz.Matrix(1.4,1.4)).save('pre/'+stem+str(i+1)+'.png')
  if i==0: print(p.get_text()[:90])
