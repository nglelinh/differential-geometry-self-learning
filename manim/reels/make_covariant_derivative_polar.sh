#!/bin/bash
# Ghép 8 phần (đã dựng -qh --frame_rate 30, mỗi phần một media_dir) thành reel im lặng < 25 MB.
#   MEDIA=~/tmp/dg13 ./make_covariant_derivative_polar.sh
set -e
cd "$(dirname "$0")"
MEDIA=${MEDIA:-$HOME/tmp/dg13}
OUT=../../public/videos/reels/covariant-derivative-polar.mp4
LIST=$(mktemp)
for k in 1 2 3 4 5 6 7 8; do
  f=$(find "$MEDIA/hq_p$k" -name "Part$k.mp4" | head -1)
  echo "file '$f'" >> "$LIST"
done
ffmpeg -v error -y -f concat -safe 0 -i "$LIST" -an -c:v libx264 -preset slow -crf 24 -pix_fmt yuv420p -movflags +faststart "$OUT"
rm -f "$LIST"
ffprobe -v error -show_entries format=duration,size -of compact "$OUT"
