cd /home/claude/video
for x in "ig ProtoIG" "yt ProtoYT" "tt ProtoTT"; do set -- $x
 for n in 1 2; do [ -f tmp_$1.ok ] && break; npx remotion render bd_$1 $2 tmp_$1.mp4 --muted --browser-executable=/usr/bin/google-chrome --crf=18 --concurrency=1 --timeout=180000 > rend_$1.log 2>&1 && touch tmp_$1.ok; done; date >> rend.log; echo "$1 $(ls -la tmp_$1.mp4 2>/dev/null)" >> rend.log; done
