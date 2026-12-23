import re,json,subprocess,numpy as np,soundfile as sf
src=open('../../kit/sound.py').read()
T=json.load(open('timing.json'));E=lambda t:t;dur=T['end']+.75
src=src[src.index("N=int(dur*sr)")-0:src.index("# --- effects")]
sr=48000;exec(src)
C=[(' '.join(w[0] for w in c['w']).upper(),c['w']) for c in T['ch']]
at=lambda s,n=0:[w for t,w in C if s.upper() in t][n][0][1]
wat=lambda s,k:[w for t,w in C if s.upper() in t][0][k][1]
drip=lambda f=900:sweep(f,f*1.9,.09)*env(.09,.003,28)
def jingle(d=.35):t=tt(d);return sum(np.sin(2*np.pi*f*t) for f in(4200,5300,6100,7400))*np.exp(-t*16)/4
hopf=lambda:sweep(190,90,.12)*env(.12,.003,20)+.25*noise(.12,1500,7000)*env(.12,.002,35)
splat=lambda:noise(.35,200,2600)*env(.35,.004,12)

nx=lambda s,k:[w for t,w in C if s.upper() in t][0][k][1]
def zap(d=.5,a=200,b=1600):t=tt(d);return np.tanh(2*sweep(a,b,d))*env(d,.01,3)*.4+.2*noise(d,2000,9000)*env(d,.01,5)
coo=lambda:np.concatenate([sweep(f,g,d)*env(d,.04,3)*(1+.4*np.sin(2*np.pi*24*tt(d))) for f,g,d in((330,410,.16),(410,340,.3))])
flap=lambda:noise(.09,300,2600)*env(.09,.01,18)
thud=lambda g=1:boom(.55)
for i in range(6):add(fx,step(),.1+i*np.pi/8,.18)
for i in range(6):add(fx,popx(520+60*i),.03+i*.05,.13)
for c in('Babies','My mailman','My gym teacher','When he does','Me?','Last week',"There's only",'He wanted','So everybody','Everybody hid','I closed','Brick laughed','But the pigeon',"Brick's number",'It looked at','I gave it','Same time'):add(fx,whoosh(.3),at(c)-.25,.1)
for i in range(3):add(fx,popx(700+90*i),at('start at one')+i*.13,.25)
add(fx,popx(520),at('is a forty'),.25);add(fx,bell(880,.4),at('is a forty'),.08)
add(fx,thud(),at('is a nine'),.5);add(fx,bell(523,.8),at('is a nine'),.1)
T0=at('When he does')-.0
for n in range(4):
    t=T0+(2*np.pi*n+2.9)/7.4
    if t<at('Me?')-.1:add(fx,thud(),t,.5 if n else .3);add(fx,noise(.3,100,900)*env(.3,.004,12),t,.25)
add(fx,sweep(700,300,.4)*env(.4,.02,4),at("I'm a three")+.1,.14);add(fx,popx(300),at("I'm a three"),.25);add(fx,np.tanh(3*sweep(230,180,.4))*env(.4,.03,6)*.4,at("I'm a three")+.5,.1)
add(fx,boom(.7),at('to a pigeon'),.6);add(fx,noise(.3,200,3000)*env(.3,.003,14),at('to a pigeon'),.35);add(fx,coo(),at('The pigeon',0)-.0,.12);add(fx,popx(500),at('was a five'),.25)
add(fx,boom(.6),at('never fight'),.35)
for n in range(5):add(fx,boom(.6),at('But then')+n*.37,.3+.08*n);add(fx,step(),at('But then')+n*.37,.4)
p=at('Power level');L=at('ten thousand')+.3-p;add(fx,sweep(180,1100,L)*np.linspace(.1,1,int(L*sr)),p,.09)
for n in range(12):add(fx,bell(600+70*n,.08),p+n*L/12,.05)
add(fx,boom(1.1),at('ten thousand')+.32,.7);add(fx,zap(.6,1200,150),at('ten thousand')+.3,.12)
s0=at('He sneezed');add(fx,sweep(260,620,.38)*np.linspace(0,1,int(.38*sr)),s0,.08);add(fx,noise(.8,250,7000)*env(.8,.004,5),s0+.42,.55);add(fx,boom(.9),s0+.42,.6)
add(fx,np.tanh(3*sweep(150,90,.9))*env(.9,.03,2)*.4+.3*noise(.9,80,700)*env(.9,.05,2),s0+.6,.25);add(fx,boom(.8),s0+1.57,.5)
f0=at('to fight',0)
for n in range(4):add(fx,step(),f0+(np.pi/2+2*np.pi*n)/13,.5)
for n in range(9):add(fx,step(),at('So everybody')+n*.09,.25)
add(fx,splat() if 'splat' in globals() else noise(.3,200,2600)*env(.3,.004,12),at('hid.',0),.3)
for n in range(3):add(fx,popx(500+100*n),at('hid.',0)+.12+n*.08,.15)
add(fx,bell(1300,.5),at('a baby'),.12);add(fx,np.tanh(4*sweep(900,1250,.13))*env(.13,.01,8)*.3,at('a baby')+.2,.12)
for n in range(4):add(fx,noise(.1,1800,7000)*env(.1,.005,25),at('I was eating')+.2+n*.2,.22)
add(fx,boom(.9),at('You!'),.6);add(fx,boom(.6),at('Fight me'),.4)
for n in range(5):add(fx,boom(.25),at('I closed')+n*.42,.3);add(fx,boom(.2),at('I closed')+n*.42+.14,.2)
la=at('the pigeon',1)
for n in range(5):add(fx,flap(),la-.3+n*.13,.4)
add(fx,step(),la+.48,.4);add(fx,coo(),la+.62,.18)
add(fx,sweep(300,120,.5)*env(.5,.05,3),at('But the pigeon')+.5,.06)
for n in range(3):add(fx,popx(800),at('one step')+n*.15,.16)
for q,g in(('Five thousand',.5),('Five million',.75),('Five BILLION',1)):
    t=at(q);add(fx,boom(1.1),t,.6*g);add(fx,zap(.5,250,1500*g+300),t-.1,.16*g)
    for m in(523,659,784,1047):add(fx,bell(m*(.75 if g<.6 else 1 if g<.9 else 1.125),1.1),t,.05*g)
