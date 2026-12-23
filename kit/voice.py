import json,subprocess,glob
src=glob.glob('/root/.claude/uploads/*/a408141a*.mp3')[0]
cuts=[(0,1.90),(13.40,14.65),(25.55,26.75),(34.75,36.65),(52.55,53.70),(55.95,56.77),(58.2,59.35),(61.8,63.6),(81.3,82.25),(86.1,86.85)]
end=88.5
keep=[];p=0
for a,b in cuts:
    if a>p: keep.append((p,a))
    p=b
keep.append((p,end))
fc=''.join(f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st={b-a-0.015:.3f}:d=0.015[k{i}];' for i,(a,b) in enumerate(keep))
fc+=''.join(f'[k{i}]' for i in range(len(keep)))+f'concat=n={len(keep)}:v=0:a=1[o]'
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',fc,'-map','[o]','-ar','48000','voice.wav'],check=True)
def E(t): return t-sum(min(max(t-a,0),b-a) for a,b in cuts)
raw=[w for w in json.load(open('words_raw.json')) if not any(a<=w[1]<b-0.05 for a,b in cuts)]
script="""In this town,|nobody owns|clothes.|Everybody has|group clothes.|Me and my|friends?|We have group|Rick Owens.|Four guys,|one pair|of boots.|We take turns|having feet.|Even my family|does it.|My grandma,|my mom,|and my dad|have group|Balenciaga.|Grandma wears|the giant sneakers|to church.|The pastor has|asked her to|stop squeaking.|The mailman|has group Gucci|with his dog.|The dog wears|it better.|There's only|one rule:|never miss|your turn|to give it back.|But on Friday,|I had a date.|So I kept the|Rick Owens|one extra night.|Big mistake.|At 8:01,|sirens.|At 8:02,|helicopters.|At 8:03,|my three friends|kicked down|the restaurant door|in matching|bath towels.|#f"It was my turn|#fTUESDAY, bro!"|#m"It's only|#mFriday!"|#f"I've been in|#fthis towel since|#fTUESDAY!"|I ran.|But those boots|weigh forty|pounds each,|so I made it|about six feet.|Then a huge|shadow landed|in front of me.|Giant sneakers.|Tiny sunglasses.|Grandma.|She looked|at my date.|She looked|at me.|Then she pointed|at my date's|jacket.|#g"That's group|#gBalenciaga."|My date|went pale.|#d"...Hi,|#dGrandma.\""""
ch=[];i=0
for c in script.split('|'):
    col='';
    if c[0]=='#': col=c[1];c=c[2:]
    ws=c.split();ch.append(dict(c=col,w=[[w,round(E(raw[i+k][1]),2)] for k,w in enumerate(ws)]));
    print(ws,[r[0] for r in raw[i:i+len(ws)]]) if [x.strip('".,:!?').lower() for x in ws]!=[r[0].strip('".,:!?').lower() for r in raw[i:i+len(ws)]] else 0
    i+=len(ws)
print(len(raw),i,E(end))
json.dump(dict(cuts=cuts,ch=ch,end=E(end)),open('r3/timing.json','w'))
