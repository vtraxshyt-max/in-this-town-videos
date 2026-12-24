import subprocess,numpy as np,soundfile as sf,json,re
sr=48000;T=json.load(open('timing.json'));W=[w for c in T['ch'] for w in c['w']];D=69.2;N=int(D*sr)
def ld(n,af='anull'):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',n,'-af',af,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').astype('f8')
def rm(x):
    w=int(.05*sr);c=np.cumsum(np.r_[0,x*x]);return np.sqrt((c[w:]-c[:-w]).max()/w)
v=np.zeros(N);x=ld('voice.wav')[:N];v[:len(x)]=x;VR=rm(v)
fx=np.zeros(N)
def add(x,t,db,fo=.15):
    x=x/rm(x);f=min(len(x),int(fo*sr));x[-f:]*=np.linspace(1,0,f);p=int(t*sr);m=min(len(x),N-p);fx[p:p+m]+=x[:m]*VR*10**(db/20)
def put(n,t,db,mx=9,fo=.15):
    x=ld(f'snd/{n}.mp3');e=np.abs(x);add(x[max(0,int(np.argmax(e>e.max()*.08))-200):][:int(mx*sr)].copy(),t,db,fo)
def crowd(t,L,db):
    for i in range(7):
        x=ld(f'snd/hus{i}.mp3');e=np.abs(x)>np.abs(x).max()*.06;x=x[np.argmax(e):len(x)-np.argmax(e[::-1])];k=min(2.,max(.5,len(x)/sr/L));open('c.raw','wb').write(x.astype('f4').tobytes())
        y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','c.raw','-af',f'atempo={k}','-f','f32le','-'],capture_output=True).stdout,'f4').astype('f8');add(y,t+.012*(i%4),db-(i%3)*1.5,.04)
for a in[('birds',0,-21,2.4,.4),('poof',.78,-9),('poof',1.05,-13),('whoosh',2.15,-15,.6),('bark',2.72,-9,.5),('swordup',3.1,-12,.4),('thunk',3.42,-8),('eyes',4.05,-16,.6),('swish',5.3,-9,1),('growl',5.75,-14,.8),
 ('throw',6.8,-8),('thunk',6.97,-9),('flash',7.0,-7),('throw',7.06,-10),('flash',7.24,-8),('flash',7.44,-10),('throw',7.72,-6),('thunk',7.9,-8),('flash',7.94,-3),('birds',8.9,-22,2.3,.4),('cricket',9.0,-15,1.2),
 ('forest',11.36,-15,3.7,.5),('forest',14.1,-18,2.4,.4),('drone',15.1,-13,1.3,.3),('swish',16.95,-7,1),('landing',17.3,-7,.6),('swordup',17.75,-8,.6),('drone',18.2,-16,.8),('poof',19.38,-4),('boom',19.88,-12,.6),('charge',21.3,-13,.6),('run',21.9,-10,.9),('yelp',22.0,-10),
 ('shoes',22.95,-8,.25),('wind',22.9,-17,1.4,.4),('charge',24.3,-11,1.6,.3),('flash',26.02,-4),('stamp',27.55,-1),('boom',27.56,-9,.5),('siren',27.68,-11,3.6,.6),('gate',28.7,-2,1),('siren',31.3,-24,.9,.4),
 ('drone',32.12,-14,1.2),('swordup',32.3,-11,.6),('boom',34.36,-12,.6),('swish',36.25,-7,1),('bark',36.75,-14,.5),('war',37.3,-6,1.6,.3),('clash',38.1,-3,.7),('swords',38.15,-7,1.0),('swords',39.1,-15,3.9,.3),
 ('bark',42.05,-6,.9),('yelp',42.62,-6),('fall',43.5,-12,.7),('giant',44.2,-1,1.3),('growl',44.75,-13,1.1),('throw',46.5,-3),('throw',47.2,-11),('throw',47.9,-8),('sad',48.12,-8),('evil',48.52,-4,.9),('thunk',48.6,-12),('swordup',50.4,-13,.7),
 ('flash',51.9,-1),('big',52.4,2,1.4,.5),('run',53.0,-14,1),('forest',54.6,-20,3.4,.5),('snack',58.5,-10,.4),('rewind',59.6,-12,.35),('bell',59.75,-13),('war',59.85,-17,1.1),('cricket',61.4,-11,1.2)]:put(*a)
for k in range(6):put('throw',39.2+k*.18,-9)
for k in range(3):put('slap',40.62+k*.36,-3)
put('poof',68.05,-3);put('cricket',68.3,-9,.8)
# original song: soft beat under the story (ducked by the voice), hook out loud at the end
SO=62.3;b=ld('snd/bed.mp3')[:int(SO*sr)];b=b/rm(b)*VR*10**(-15/20);w=int(.12*sr);env=np.convolve(np.abs(v[:len(b)]),np.ones(w)/w,'same');b*=1-.45*np.clip(env/(VR*.35),0,1)
for a0,a1,g in((14.0,16.9,.25),(18.98,19.8,.1),(22.8,24.2,.3),(54.6,59.7,.45),(61.2,62.3,.0)):
    i,j=int(a0*sr),min(len(b),int(a1*sr));r=int(.12*sr);e=np.ones(max(0,j-i))*g
    if len(e)>2*r:e[:r]=np.linspace(1,g,r);e[-r:]=np.linspace(g,1 if g else 0,r);b[i:j]*=e
b[:2400]*=np.linspace(0,1,2400);fx[:len(b)]+=b
h=ld('snd/hookA.mp3')[int(1.52*sr):][:int(5.75*sr)].copy();h=h/rm(h)*VR*10**(2/20);h[-4000:]*=np.linspace(1,0,4000);p=int(SO*sr);fx[p:p+len(h)]+=h
z=v+fx;sf.write('raw_song.wav',np.stack([z,z],1)/max(1,np.abs(z).max()/.98),sr)
e=subprocess.run('ffmpeg -hide_banner -i raw_song.wav -af ebur128 -f null - 2>&1',shell=True,capture_output=True,text=True).stdout;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
subprocess.run(['ffmpeg','-v','error','-y','-i','raw_song.wav','-af',f'volume={-14-L}dB,aresample=192000,alimiter=limit=.84:level=0:attack=3:release=60,aresample=48000','mix_song.wav'],check=True);print('dur',D,'before',L)
