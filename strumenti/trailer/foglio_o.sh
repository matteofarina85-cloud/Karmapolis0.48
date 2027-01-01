#!/bin/bash
# foglio.sh uscita.jpg cartella clip1 clip2 ... : 5 fotogrammi per scena
O=$1; C=$2; shift 2; A=""; N=0; T=$(mktemp -d)
for k in $*; do D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $C/$k.mp4); for i in 0 1 2 3 4; do ffmpeg -y -loglevel error -ss $(python3 -c "print(.02+$i*($D-.1)/4)") -i $C/$k.mp4 -frames:v 1 -vf scale=380:-2 $T/${k}_$i.png; A="$A -i $T/${k}_$i.png"; N=$((N+1)); done; done
ffmpeg -y -loglevel error $A -filter_complex "xstack=inputs=$N:grid=5x$((N/5))" -frames:v 1 -update 1 $O
