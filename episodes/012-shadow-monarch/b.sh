cat h.js _body.js tl.js > main.js; rm -rf st; for i in 0 1 2 3; do timeout 110 node render.cjs st 405 shots $i 4 > st$i.log 2>&1 & done; wait; cat st?.log
ffmpeg -v error -y -pattern_type glob -i 'st/s*.jpg' -vf "scale=300:-1,tile=6x4" -frames:v 1 sheet.jpg
