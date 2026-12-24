import subprocess,numpy as np,soundfile as sf,json,re
sr=48000;D=15.9;N=int(D*sr);T=json.load(open('timing.json'));W=[w for c in T['ch'] for w in c['w']]
def ld(n):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',n,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').astype('f8')
def rm(x):
    w=int(.05*sr);c=np.cumsum(np.r_[0,x*x]);return np.sqrt((c[w:]-c[:-w]).max()/w)
v=np.zeros(N);x=ld('voice.wav')[:int(15.2*sr)].copy();x[-2400:]*=np.linspace(1,0,2400);v[:len(x)]=x;VR=rm(v);fx=np.zeros(N)
def put(n,t,db,mx=9,fo=.15):
    x=ld(f'snd/{n}.mp3');e=np.abs(x);x=x[max(0,int(np.argmax(e>e.max()*.08))-200):][:int(mx*sr)];x=x/rm(x);f=min(len(x),int(fo*sr));x[-f:]*=np.linspace(1,0,f);p=int(t*sr);m=min(len(x),N-p);fx[p:p+m]+=x[:m]*VR*10**(db/20)
put('portal',0,-15,1.2,.4);put('eyes',1.22,-9);put('army',1.8,-9,1.6,.4);put('boom',2.0,-9);put('rewind',3.18,-10,.45);put('snack',3.64,-12,.5);put('bonk',4.95,-5);put('crash',5.36,-14,.7);put('stamp',6.48,-4);put('portal',9.76,-9,1.4,.4);put('eyes',10.1,-16);put('eyes',10.42,-16);put('crash',11.36,-8,1);put('crash2',11.68,-8,.9);put('bonk',12.06,-10);put('leap',13.12,-9,.7);put('snack',14.95,-9,.9)
wd=ld('snd/wind.mp3');wd=np.r_[wd,wd][:N];s=int(3.25*sr);g=np.zeros(N);g[s:]=1;fx+=wd/np.sqrt((wd**2).mean())*VR*10**(-32/20)*g
m=ld('snd/music.mp3');i=int(np.argmax(np.abs(m)>.02));m=np.r_[m[i:],np.zeros(N)][:N].copy();m*=np.sqrt((v**2).mean())/np.sqrt((m**2).mean())*10**(-14/20);m[-int(.6*sr):]*=np.linspace(1,0,int(.6*sr))
z=v+fx+m;sf.write('raw.wav',np.stack([z,z],1)/max(1,np.abs(z).max()/.98),sr)
e=subprocess.run('ffmpeg -hide_banner -i raw.wav -af ebur128 -f null - 2>&1',shell=True,capture_output=True,text=True).stdout;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',f'volume={-14-L}dB,aresample=192000,alimiter=limit=.84:level=0:attack=3:release=60,aresample=48000','mix.wav'],check=True)
subprocess.run('ffmpeg -v error -y -i mix.wav -ac 1 -ar 16000 ../s16.wav',shell=True,check=True);print('lufs before',L)
