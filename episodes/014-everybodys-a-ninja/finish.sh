while pgrep -f "bash full.sh" >/dev/null; do sleep 3; done
mkdir -p oldframes; for i in $(seq 0 70) $(seq 1829 1878); do f=$(printf 'f%05d.jpg' $i); [ -f full/$f ] && mv full/$f oldframes/; done
for i in 0 1 2 3; do node render.cjs full 1080 range $i 4 > rg$i.log 2>&1 & done; wait; cat rg?.log; ls full/*.jpg | wc -l
ffmpeg -v error -y -framerate 30 -i full/f%05d.jpg -i mix.wav -c:v libx264 -crf 20 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart everybodys-a-ninja.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of csv=p=0 everybodys-a-ninja.mp4; ls -la everybodys-a-ninja.mp4
ffmpeg -v error -i everybodys-a-ninja.mp4 -f null - && echo decodes
ffmpeg -v error -y -i everybodys-a-ninja.mp4 -vf "fps=1.1,scale=160:-1,tile=13x6" -frames:v 1 final.jpg
