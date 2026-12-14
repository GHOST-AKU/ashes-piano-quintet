import re,os,json,concurrent.futures,urllib.parse,subprocess
from pathlib import Path
os.chdir('inst')
def note(s):return 12*(int(s[-1])+1)+'C D EF G A B'.index(s[0])-int('b' in s)
def download(pair):
 url,out=pair
 if Path(out).exists() and Path(out).stat().st_size>10000:return
 run=subprocess.run(['curl','--retry','1','-fsSL','--max-time','60','-o',out,url],capture_output=True)
 if run.returncode: print('X',out,run.stderr.decode()[:80],flush=True);return
 print(out,Path(out).stat().st_size,flush=True)
pairs=[]
for i,low in [('violin',55),('viola',48),('cello',36)]:
 for v in re.findall('href="([^"]+aiff)"',Path("MIS"+i+".html").read_text(encoding='latin1')):
  nm=v.split('/')[-1]
  data=nm.split('.')
  if len(data)<6:continue
  string=[w for w in data if w.startswith('sul')][0][-1]
  root=low+7*({'violin':'GDAE','viola':'CGDA','cello':'CGDA'}[i].index(string))
  notes=[note(s) for s in re.findall('[A-G]b?[1-7]',data[-2])]
  if not notes or notes[0]>=root+(7 if root!=low+21 else 14):continue
  if not (('pizz' in v and 'mf' in v and i!='violin') or ('arco' in v and (i!='violin' or '.mf.' in v))):continue
  pairs.append(('https://theremin.music.uiowa.edu/'+urllib.parse.quote(v),nm))
for d in json.loads(Path("tree.json").read_text())['tree']:
 v=d['path']
 if 'Solo Violin' not in v or not v.endswith('.wav'):continue
 if 'rr2' in v.lower() and 'spic' not in v:continue
 if 'Trem' in v: continue
 if any(a in v for a in ['_G6','_A6','_C7']):continue
 pairs.append(('https://raw.githubusercontent.com/sgossner/VSCO-2-CE/master/'+urllib.parse.quote(v),v.split('/')[-1]))
pairs+=[('https://api.github.com/repos/sfzinstruments/SalamanderGrandPiano/git/trees/master?recursive=1','grand.json'),('https://freepats.zenvoid.org/Piano/SalamanderGrandPiano/','piano.html'),('https://raw.githubusercontent.com/sgossner/VSCO-2-CE/master/LICENSE','LICENSE-vsco.txt')]
with concurrent.futures.ThreadPoolExecutor(5) as p:list(p.map(download,pairs[::-1]))
