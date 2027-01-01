#!/bin/bash
# bash render_all.sh EP  : 8 partes, 2 por vez (cerca de 20 min); acompanhar EP_log0/1
# Se a maquina reiniciar, rode de novo: partes prontas sao mantidas. Use "bash render_all.sh EP novo" para refazer tudo.
cd "$(dirname "$0")"; [ "$2" = novo ] && rm -f $1_v*.mp4; rm -f tmp_$1_*
for k in 0 1;do (for j in 0 1 2 3;do i=$((j*2+k));[ -f $1_v$i.mp4 ]||python3 render3d.py $1 seg $i 8;done >$1_log$k 2>&1)& done;wait
