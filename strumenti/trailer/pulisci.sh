#!/bin/bash
# pulisci.sh registrazione.xxx uscita.wav : toglie i rumori e porta la voce a livello da social
T=$(mktemp -d); ffmpeg -y -loglevel error -i "$1" -vn -ar 48000 -ac 1 -c:a pcm_s16le $T/v.wav && /home/claude/voce/deep-filter -D $T/v.wav -o $T/o >/dev/null && ffmpeg -y -loglevel error -i $T/o/v.wav -af "highpass=75,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=4000:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3,loudnorm=I=-16:TP=-1.5:LRA=7" -ar 48000 "$2"
