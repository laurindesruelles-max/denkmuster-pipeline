#!/bin/sh
# Endmaster (wie 007): EQ, Gain, Höhepunkt-Swell vor dem Limiter, Limiter bei 192 kHz + 48 kHz
HIT=$1; GAIN=$2
ffmpeg -y -v error -i video_v2.mp4 -filter_complex "[0:a]equalizer=f=80:t=q:w=1:g=3,equalizer=f=2200:t=q:w=1:g=-1.5,deesser=i=0.35:m=0.5:f=0.5,highshelf=f=8000:g=-5,equalizer=f=3000:t=q:w=1.2:g=-1,volume=${GAIN}dB,volume='1+0.78*(min(max((t-($HIT-0.5))/0.6,0),1)*min(max(($HIT+3.0-t)/0.9,0),1))':eval=frame,aresample=192000,alimiter=limit=0.70:attack=1:release=60:level=false,aresample=48000:resampler=soxr,alimiter=limit=0.72:level=false[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 256k -ar 48000 video_final.mp4
