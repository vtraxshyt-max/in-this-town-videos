import json as _j
_W=[w for c in _j.load(open('timing.json'))['ch'] for w in c['w']]
DUR=round((_W[-1][2]+1.25)*30)/30
import subprocess,re as _r,numpy as np,soundfile as sf,json,re
sr=48000;D=DUR;N=int(D*sr);T=json.load(open('timing.json'));W=[w for c in T['ch'] for w in c['w']]
def ld(n):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',n,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').astype('f8')
def rm(x):
    w=int(.05*sr);c=np.cumsum(np.r_[0,x*x]);return np.sqrt((c[w:]-c[:-w]).max()/w)
v=np.zeros(N);x=ld('voice.wav')[:N];v[:len(x)]=x;VR=rm(v);fx=np.zeros(N)
def put(n,t,db,mx=9,fo=.15):
    x=ld(f'snd/{n}.mp3');e=np.abs(x);x=x[max(0,int(np.argmax(e>e.max()*.08))-200):][:int(mx*sr)];x=x/rm(x);f=min(len(x),int(fo*sr));x[-f:]*=np.linspace(1,0,f);p=int(t*sr);m=min(len(x),N-p);fx[p:p+m]+=x[:m]*VR*10**(db/20)
put('portal',0,-15,1.2,.4);put('eyes',1.22,-9);put('army',1.8,-9,1.6,.4);put('boom',2.0,-9);put('rewind',3.18,-10,.45);put('snack',3.64,-12,.5);put('bonk',4.95,-5);put('crash',5.36,-14,.7);put('stamp',6.48,-4);put('portal',9.76,-9,1.4,.4);put('eyes',10.1,-16);put('eyes',10.42,-16);put('crash',11.36,-8,1);put('crash2',11.68,-8,.9);put('bonk',12.06,-10);put('leap',13.12,-9,.7);put('snack',14.95,-9,.9)

for a in [('lock',15.95,-7,1.6),('run',17.2,-9,1.1,.3),('snack',18.7,-8,.6),('growl',19.95,-7,1.2,.4),('slam',20.86,-3,.8,.3),('ui',22.4,-7),('ui',23.5,-10),('rewind',25.05,-13,.4),('alert',26.8,-8),('alert',30.25,-5),('fall',30.77,-8,1.2),('cent',32.0,-7,1.4,.3),('pump',33.4,-7,1.1),('ui',34.3,-10),('flick',34.9,-5,.75),('tick',35.7,-12,1.1),('snack',37.0,-20,.4),('clash',41.8,-5,1.2),('growl',41.22,-14,.8),('boom',43.12,-10),('knight',44.95,-6,1.2,.4),('eyes',45.3,-9),('rise',46.3,-9,.75,.08),('boom',47.06,-4),('rise',48.05,-8,1.6,.4),('kneel',49.72,-5,.8),('clash',50.75,-6,.9),('army',51.6,-7,.9),('army',52.45,-7,.7),('charge',53.05,-7,1.1,.3),('calc',54.15,-8,1.3),('whisper',55.6,-13,1.5),('redgate',59.4,-6,2,.6),('leap',62.42,-8,.8),('shoes',63.5,-5,1.2),('walk',64.85,-13,1.4) if 0 else ('eyes',66.5,-14),('army',67.1,-8,1.1),('drone',68.3,-13,3.6,.8),('eyes',71.5,-8),('boom',72.72,-3),('force',73.95,-4,1.1),('rewind',76.0,-14,.4),('rise',77.75,-10,1.2,.3),('tick',78.97,-14,.8),('boom',83.8,-7),('boom',85.8,-7),('swordup',87.3,-7,1.4),('eyes',89.5,-8),('whisper',90.35,-14,1.7),('eyes',92.5,-15),('army',93.5,-8,1.3),('charge',97.1,-14,1.15,.3),('crash',98.38,-6,1),('dust',98.6,-13,1.2,.4),('crown',99.5,-7,1.3),('throne',101.1,-6,1.2),('portal',102.3,-15,1,.3),('lock',103.75,-7,1),('ui',107.6,-7),('ui',108.85,-7)]:
    if a[1]<D-.3:put(*a)
wd=ld('snd/wind.mp3');wd=np.tile(wd,12)[:N];s=int(3.25*sr);g=np.zeros(N);g[s:]=1;fx+=wd/np.sqrt((wd**2).mean())*VR*10**(-32/20)*g*(np.arange(N)<15.2*sr)
m=ld('snd/song.mp3');i=int(np.argmax(np.abs(m)>.02));m=np.r_[m[i:],np.zeros(N)][:N].copy();m*=np.sqrt((v**2).mean())/np.sqrt((m**2).mean())*10**(-14/20);m[-int(.6*sr):]*=np.linspace(1,0,int(.6*sr))
z=v+fx+m;sf.write('raw.wav',np.stack([z,z],1)/max(1,np.abs(z).max()/.98),sr)
e=subprocess.run('ffmpeg -hide_banner -i raw.wav -af ebur128 -f null - 2>&1',shell=True,capture_output=True,text=True).stdout;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',f'volume={-14-L}dB,aresample=192000,alimiter=limit=.84:level=0:attack=3:release=60,aresample=48000','mix.wav'],check=True)
subprocess.run('ffmpeg -v error -y -i mix.wav -ac 1 -ar 16000 ../s16.wav',shell=True,check=True);print('lufs before',L)
