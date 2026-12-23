i=0; ls $1/*.jpg | split -l 20 - $1/list_; for l in $1/list_*; do montage -label '%t' $(cat $l) -tile 10x -geometry 200x356+2+2 $1/sheet$i.png; i=$((i+1)); done; rm $1/list_*; ls $1/sheet*
