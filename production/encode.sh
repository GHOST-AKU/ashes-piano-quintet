set -e
D=../shared/Valse-des-cendres
ffmpeg -hide_banner -nostats -loglevel error -i full.wav \
-af 'aresample=88200,volume=5.6dB,alimiter=limit=0.835:attack=6:release=95:level=false:latency=true,aresample=44100,apad=whole_len=7938000,atrim=end_sample=7938000' \
-map_metadata -1 -c:a libmp3lame -ar 44100 -b:a 320k -id3v2_version 3 -write_xing 1 \
-metadata title="灰烬圆舞曲" -metadata album="Valse des cendres · 钢琴五重奏" \
-metadata genre="Chamber Music" -metadata track="1" -metadata date="2026" \
-metadata comment="Original piano quintet. Sampled performance. Piano adapted from Salamander Grand Piano V3 by Alexander Holm (https://github.com/sfzinstruments/SalamanderGrandPiano), CC BY 3.0 (https://creativecommons.org/licenses/by/3.0/). Strings adapted from the University of Iowa Musical Instrument Samples and Versilian Studios VSCO 2 CE (CC0)." \
-y "$D/Valse-des-cendres.mp3"
ffprobe -hide_banner "$D/Valse-des-cendres.mp3"
ffmpeg -hide_banner -nostats -i "$D/Valse-des-cendres.mp3" -filter:a 'ebur128=peak=true:framelog=verbose' -f null - 2>&1 | tail -15
