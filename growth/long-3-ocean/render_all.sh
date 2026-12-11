#!/bin/bash
# Renders the page in 3000-frame chunks (2 parallel workers), encodes each chunk, deletes its frames.
cd "$(dirname "$0")"; mkdir -p out frames
TOTAL=$(python3 -c "import json;print(int(json.load(open('timeline.json'))['total']*30))")
k=0
for ((A=0; A<TOTAL; A+=3000)); do
  B=$((A+3000)); [ $B -gt $TOTAL ] && B=$TOTAL; M=$(((A+B)/2))
  if [ ! -f out/part_$(printf %02d $k).mp4 ]; then
    START=$A END=$M PR=pr_a.html node r16.mjs > ra.log 2>&1 &
    START=$M END=$B PR=pr_b.html node r16.mjs > rb.log 2>&1 &
    wait
    ffmpeg -y -loglevel error -framerate 30 -start_number $A -i frames/%05d.jpg -frames:v $((B-A)) -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 out/part_$(printf %02d $k).mp4
    rm -f frames/*.jpg
  fi
  echo "chunk $k done ($B/$TOTAL)"; k=$((k+1))
done
ls out/part_*.mp4 | sed 's/^out\///;s/^/file /' > out/list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i out/list.txt -c copy out/video.mp4
ffmpeg -y -loglevel error -i mix.wav -af "acompressor=threshold=-18dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-3:LRA=8,alimiter=limit=0.6:level=false:attack=0.5:release=40,aresample=48000" -c:a aac -b:a 256k out/audio.m4a
ffmpeg -y -loglevel error -i out/video.mp4 -i out/audio.m4a -c copy -shortest -movflags +faststart out/the-descent-4K.mp4
echo ALL DONE
