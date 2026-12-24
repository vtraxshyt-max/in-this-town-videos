cat h.js _body.js tl.js tldbg.js > maind.js; node hair.cjs && ffmpeg -v error -y -i hr%d.jpg -vf "crop=1400:620:0:900,tile=2x3:padding=4" -frames:v 1 hair.jpg
