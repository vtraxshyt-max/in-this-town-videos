import json,subprocess,re,numpy as np,soundfile as sf
sr=48000;T=json.load(open('timing.json'));C=[(' '.join(w[0] for w in c['w']),c['w']) for c in T['ch']]
D=round((C[-1][1][-1][2]+1.15)*30)/30;N=int(D*sr)
def at(s,n=0,k=0):
    h=[c for c in C if c[0].startswith(s)];return h[n][1][k][1]
def rd(f,ch=1):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4').astype('f8');return x if ch==1 else x.reshape(-1,ch)
def pad(x):y=np.zeros(N);m=min(N,len(x));y[:m]=x[:m];return y
def rm(x):w=int(.05*sr);c=np.cumsum(np.r_[0,x*x]);return np.sqrt((c[w:]-c[:-w]).max()/w)
v=pad(rd('voice.wav'));VR=rm(v);fx=np.zeros(N);S={}
def put(n,t,db,mx=9,peak=False,fo=.15):
    if n not in S:
        x=rd(f'snd/{n}.mp3');e=np.abs(x);x=x[max(0,int(np.argmax(e>e.max()*.08))-240):];S[n]=(x/rm(x),int(np.argmax(np.abs(x))))
    x,pk=S[n];x=x[:int(mx*sr)].copy();f=min(len(x),int(fo*sr));x[-f:]*=np.linspace(1,0,f);p=int(t*sr)-(min(pk,int(.4*sr)) if peak else 0)
    if p<0:x=x[-p:];p=0
    m=max(0,min(len(x),N-p));fx[p:p+m]+=x[:m]*VR*10**(db/20)
def bed(n,db,R):
    x=rd(f'snd/{n}.mp3');x=x/np.sqrt((x**2).mean());xf=sr;L=len(x);env=np.ones(L);env[:xf]=np.sqrt(np.linspace(0,1,xf));env[-xf:]=env[:xf][::-1];y=np.zeros(N+L)
    for p in range(0,N,L-xf):y[p:p+L]+=x*env
    g=np.zeros(N)
    for a,b in R:g[int(a*sr):int(b*sr)]=1
    k=int(.1*sr);return y[:N]*np.convolve(g,np.ones(k)/k,'same')*VR*10**(db/20)
fx+=bed('train',-24,[(0,D)])
put('horn',.0,-22,2.2);put('hit',at("Don't get")+.3,-15,1.2);put('run',at('I was late.')+.1,-16,.9);put('open',at('So I got on.')+.1,-15,1.1)
put('lock',at('Then the doors')+.84,-9,1.0);put('chime',at('And the speaker')-.35,-13,1.0);put('hit',at('"One of you')+1.55,-14,1.3)
put('lock',at('"Or nobody')+1.1,-19,.7);put('sting',at('Time to lock')+.55,-13,1.3)
for i in('one','two','three'):put('pop',at('Suspect '+i)+.02,-12)
put('paper',at('Reading')+.1,-15,.8);put('ding',at('Upside')+.7,-14);put('ghost',at('No shadow.')+.45,-14,1.1);put('ding',at('Honestly')+.95,-11)
for i in range(3):put('pop',at('We voted.')+.35+i*.14,-13,.4)
for i in range(5):put('pop',at('Newspaper guy got')+.15+i*.26,-17,.25)
put('open',at('The doors opened.')+.02,-13,1.0);put('run',at('and ran.')+.35,-10,.9)
for i in range(3):put('pop',at('We voted again.')+.25+i*.12,-16,.3)
put('pop',at('voted for')+.55,-13);put('pop',at('Twice.')+.3,-11);put('run',at('in three')+.55,-13,.9);put('heart',at('She was shaking')+.2,-13,1.0)
put('ding',at("I'll protect")+1.0,-14);put('hit',at('"You heard')+.75,-12,1.0);put('horns',at('Horns.')+.05,-11,.6);put('sting',at('Three eyes.')+.35,-13,.9)
put('ghost',at('The lady was')+.85,-13,1.0);put('hit',at('And one')+.5,-10,1.2);put('sting',at('They were locked')+1.0,-13,1.3)
put('slide',at('She slid')+.25,-11);put('open',at('The doors opened.',1)+.02,-13,.9);put('run',at('She ran.')+.3,-10,.9);put('horn',at('So now')+.2,-19,2)
put('munch',at('Free snacks')+.35,-10);put('lock',at('The doors locked.')+.4,-10,.8);put('chime',at('And the speaker',1)-.3,-14,.9);put('hit',at('And I smiled')+.5,-9,1.6)
lo=lambda x:(sf.write('/tmp/l.wav',x,sr,subtype='FLOAT'),float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/l.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1]))[1]
s=rd('em/song.mp3',2);db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('song',len(s)/sr,[db(s[i*sr:(i+6)*sr]) for i in range(0,int(len(s)/sr)-5,6)])
i0=int(np.argmax(np.abs(s).max(1)>.02));s=s[i0:i0+N];assert len(s)==N;f=int(.5*sr);s=s.copy();s[-f:]*=np.linspace(1,0,f)[:,None]
s*=10**((lo(v)-16-lo(s))/20)          # one constant level, 14 dB under the voice
m=(v+fx)[:,None]+s;print('voice',db(v),'fx',db(fx),'music',db(s),'len',D)
G=-14-lo(m);sf.write('raw.wav',m*10**(G/20),sr,subtype='FLOAT')
subprocess.run('ffmpeg -v error -y -i raw.wav -af aresample=192000,alimiter=limit=.84:level=0:attack=3:release=60,aresample=48000 mix.wav; ffmpeg -v error -y -i mix.wav -ac 1 -ar 16000 s16.wav; ffmpeg -v error -y -i em/song.mp3 -ac 1 -ar 16000 em/s16.wav; ln -sfn ../asr asr; ln -sfn ../../asr em/asr',shell=True,check=True);print('mix',lo(rd('mix.wav',2)))
