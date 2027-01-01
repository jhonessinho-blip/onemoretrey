#!/bin/bash
# bash render_all.sh EP  : 8 partes, 2 por vez (cerca de 20 min); acompanhar EP_log0/1
cd "$(dirname "$0")"; rm -f $1_v*.mp4
for k in 0 1;do (for j in 0 1 2 3;do python3 render3d.py $1 seg $((j*2+k)) 8;done >$1_log$k 2>&1)& done;wait
