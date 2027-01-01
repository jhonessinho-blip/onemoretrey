#!/bin/bash
# bash join3d.sh EP N SAIDA.mp4
set -e; cd "$(dirname "$0")"; rm -f $1_l.txt; for i in $(seq 0 $(($2-1)));do echo "file $1_v$i.mp4">>$1_l.txt;done
ffmpeg -y -loglevel error -f concat -safe 0 -i $1_l.txt -i $1_mix.wav -map 0:v -map 1:a -c:v libx264 -crf 23 -preset medium -maxrate 5M -bufsize 10M -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5:LRA=7 -ar 48000 -c:a aac -b:a 160k -shortest -movflags +faststart "$3"
ffmpeg -y -loglevel error -i "$3" -vf "fps=1/1.4,scale=200:-1,tile=9x5" -frames:v 1 cs.jpg
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames:format=duration,size -of csv "$3"
