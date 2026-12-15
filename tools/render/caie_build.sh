set -e
S=/mnt/user-data/uploads/IMG_9712.mp4
SEG="2:8:2 8:150:12 155:161:2 161:250:12 250:340:12 361:367:2 367:382:6 382:420:6 420:431:3"
i=0; IN=""; FC=""; CC=""
for s in $SEG; do IFS=: read a b sp <<< "$s"; d=$((b-a))
 IN="$IN -ss $a -t $d -i $S"
 FC="$FC[$i:v]setpts=PTS/$sp,fps=30,scale=1080:1920,setsar=1,format=yuv420p[v$i];"
 CC="$CC[v$i]"; i=$((i+1)); done
IN="$IN -loop 1 -t 3.5 -i end.jpg"
FC="$FC[$i:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p,fade=t=in:st=0:d=0.4[v$i];"; CC="$CC[v$i]"; i=$((i+1))
FC="${FC}${CC}concat=n=$i:v=1:a=0[base]"
ffmpeg -v error -y $IN -filter_complex "$FC" -map "[base]" -c:v libx264 -preset veryfast -crf 18 base.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 base.mp4
