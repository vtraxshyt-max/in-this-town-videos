for i in 0 1 2 3; do node render.cjs full2 1080 range $i 4 > rf$i.log 2>&1 & done; wait
cat rf?.log; ls full2/*.jpg | wc -l
ffmpeg -v error -y -framerate 30 -i full2/f%05d.jpg -i mix.wav -c:v libx264 -crf 20 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart hus-hus-hus-v2.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of csv=p=0 hus-hus-hus-v2.mp4; ls -la hus-hus-hus-v2.mp4
ffmpeg -v error -y -i hus-hus-hus-v2.mp4 -vf "fps=1.1,scale=160:-1,tile=12x6" -frames:v 1 final2.jpg
