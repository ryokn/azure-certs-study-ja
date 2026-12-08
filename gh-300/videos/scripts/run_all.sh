#!/bin/bash
# Idempotent sequential renderer: skips episodes whose MP4 already exists (and is valid).
cd /workspace/gh300-video
mkdir -p out
for n in 01 02 03 04 05 06 07 08 09; do
  o=/workspace/gh300-video/out/ep$n.mp4
  if [ -s $o ] && ffprobe -v error -show_entries format=duration -of csv=p=0 $o >/dev/null 2>&1; then echo "[skip] ep$n"; continue; fi
  echo "[start] ep$n $(date +%T)"
  python3 scripts/render.py scripts/ep$n.md ${o%.mp4}.tmp.mp4 --work /workspace/gh300-video/work/ep$n > work/ep$n.log 2>&1 && mv ${o%.mp4}.tmp.mp4 $o && echo "[done] ep$n $(date +%T)" || echo "[FAIL] ep$n"
done
echo ALLDONE
