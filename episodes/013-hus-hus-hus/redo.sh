while pgrep -f "bash full2.sh" >/dev/null; do sleep 3; done
ls full2/*.jpg | wc -l
python3 - <<'P'
import re,os
CU=eval(re.search(r'const CU=(\[\[.*?\]\]);',open('_body.js').read()).group(1))+[[12.75,14.4]]
n=0
for i in range(1884):
    t=i/30
    if any(a-.05<=t<=b+.05 for a,b in CU):
        f=f'full2/f{i:05d}.jpg'
        if os.path.exists(f):os.remove(f);n+=1
print('redo',n)
P
bash full2.sh
