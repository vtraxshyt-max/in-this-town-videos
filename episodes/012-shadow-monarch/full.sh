for i in 0 1 2 3; do node render.cjs full 1080 range $i 4 > rf$i.log 2>&1 & done; wait
cat rf?.log; ls full/*.jpg | wc -l
ffmpeg -v error -y -framerate 30 -i full/f%05d.jpg -i mix.wav -c:v libx264 -crf 20 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart shadow-monarch-full.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of csv=p=0 shadow-monarch-full.mp4; ls -la shadow-monarch-full.mp4
