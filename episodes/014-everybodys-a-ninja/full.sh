for i in 0 1 2 3; do node render.cjs full 1080 range $i 4 > rf$i.log 2>&1 & done; wait
cat rf?.log; ls full/*.jpg | wc -l