t=at('Five million');d=at("Brick's number")-.15-t;add(fx,noise(d,35,260)*np.linspace(.3,1,int(d*sr)),t,.45)
add(fx,sweep(100,60,1.3)*env(1.3,.01,1.2),at('Five BILLION'),.5)
for n in range(10):add(fx,bell(1200+(n%2)*160,.05),at("Brick's number")+n*.12,.05)
o=at('It went down');L=nx('to one',1)-o;add(fx,sweep(1300,110,L)*np.linspace(1,.6,int(L*sr)),o,.13);add(fx,popx(260),o+L,.45)
b=at('blinked')+.12;add(fx,bell(1760,.5),b,.1);add(fx,boom(1.),b+.13,.6);add(fx,whoosh(.6),b+.1,.4)
l=at('And Brick')-.08;add(fx,boom(.9),l,.7);add(fx,sweep(420,2300,1.0)*env(1.,.02,1.4),l,.14);add(fx,whoosh(.9),l,.35);add(fx,bell(2637,.8),l+1.1,.16);add(fx,bell(3520,.7),l+1.18,.1)
add(fx,np.tanh(3*sweep(260,310,.35))*env(.35,.04,6)*.4,at('looked at me'),.08);add(fx,boom(.6),at('looked at me')+.05,.35)
add(fx,bell(1568,.6),at('my sandwich'),.1);add(fx,noise(.12,1500,7000)*env(.12,.005,22),at('the sandwich')+.3,.3)
add(fx,coo(),at('next week')+.3,.2);add(fx,popx(500),at('Same time'),.2)
# original winter bed
def pluck(f,d=.6):t=tt(d);return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*2.76*f*t)*np.exp(-t*12)+.15*np.sin(2*np.pi*5.4*f*t)*np.exp(-t*25))*np.minimum(1,t/.003)*np.exp(-t*6)
bass=lambda f,d=.4:(lambda t:np.tanh(1.4*np.sin(2*np.pi*f*t))*np.minimum(1,t/.008)*np.exp(-t*4.5))(tt(d))
kick=lambda:sweep(130,45,.2,.5)*env(.2,.002,14);m=lambda n:440*2**((n-69)/12)
def loop(a,b,bpm,ch,pat,g,dr=1):
    s=60/bpm/4;n=0
    while a+n*s<b-.05:
        t=a+n*s;c=ch[(n//16)%len(ch)];k=n%16;p=pat[k]
        if p is not None:add(mu,pluck(m(c[p%len(c)]+12*(p//len(c)))),t,.3*g)
        if k in(0,8,11):add(mu,bass(m(c[0]-24)),t,.32*g)
        if dr:
            if k in(0,8):add(mu,kick(),t,.4*g)
            if k%4==0:add(mu,jingle(),t,.16*g)
            if k%4==2:add(mu,jingle(.15),t,.09*g)
        n+=1
o0=None

G=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)];A=[(57,60,64),(56,60,64),(53,57,60),(52,56,59)]
P=[0,o0,2,o0,1,o0,3,2,0,o0,2,4,1,o0,2,o0];H=[0,0,o0,0,1,o0,0,2,0,0,o0,0,3,2,1,o0]
jingle=lambda d=.1:noise(d,5000,12000)*env(d,.002,40)
loop(0,at("There's only")-.12,122,G,P,1);loop(at("There's only")-.12,at('But then')-.12,122,A,P,.7,0)
loop(at('But then')-.12,at('Everybody hid')-.12,140,A,H,1)
loop(at('Everybody hid')-.12,at('You!')-.12,112,G,P,.8,0);loop(at('You!')-.12,at('And then')-.05,140,A,H,.8,0)
loop(at('Brick laughed')-.12,at('But the pigeon')-.1,140,A,H,.9);loop(at('But the pigeon')-.1,at('Five thousand')-.1,100,A,[0,o0,o0,o0,1,o0,o0,o0]*2,.6,0)
loop(at('Five thousand')-.1,at("Brick's number")-.12,150,[(57,64,69),(60,67,72),(62,69,74),(64,71,76)],H,1.2)
loop(at("Brick's number")-.12,at('The pigeon',3)-.1,150,A,H,.6,0);loop(at('And Brick')-.1,T['end']-1.2,122,G,P,1)
v,_=sf.read('voice.wav');V=np.zeros(N);V[:min(N,len(v))]=v[:N]
r=np.sqrt(np.convolve(V**2,np.ones(2400)/2400,'same'));sp=np.clip(r/.03,0,1);du=1-.45*np.convolve(sp,np.ones(7200)/7200,'same')
rm=lambda x:np.sqrt(np.mean(x[np.abs(x)>1e-4]**2));V*=.13/np.sqrt(np.mean(V[r>.02]**2));mu*=.02/rm(mu)
mix=V+mu*du/.7+fx*.5*(.6+.4*du)
sf.write('raw.wav',np.tanh(mix),sr);subprocess.run('ffmpeg -v error -y -i raw.wav -af loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000 mix.wav',shell=True,check=True);print('peak',abs(mix).max(),'len',N/sr)
