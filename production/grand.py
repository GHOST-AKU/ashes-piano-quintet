exec(open('fetch.py').read().split('pairs=[]')[0])
pairs=[]
for d in json.loads(Path('grand.json').read_text())['tree']:
 v=d['path']
 m=re.match('Samples/([A-G]#?[0-8])v(3|6|9|13).flac',v)
 if not m: continue
 key=note(m[1])+int('#' in m[1])
 if key<24 or key>96: continue
 pairs.append(('https://raw.githubusercontent.com/sfzinstruments/SalamanderGrandPiano/master/'+urllib.parse.quote(v),v.split('/')[-1]))
with concurrent.futures.ThreadPoolExecutor(5) as p:list(p.map(download,pairs))
