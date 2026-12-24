import subprocess,numpy as np,soundfile as sf,json,re
sr=48000;T=json.load(open('timing.json'));W=[w for c in T['ch'] for w in c['w']];D=round((W[-1][2]+1.5)*30)/30;N=int(D*sr)
def ld(n,af='anull'):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',n,'-af',af,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').astype('f8')
def rm(x):
    w=int(.05*sr);c=np.cumsum(np.r_[0,x*x]);return np.sqrt((c[w:]-c[:-w]).max()/w)
v=np.zeros(N);x=ld('voice.wav')[:N];v[:len(x)]=x;VR=rm(v)
# whisper in his head: lift + echo
for a,b in((38.75,39.68),(41.62,43.12)):
    i,j=int(a*sr),int(b*sr);s=v[i:j].copy();s*=.8*VR/rm(s);v[i:j]=s
    for k,g in((.13,.5),(.26,.34),(.41,.22),(.58,.12)):
        p=i+int(k*sr);v[p:p+len(s)]+=s[:N-p]*g
fx=np.zeros(N)
def add(x,t,db,fo=.15):
    x=x/rm(x);f=min(len(x),int(fo*sr));x[-f:]*=np.linspace(1,0,f);p=int(t*sr);m=min(len(x),N-p);fx[p:p+m]+=x[:m]*VR*10**(db/20)
def put(n,t,db,mx=9,fo=.15):
    x=ld(f'snd/{n}.mp3');e=np.abs(x);add(x[max(0,int(np.argmax(e>e.max()*.08))-200):][:int(mx*sr)].copy(),t,db,fo)
def crowd(t,L,db):
    for i in range(7):
        x=ld(f'snd/hus{i}.mp3');e=np.abs(x)>np.abs(x).max()*.06;x=x[np.argmax(e):len(x)-np.argmax(e[::-1])];k=min(2.,max(.5,len(x)/sr/L));open('c.raw','wb').write(x.astype('f4').tobytes())
        y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','c.raw','-af',f'atempo={k}','-f','f32le','-'],capture_output=True).stdout,'f4').astype('f8');add(y,t+.012*(i%4),db-(i%3)*1.5,.04)
put('birds',0,-20,3,.4);crowd(4.0,.95,-15);crowd(5.12,.85,-12)
B=[17.66,21.97,26.58,35.69,57.17]
for a in[('birds',5.9,-22,1),('wheels',13.0,-9,1.4),('crash',13.25,-9,.7),('bell',14.46,-13),('whoosh',18.05,-12,1),('twinkle',18.78,-9,.5),('bell',19.0,-16),('whoosh',22.35,-12,1),('twinkle',23.02,-9,.5),('whoosh',27.1,-16,1.1),('eyes',30.1,-13),('reload',31.6,-9,1.2),('whoosh',35.9,-15,.6),('ringing',37.3,-15,.6),('ringing',38.7,-20,1),('boom',40.95,-14,.6),('rewind',43.75,-12,.4),('boom',44.86,-9),('tumble',46.35,-12,2.5,.5),('tumble',48.9,-17,1.8,.5),('pencil',50.7,-9,.3),('pencil',50.98,-9,.3),('pencil',51.24,-9,.3),('pencil',51.5,-9,.3),('stamp',51.95,-8),('fuse',55.75,-13,1.3),('whoosh',57.5,-9,1.1),('landing',58.6,-3,1.1),('birds',59.5,-20,3,.4)]:put(*a)
for t in B:put('cannon',t,-2,1.5,.5);
for t in B[:3]:put('wallbreak',t+.12,-8,.8,.3)
for i in range(6):put('cannon',28.2+i*.33,-10,.4,.1)
crowd(60.3,1.0,-3)
z=v+fx;sf.write('raw.wav',np.stack([z,z],1)/max(1,np.abs(z).max()/.98),sr)
e=subprocess.run('ffmpeg -hide_banner -i raw.wav -af ebur128 -f null - 2>&1',shell=True,capture_output=True,text=True).stdout;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',f'volume={-14-L}dB,aresample=192000,alimiter=limit=.84:level=0:attack=3:release=60,aresample=48000','mix.wav'],check=True);print('dur',D,'before',L)
