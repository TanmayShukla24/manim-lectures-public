#!/usr/bin/env bash
# usage: tools/run_render.sh SERIES SCRIPT CLASS NAME "TITLE" [CHUNKS] [QUALITY]
# SERIES: phy552 | dsa | ml
# example: tools/run_render.sh phy552 lec5.py Lecture5 lecture5 "PHY552 Lecture 5: The electric multipole expansion" 6 -qm
set -euo pipefail
SERIES=$1; SCRIPT=$2; CLS=$3; NAME=$4; TITLE=$5; CHUNKS=${6:-8}; Q=${7:--qm}
# RULE: always ask Tanmay "public or private?" before making a video or series, then set VISIBILITY.
VISIBILITY=${VISIBILITY:?set VISIBILITY=public or VISIBILITY=private (ask Tanmay first)}
case "$VISIBILITY" in
  public)  DEFAULT_REPO=TanmayShukla24/manim-lectures-public;;
  private) DEFAULT_REPO=TanmayShukla24/manim-lectures;;
  *) echo "VISIBILITY must be public or private"; exit 1;;
esac
REPO=${REPO:-$DEFAULT_REPO}
BASE=${VIDEO_ROOT:-/mnt/d/video lects}
case "$SERIES" in
  phy552) DEST="$BASE/PHY552";;
  dsa)    DEST="$BASE/DSA";;
  ml)     DEST="$BASE/AI_ML";;
  *) echo "unknown series $SERIES"; exit 1;;
esac
mkdir -p "$DEST"
gh auth status >/dev/null
gh workflow run render.yml -R "$REPO" -f script="$SCRIPT" -f cls="$CLS" -f name="$NAME" -f title="$TITLE" -f chunks="$CHUNKS" -f quality="$Q"
sleep 8
RUN=$(gh run list -R "$REPO" --workflow render.yml --limit 1 --json databaseId -q '.[0].databaseId')
echo "run id $RUN"
gh run watch "$RUN" -R "$REPO" --exit-status --interval 60
TMP=$(mktemp -d)
gh run download "$RUN" -R "$REPO" -n "$NAME" -D "$TMP"
cp -n "$TMP/$NAME.mkv" "$DEST/$NAME.mkv"
cp "$TMP/$NAME.srt" "$DEST/$NAME.srt.bak" 2>/dev/null || true
rm -rf "$TMP"
echo "saved: $DEST/$NAME.mkv"
