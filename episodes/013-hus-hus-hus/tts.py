"""ElevenLabs Adam. python tts11.py story.txt -> voice.wav + timing.json (word times come from the voice itself)."""
import json,sys,base64,subprocess,os
VOICE='bfGb7JTLUnZebZRiFYyq'
ch=[]
for c in open(sys.argv[1]).read().strip().split('|'):
    col=''
    if c[0]=='#': col=c[1];c=c[2:]
    ch.append((col,c.split()))
text=' '.join(w for _,ws in ch for w in ws)
if not os.path.exists('tts.json') or json.load(open('tts.json')).get('text')!=text:
    json.dump(dict(text=text,model_id='eleven_v4'),open('req.json','w'))
    r=subprocess.run(['curl','-s','-X','POST',f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128','-H','content-type: application/json','--data-binary','@req.json'],capture_output=True)
    d=json.loads(r.stdout)
    if 'audio_base64' not in d: sys.exit(str(d)[:600])
    d['text']=text;json.dump(d,open('tts.json','w'))
d=json.load(open('tts.json'));open('v.mp3','wb').write(base64.b64decode(d['audio_base64']))
subprocess.run('ffmpeg -v error -y -i v.mp3 -af atempo=1.3 -ar 48000 -ac 1 voice.wav',shell=True,check=True)
a=d['alignment'];cs=a['characters'];assert ''.join(cs)==text,'alignment text differs'
i=0;out=[]
for col,ws in ch:
    o=[]
    for w in ws:
        if w[0]=='[':i+=len(w)+1;continue
        o.append([w,round(a['character_start_times_seconds'][i]/1.3,2),round(a['character_end_times_seconds'][i+len(w)-1]/1.3,2)]);i+=len(w)+1
    out.append(dict(c=col,w=o))
dur=float(subprocess.run('ffprobe -v error -show_entries format=duration -of csv=p=0 voice.wav',shell=True,capture_output=True,text=True).stdout)
json.dump(dict(cuts=[],ch=out,end=dur),open('timing.json','w'))
print(dur);print(' '.join(f'{w}@{s}' for c in out for w,s,e in c['w']))
