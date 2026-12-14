from pathlib import Path
import subprocess,concurrent.futures,json,urllib.parse
tree=json.loads(Path('../inst/tree.json').read_text())['tree']
pairs=[('https://raw.githubusercontent.com/sgossner/VSCO-2-CE/master/'+urllib.parse.quote(t['path']),'source/'+Path(t['path']).name,t['size']) for t in tree if t['path'].startswith('Strings/Solo Violin/Trem/') and t['path'].endswith('.wav')]
pairs+=[('https://api.github.com/repos/sgossner/VCSL/git/trees/master?recursive=1','vcsl.json',0)]
def fetch(p):
 url,out,size=p
 if Path(out).exists() and (not size or Path(out).stat().st_size==size):return
 q=subprocess.run(['curl','-fsSL','--max-time','50','-o',out,url],capture_output=True)
 if q.returncode:
  print(out,q.stderr.decode(),flush=True)
  return
 print(out,Path(out).stat().st_size,'OK' if not size or Path(out).stat().st_size==size else 'wrong length',flush=True)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(5) as pool:list(pool.map(fetch,pairs))
