set -e
D=../../shared/Ash-Wood-White
ffmpeg -hide_banner -nostats -loglevel error -i full.wav -i ii-chapters.ffmeta \
-af 'aresample=88200,volume=5.6dB,alimiter=limit=0.838:attack=6:release=95:level=false:latency=true,aresample=44100,apad=whole_len=13230000,atrim=end_sample=13230000' \
-map_metadata:g -1 -map_chapters 1 -metadata:c:0 title="沉重的灰" -metadata:c:1 title="喧嚣的木" -metadata:c:2 title="白色的恐怖" -c:a libmp3lame -ar 44100 -b:a 320k -id3v2_version 3 -write_xing 1 \
-metadata title="灰烬圆舞曲 II. 灰 · 木 · 白" -metadata album="Valse des cendres · 钢琴五重奏" \
-metadata genre="Chamber Music" -metadata track="2" -metadata date="2026" \
-metadata comment="Piano quintet, sampled performance. Cut, processed, retuned and mixed from Alex Dee, Violin sounds and techniques (2006), https://commons.wikimedia.org/wiki/File:Violin_sounds_and_techniques.ogg CC BY 2.5 https://creativecommons.org/licenses/by/2.5/ and Alexander Holm, Salamander Grand Piano V3, https://github.com/sfzinstruments/SalamanderGrandPiano CC BY 3.0 https://creativecommons.org/licenses/by/3.0/ . Also Poppy Crum/batchku, maronid, VSCO 2 CE and U. Iowa MIS." \
-y "$D/II.mp3"
ffprobe -v error -show_chapters -show_entries stream=sample_rate,channels,bit_rate,codec_name:format=duration:format_tags=title,comment "$D/II.mp3"
ffmpeg -hide_banner -nostats -i "$D/II.mp3" -filter:a 'ebur128=peak=true:framelog=verbose' -f null - 2>&1 | tail -15
