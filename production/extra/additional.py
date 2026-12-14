exec(open('trim.py').read().split("x=load('alex.ogg')")[0])
for key,hz in [(10616,492),(10630,513),(10641,587),(10644,653),(10628,1112),(10639,1171.2),(10632,2097),(10612,1745.3)]:
 save('harm' if key in [10639,10632,10612] else 'pont',hz,load(f'{key}.mp3'),hz*.71,fade=(.012,.064))
