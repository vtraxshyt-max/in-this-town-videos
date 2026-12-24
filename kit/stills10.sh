cd /home/user/in-this-town-videos/work; rm -rf s10; mkdir s10; cd ep10; for i in 0 1 2 3; do timeout 115 node render.cjs ../s10 405 ${1:-shots} $i 4 & done; wait; cd ../s10
L=($(ls *.jpg)); echo ${#L[@]}; n=0; for k in a b c d e f; do [ $n -lt ${#L[@]} ] && montage -label '%t' ${L[@]:$n:28} -tile 10x -geometry 225x400+2+2 $k.png & n=$((n+28)); done; wait
