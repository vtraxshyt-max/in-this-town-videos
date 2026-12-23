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
for i in range(1,40):
    t=i*np.pi/6.5
    if t<at('The mailman')+1.4:add(fx,hopf(),t,.2)
cutsT=['The mailman','All our letters','My math',"There's only",'But it was','He wears','So I hired','I mopped','But now']
for c in cutsT:add(fx,whoosh(.32),at(c)-.25,.11)
for k in range(4):add(fx,drip(800+90*k),at('arrive')+.1+k*.33,.2)
for k in range(8):add(fx,drip(850+60*(k%4)),at('is hard')+.2+k*.2,.16)
add(fx,sweep(700,180,1.0)*env(1.,.02,1.6),at('By lunch')+.15,.12)
for k in range(8):add(fx,bell(1500,.08),at('By lunch')+k*.12,.06)
add(fx,boom(.6),at('never give'),.35)
for m in(1047,1319,1568):add(fx,bell(m,.8),at('Christmas')+(m-1047)/4000,.08)
hiss=lambda d=1.2:noise(d,2500,9000)*env(d,.08,2.6)
creak=lambda:np.tanh(3*sweep(210,330,.45))*env(.45,.03,5)*.5
for t in(at('My boss'),at('the door opened')+.1,at('Then my boss')):add(fx,hiss(),t,.2);add(fx,boom(.5),t,.25)
add(fx,creak(),at('the door opened')-.02,.1)
for i,f in enumerate((523,659,784)):add(fx,bell(f,.6),at('Even in summer')+i*.08,.08)
add(fx,popx(420),at('named Gary'),.22)
fire=noise(4,150,1800)*(.5+.5*rng.random(int(4*sr)).cumsum()%1);add(fx,noise(2.2,90,900)*np.minimum(1,tt(2.2)/.2),at('And I put him'),.1)
add(fx,sweep(520,150,.7)*env(.7,.01,2.5),wat('Big mistake',1),.16);add(fx,boom(),wat('Big mistake',1),.35)
add(fx,sweep(1100,350,.5)*env(.5,.02,3),at('his hat'),.12);add(fx,hopf(),at('his hat')+.55,.3)
add(fx,popx(600),at('his nose'),.3);add(fx,hopf(),at('his nose')+.45,.35)
add(fx,sweep(420,90,1.2)*env(1.2,.05,1.5)*(1+.5*np.sin(2*np.pi*9*tt(1.2))),at('Five minutes')+.1,.14)
splat=lambda:noise(.35,200,2600)*env(.35,.004,12)
add(fx,splat(),at('of a puddle'),.35)
for k in range(6):add(fx,splat()*.6,at('I mopped')+k*.21,.22)
add(fx,bell(380,.5),at('into a bucket'),.2);add(fx,splat(),at('into a bucket'),.3)
for k in range(6):add(fx,step(),at('and I ran him')+k*np.pi/13,.35)
for i,f in enumerate((784,988,1175,1568)):add(fx,bell(f,1.),at('It was Gary')+i*.09,.09)
add(fx,popx(500),at('Same hat'),.28);add(fx,popx(640),at('Same carrot'),.28)
add(fx,whoosh(.8),at('he was shaped'),.2);add(fx,bell(330,.7),at('like a bucket'),.25);add(fx,boom(.6),at('like a bucket'),.3)
for k in range(5):add(fx,step(),at('Then my boss')+.2+k*.3,.45)
add(fx,boom(1.),at('Who put'),.5);add(fx,boom(.8),at('my oven'),.4)
for i,s in enumerate((at('he started'),at('And sweat',0),at('And sweat',1))):
    add(fx,whoosh(.25),s-.15,.15);add(fx,boom(.5),s,.3)
    for k in range(3+2*i):add(fx,drip(800+50*k),s+.1+k*.13,.2)
add(fx,whoosh(.4),wat('fell off',0),.25);add(fx,popx(520),wat('fell off',0)+.25,.2)
add(fx,sweep(1300,400,.45)*env(.45,.02,3),at('His sunglasses')+.75,.12);add(fx,bell(2100,.3),at('His sunglasses')+1.25,.1)
ten=at('And then...');d=at('his nose',1)+.4-ten;add(fx,noise(d,60,400)*np.linspace(0,1,int(d*sr))**2,ten,.35)
add(fx,popx(700),at('his nose',1)+.45,.42)
for k in range(3):add(fx,hopf()+.5*bell(700,.12)[:int(.12*sr)],at('It was a carrot')-.1+[0,.3,.55][k],.35*(1-.25*k))
add(fx,boom(1.2),at('It was a carrot')+.55,.5)
for i,f in enumerate((392,370,349,330)):add(fx,bell(f,.4),T['end']-.35+i*.13,.08)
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
o=None;G=[(67,71,74),(64,67,71),(60,64,67),(62,66,69)];A=[(64,67,71),(60,64,67),(57,60,64),(59,63,66)]
P=[2,o,1,o,0,1,2,o,4,o,3,2,1,o,2,o]
loop(0,at('There\'s only')-.1,116,G,P,1);loop(at("There's only")-.1,at('But it was')-.15,116,A,P,.7,0)
loop(at('But it was')-.12,wat('Big mistake',1)-.05,120,G,P,1)
loop(at('First, he lost')-.1,at('One hour')-.15,138,A,[0,0,o,1,0,o,2,o,0,0,o,1,3,o,2,o],.8)
loop(at('It was Gary')-.1,at('Then my boss')-.12,116,G,P,1)
loop(at('Then my boss')-.12,at('And then')-.1,132,A,[0,o,0,o,1,o,0,o,0,o,0,o,2,o,1,o],.7,0)
v,_=sf.read('voice.wav');V=np.zeros(N);V[:min(N,len(v))]=v[:N]
r=np.sqrt(np.convolve(V**2,np.ones(2400)/2400,'same'));sp=np.clip(r/.03,0,1);du=1-.45*np.convolve(sp,np.ones(7200)/7200,'same')
rm=lambda x:np.sqrt(np.mean(x[np.abs(x)>1e-4]**2));V*=.13/np.sqrt(np.mean(V[r>.02]**2));mu*=.02/rm(mu)
mix=V+mu*du/.7+fx*.5*(.6+.4*du)
sf.write('raw.wav',np.tanh(mix),sr);subprocess.run('ffmpeg -v error -y -i raw.wav -af loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000 mix.wav',shell=True,check=True);print('peak',abs(mix).max(),'len',N/sr)
