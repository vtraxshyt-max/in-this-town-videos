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
fx+=bed('lava',-25,[(at('I live'),at('I have')),(at('Every day'),at('to fight')),(at('My guard'),at('Try two.'))])+bed('meadow',-24,[(at('I woke'),at('I always knew')),(at('I just never'),at('The winner')),(at('The loser'),at('So I climbed')),(at('Try two.',1),D)])
put('boom',at("I'm the final",0,2)-.05,-10,1.8,True);put('ding',at('Whatever.')+.35,-14);put('steps',at('to fight')-.1,-15,1)
put('level',at('Level one.')-.1,-15);put('sneeze',at('I sneezed.')+.55,-7,.62,True);put('doorhit',at('He died.')+.72,-10,.6);put('gameover',at('He died.')+.8,-17,.5)
put('rewind',at('Then the whole')+.1,-17,1.4);put('steps',at('And he walked'),-15,1.3)
for s in('Try two.','Try nine.','Try forty.','Try two h','Try five','Try nine h','Try one th'):put('level',at(s)-.12,-15,.7)
put('sneeze',at('He ducked the sneeze')+.02,-17,.5,True);put('fire',at('He dodged'),-10);put('doorhit',at('and walked into')+.48,-3)
put('ding',at('He bought',0,2)+.2,-11)
for i in range(3):put('swing',at('He knew all')+.05+i*.3,-12)
put('swing',at('So I threw')+.45,-10);put('chair',at('New move.')-.12,-6);put('swing',at('He ducked the chair')+.1,-10);put('chair',at('He ducked the chair')+.68,-15,.9);put('bite',at('while eating')+.35,-7)
put('boom',at('I locked in.')+.02,-8,1.4,True);put('grunt',at('I did one')+.05,-13,1.2);put('spikes',at('I put')+.05,-9);put('spikes',at('on the spikes')+.34,-10)
a=at('We fought')
for i in range(6):put('clash',a+.02+i/3.4,-11-(i%2)*2,.7)
for i in range(2):put('swing',at('Nobody got touched')+i*.55-.05,-9)
put('ding',at('He smiled.')+.35,-9);put('steps',at('I always dodge')+.25,-14,.8);put('doorslam',at('So he opened')+.60,-3,2,True);put('gameover',at('So he opened')+.95,-12,.6)
put('level',at('Level one.',1)-.1,-14);put('boom',at('And then I got',0,3)+.1,-9,1.4,True);put('spikes',at('I always knew')+.7,-15)
put('boom',at('The winner')+.05,-13,1.5,True);put('ding',at('The loser')+.9,-12);put('steps',at('So I climbed'),-14,1.5);put('steps',at('It took'),-15,1.2)
put('boom',at('He was on')+.05,-10,1.6,True);put('ding',at('Now it had')+.9,-11);put('sneeze',at('And he sneezed.')+.6,-3,1.1,True);put('rewind',at('Try two.',1)-.42,-9,.6)
lo=lambda x:(sf.write('/tmp/l.wav',x,sr,subtype='FLOAT'),float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/l.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1]))[1]
s=rd('em/song.mp3',2);db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('song',len(s)/sr,[db(s[i*sr:(i+6)*sr]) for i in range(0,int(len(s)/sr)-5,6)])
i0=int(np.argmax(np.abs(s).max(1)>.02));s=s[i0:i0+N];assert len(s)==N;f=int(.5*sr);s=s.copy();s[-f:]*=np.linspace(1,0,f)[:,None]
s*=10**((lo(v)-14-lo(s))/20)          # one constant level, 14 dB under the voice
m=(v+fx)[:,None]+s;print('voice',db(v),'fx',db(fx),'music',db(s),'len',D)
G=-14-lo(m);sf.write('raw.wav',m*10**(G/20),sr,subtype='FLOAT')
subprocess.run('ffmpeg -v error -y -i raw.wav -af aresample=192000,alimiter=limit=.84:level=0:attack=3:release=60,aresample=48000 mix.wav; ffmpeg -v error -y -i mix.wav -ac 1 -ar 16000 s16.wav; ffmpeg -v error -y -i em/song.mp3 -ac 1 -ar 16000 em/s16.wav; ln -sfn ../asr asr; ln -sfn ../../asr em/asr',shell=True,check=True);print('mix',lo(rd('mix.wav',2)))
