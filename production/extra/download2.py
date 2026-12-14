from lxml import html
from pathlib import Path
import concurrent.futures, re,subprocess
def download(i):
 name='maronid' if i==661854 else 'batchku'
 url=f'https://freesound.org/people/{name}/sounds/{i}/'
 if not Path(f'{i}.html').exists():subprocess.run(['curl','-fsSL','--max-time','16',url,'-o',f'{i}.html'],check=True)
 s=Path(f'{i}.html').read_text()
 if 'href="https://creativecommons.org/publicdomain/zero/' not in s and 'href="http://creativecommons.org/publicdomain/zero/' not in s:
  print('not CC0',i);return
 m=re.search(r'https://cdn.freesound.org/previews/\d+/\d+_\d+-hq.mp3',s)
 if not m:print('no preview',i);return
 print(i,m.group(0),re.search('data-title="(.+?)"',s).group(1),flush=True)
 subprocess.run(['curl','-fsSL','--max-time','16',m.group(0),'-o',f'{i}.mp3'],check=True)
with concurrent.futures.ThreadPoolExecutor(4) as p:
 list(p.map(download,[10616,10630,10641,10644,10628,10639,10632,10612]))
