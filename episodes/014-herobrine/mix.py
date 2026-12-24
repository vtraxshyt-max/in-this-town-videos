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
DK=at('Then the sky')+.5
fx+=bed('wind',-25,[(DK,at('Gone.')),(at('The cheering'),D)])
put('swing',at('beat everything')+.55,-15);put('riser',at('the Wither.')-1.0,-21,1.0);put('boom',at('the Wither.')+.5,-13,1.2)
for i in range(4):put('place',at('Soul sand.')+i*.22,-18,.3)
for i in range(3):put('place',at('Three skulls.')+.02+i*.3,-17,.35)
put('fizz',at('Nothing happened.')+.75,-12,.9)
for i in range(4):put('place',at('we did it.')+i*.17,-18,.3)
put('place',at('Last skull.')+.55,-10,.5);put('ding',at('We laughed.')+.6,-15)
put('dark',DK,-17,1.6);put('roar',at('Three heads.')+.62,-15,.9);put('heart',at('All looking')+.0,-18,1.2)
put('skull',at('It blew up the')-.05,-17,.6);put('blast',at('It blew up the')+.95,-9,.9,True)
put('ding',at('Okay, not')+1.15,-13,.5);put('skull',at('Then it blew')+.3,-18,.8);put('blast',at('the pizza')+.72,-10,.9,True);put('fire',at('Now it was')+.95,-14,.8)
put('swing',at('We tried swords')+.35,-19,.4);put('clink',at('We tried swords')+.78,-11,.3)
put('arrow',at('We tried arrows')+.15,-20,.5);put('clink',at('We tried arrows')+.72,-12,.35)
put('yeet',at('We tried my')+.15,-18,.7);put('punch',at('We tried my')+.9,-11,.45)
put('boom',at('Herobrine.')+.62,-9,1.0);put('riser',at('The one you')+.4,-21,1.3);put('ding',at('"Neither')+.85,-16,.4)
for i in range(10):put('place',at('Gold blocks.')+i*.075,-20,.2)
put('fire',at('One fire.')+.3,-17,.8);put('thunder',at('Lightning.')+.3,-9,.5,True);put('boom',at('And there')+.8,-15,.7)
put('heart',at('White eyes.')+.45,-13,.9);put('roar',at('The Wither scr')+.78,-11,.68);put('steps',at('He just walked')+.55,-14,.65)
put('punch',at('One punch.')+.42,-10,.6,True)
for i,x in enumerate(('First','Second','Third')):put('punch',at(x+' head')+(.42 if i<2 else .5),-10,.5,True)
put('blast',at('Gone.')+.32,-13,.8);put('cheer',at('The whole town')+.05,-20,3.0,False,.3);put('cheer',at('"We won')+.4,-15,.8);put('cheer',at('The cheering')-.3,-21,.85,False,.05)
for i in range(3):put('lampoff',at('The lights went')+.25+i*.3,-17,.35)
for i in range(3):put('lampoff',at('One by one.')+.05+i*.24,-14,.3)
put('heart',at('He turned')+.3,-16,2.0);put('heart',at('And for')+.0,-17,2.0);put('boom',at('he spoke')+.45,-11,.9)
put('riser',at('"Who')+.35,-14,.75);put('thunder',at('"Who')+1.33,-6,1.0,True,.4)
lo=lambda x:(sf.write('/tmp/l.wav',x,sr,subtype='FLOAT'),float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/l.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1]))[1]
s=rd('em/song.mp3',2);db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('song',len(s)/sr,[db(s[i*sr:(i+6)*sr]) for i in range(0,int(len(s)/sr)-5,6)])
i0=int(18*sr);s=s[i0:i0+N];assert len(s)==N;f=int(.5*sr);s=s.copy();s[-f:]*=np.linspace(1,0,f)[:,None]
s*=10**((lo(v)-15-lo(s))/20)          # one constant level, 14 dB under the voice
m=(v+fx)[:,None]+s;print('voice',db(v),'fx',db(fx),'music',db(s),'len',D)
G=-14-lo(m);sf.write('raw.wav',m*10**(G/20),sr,subtype='FLOAT')
subprocess.run('ffmpeg -v error -y -i raw.wav -af aresample=192000,alimiter=limit=.84:level=0:attack=3:release=60,aresample=48000 mix.wav; ffmpeg -v error -y -i mix.wav -ac 1 -ar 16000 s16.wav; ffmpeg -v error -y -i em/song.mp3 -ac 1 -ar 16000 em/s16.wav; ln -sfn ../asr asr; ln -sfn ../../asr em/asr',shell=True,check=True);print('mix',lo(rd('mix.wav',2)))
