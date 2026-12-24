# narration + dark yells + sound effects. NO MUSIC (the owner adds their own song)
import json,subprocess,numpy as np,soundfile as sf
sr=48000;T=json.load(open('timing.json'));W=[(w[0],w[1],w[2]) for c in T['ch'] for w in c['w']]
D=round((W[-1][2]+1.15)*30)/30;N=int(D*sr)
def at(p,off=0):
    q=p.split()
    for i in range(len(W)):
        if [w[0].strip('".,!?').lower() for w in W[i:i+len(q)]]==[x.lower() for x in q]:return W[i+off][1]
    raise SystemExit('missing '+p)
def ld(n):
    b=subprocess.run(['ffmpeg','-v','error','-i',n,'-ac','1','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,'f4').astype('f8')
def pad(x):y=np.zeros(N);m=min(N,len(x));y[:m]=x[:m];return y
v=pad(ld('voice.wav'))+pad(ld('tail.wav'));fx=np.zeros(N);S={}
# keep the yells big but not painful next to the narration
yg=np.zeros(N)
for a,b,d in[(24.4,25.2,-2),(26.0,26.9,-2),(31.2,32.3,-3),(33.85,34.7,-3.5),(36.33,41.3,-6)]:yg[int(a*sr):int(b*sr)]=d
_k=int(.06*sr);v*=10**(np.convolve(yg,np.ones(_k)/_k,'same')/20)
def rmsmax(x):
    w=int(.05*sr);c=np.cumsum(np.r_[0,x*x]);return np.sqrt((c[w:]-c[:-w]).max()/w)
def put(n,t,db,mx=9,peak=False,fo=.12):
    if n not in S:
        x=ld(f'snd/{n}.mp3');e=np.abs(x);i=int(np.argmax(e>e.max()*.08));x=x[max(0,i-int(.005*sr)):];S[n]=(x/rmsmax(x),int(np.argmax(np.abs(x))))
    x,pk=S[n];x=x[:int(mx*sr)].copy();f=min(len(x),int(fo*sr));x[-f:]*=np.linspace(1,0,f)
    p=int(t*sr)-(pk if peak else 0)
    if p<0:x=x[-p:];p=0
    m=min(len(x),N-p);fx[p:p+m]+=x[:m]*VR*10**(db/20)
VR=rmsmax(v[:int(20*sr)])           # loudest syllable of plain narration = 0 dB
sh=json.load(open('shots.json'))
# rain bed only while the picture shows the rainy night city
rain=ld('snd/rain.mp3');rain=rain/np.sqrt((rain**2).mean());L=len(rain);xf=int(1.0*sr);loop=np.zeros(N+L);step=L-xf;env=np.ones(L);env[:xf]=np.sqrt(np.linspace(0,1,xf));env[-xf:]=np.sqrt(np.linspace(1,0,xf))
for p in range(0,N,step):loop[p:p+L]+=rain*env
g=np.zeros(N)
for a,b in[(0,at('It started')),(at('I found it'),at('Page one was')),(at('Robbers'),at('They built')),(at('A guy chewed'),at('A guy said')),(at('Then a detective'),at("I couldn't delete"))]:g[int(a*sr):int(b*sr)]=1
k=int(.12*sr);g=np.convolve(g,np.ones(k)/k,'same');fx+=loop[:N]*g*VR*10**(-25/20)
put('thunder',.0,-15,3.5,fo=1.5)
put('boom',at('started with a notebook',3),-7,peak=True);put('page',at('page one was'),-13);put('page',at('page two'),-13)
put('scratch',at('write a name'),-15,.9);put('scratch',at('and the whole'),-15,.8);put('suck',at('forgets them'),-10,1.2)
put('suck',at('was gone',1),-9,1.2);put('boom',at('with a magic'),-12,1.6,peak=True)
Y=T['yells'];
for i in range(8):
    t=[s for s in sh if Y[i]+.05<s<Y[i]+1.6][0] if i<7 else Y[i]+.1
    put('slash',t+.04,-6,.8);put('scratch',Y[i]-.02,-12,min(.35,t-Y[i]+.02),fo=.05)
    if i in(0,1,2,3,7):put('boom',Y[i]+.05,-10 if i<7 else -5,1.4,peak=True,fo=.6)
put('clap',at('guy clapped',1),-11,1.4);put('bell',at('then a detective'),-10,3,fo=1);put('thunder',at('fox mask'),-14,2.2,fo=.8)
put('scratch',at("couldn't delete"),-15,.8);put('slam',at('i had planned'),-13,.8);put('crunch',at('dramatically')+.28,-4,peak=True)
put('slam',at('i said')+.28,-5,1.5,peak=True);put('heart',at('page one',0)if 0 else 58.9,-7,2.0,fo=.4)
put('page',at('i peeled'),-9);put('boom',at('my handwriting',1),-10,2.4,peak=True,fo=1);put('crack',at('came off',1),-7,peak=True)
put('suck',at('deleted my only'),-13,1.2);put('heart',at('i ever had'),-12,2,fo=.6);put('page',at('there was one last'),-13)
put('scratch',at('to bring'),-16,1);put('scratch',at('the writer'),-16,.7);put('scratch',at('to delete himself'),-14,.7);put('boom',at('himself'),-9,2,peak=True,fo=1)
put('slow',at('i wrote my'),-9,1.8,fo=.4);put('suck',at('everybody came'),-10,1.2);put('clap',at('he clapped',1),-10,1.4)
put('suck',at('a stranger'),-15,1.2);put('page',at('there was one name'),-12);put('boom',at('last page',1),-11,2,peak=True,fo=1);put('boom',at("who's this",1)+.32,-5,2.2,peak=True,fo=.8)
a,b=int(41.02*sr),int(41.46*sr);fx[a:b]*=0
fx[-int(.25*sr):]*=np.linspace(1,0,int(.25*sr))
def db(x):return 20*np.log10(np.sqrt((x**2).mean())+1e-9)
print('voice/fx rms dB',round(db(v),1),round(db(fx),1),'len',D)
for s in range(0,int(D),5):print(s,round(db(v[s*sr:(s+5)*sr]),1),round(db(fx[s*sr:(s+5)*sr]),1),end=' | ')
m=v+fx;sf.write('raw.wav',np.stack([m,m],1)/max(1,np.abs(m).max()/.98),sr)
f='loudnorm=I=-14:TP=-1.5:LRA=11';j=subprocess.run(['ffmpeg','-hide_banner','-i','raw.wav','-af',f+':print_format=json','-f','null','-'],capture_output=True,text=True).stderr;j=json.loads(j[j.rindex('{'):j.rindex('}')+1])
G=-14-float(j['input_i']);subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',f'volume={G}dB,aresample=192000,alimiter=limit=.84:level=0:attack=3:release=60,aresample=48000','mix.wav'],check=True)
print('\n',subprocess.run("ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E 'I:|Peak:'; ffmpeg -v error -y -i mix.wav -ac 1 -ar 16000 s16.wav",shell=True,capture_output=True,text=True).stdout,G)
