cd /home/claude/orig
for l in zh en; do
[ $l = zh ] && o="out/死人围了一夜-中文版.mp4" || o="out/One Night - English.mp4"
ffmpeg -y -loglevel error -i tudo.mp4 -framerate 30 -start_number 1878 -i x/hsr/_obra/final/s16/q%04d.jpg -i mix/final_$l.wav -filter_complex "[1:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setpts=PTS-STARTPTS+1878/30/TB[k];[0:v][k]overlay=eof_action=pass:enable='between(n,1878,1946)',ass=leg_$l.ass[v]" -map "[v]" -map 2:a -c:v libx264 -preset veryfast -crf 21 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -movflags +faststart -t 306.767 "$o"; echo "$o ok"; done
