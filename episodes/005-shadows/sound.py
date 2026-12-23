import re,json,subprocess,numpy as np,soundfile as sf
src=open('../../kit/sound.py').read()
T=json.load(open('timing.json'));E=lambda t:t;dur=T['end']+1.9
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

pat=lambda:hopf()*.6 if 'hopf' in globals() else step()
yip=lambda f=700:np.concatenate([sweep(f,f*1.7,.07)*env(.07,.004,8),sweep(f*1.7,f*1.1,.08)*env(.08,.004,16)])
def feet(a,b,d=.1,g=.2):
    t=a
    while t<b:add(fx,step(),t,g);t+=d

for c in('Your shadow yawns','And if it','My mailman','My neighbor','His dog',"There's only",'Last night','My shadow','I ran.','Then I saw','The huge','So my shadow','picked up','Now I have'):add(fx,whoosh(.3),at(c)-.25,.1)
def yawn(d=.9,f=300):t=tt(d);w=np.sin(np.pi*t/d);x=sweep(f,f*1.6,d/2);y=sweep(f*1.6,f*.6,d-d/2);z=np.concatenate([x,y])[:len(t)];return np.tanh(1.5*z)*w[:len(z)]*(1+.15*np.sin(2*np.pi*6*t[:len(z)]))*.6
snore=lambda:noise(.7,150,500)*np.sin(np.pi*tt(.7)/.7)**2
tick=lambda f=1500:bell(f,.05)
def flop(a):add(fx,sweep(700,160,.4)*env(.4,.02,3),a,.1);add(fx,boom(.5),a+.4,.5);add(fx,noise(.2,100,900)*env(.2,.004,14),a+.4,.25)
def freeze(a):add(fx,popx(300),a,.3);[add(fx,bell(m,.5),a+i*.05,.05) for i,m in enumerate((1319,988))]
add(fx,yawn(.7),at('has a')+.45,.09)
for i,m in enumerate((784,988,1175)):add(fx,bell(m,.9),.1+i*.1,.07)
c=at('Eight o')+.13
for i in range(9):add(fx,bell(1760 if i%2 else 1480,.18),c+i*.07,.07)
add(fx,yawn(.9),at('Your shadow yawns')+.05,.12);flop(at('lies down'))
for a in(at('and goes')+.3,at('And if it')+.5,at('mid-step'),at('mid-jump')+.1):add(fx,snore(),a,.14)
def creak(a,n=4):[add(fx,np.tanh(3*sweep(170+20*(i%2),260,.12))*env(.12,.01,8)*.4,a+i*.17,.09) for i in range(n)]
creak(at("you're stuck"))
for i in range(3):add(fx,yip(1200+120*i),at('until morning')+.35+i*.14,.05)
feet(at('My mailman')-.1,at('got stuck')-.05,.17,.3);freeze(at('got stuck'));add(fx,flap(),at('mid-step'),.2)
s0=at('got stuck',1);add(fx,sweep(260,520,.5)*env(.5,.2,2),s0-.55,.08);add(fx,noise(.18,900,7000)*env(.18,.003,14),s0,.3);freeze(s0+.12)
add(fx,yip(620),at('His dog')+.1,.16);add(fx,sweep(300,900,.4)*env(.4,.02,3),at('His dog')+.0,.1);freeze(at('got stuck',2))
add(fx,boom(.6),at('be home'),.35)
feet(at('Last night'),at('Seven')-.2,.26,.2)
for i in range(6):add(fx,tick(1500 if i%2 else 1200),at('Seven')+i*.22,.09)
add(fx,yawn(1.0,280),at('yawned')-.03,.13)
add(fx,popx(640),at('Stay awake'),.2);add(fx,sad(500) if 'sad' in globals() else popx(300),at('No, no')+.1,.05)
r0=at('I ran.');feet(r0,at('I ran faster'),.115,.26);feet(at('I ran faster'),at('fell asleep'),.085,.28)
an=at('another')
low=lambda d,f:np.tanh(2*sweep(f,f*.8,d))*np.sin(np.pi*tt(d)/d)*.6
add(fx,low(1.3,98),an-.2,.22);add(fx,boom(.9),at('It was huge')-.03,.6)
cl=at('It had claws')
for i in range(3):add(fx,noise(.12,3000,9000)*env(.12,.002,25)+.4*bell(2600+300*i,.12)[:int(.12*sr)],cl+.05+i*.07,.13)
t=at('And it was')
while t<at('fell asleep'):add(fx,boom(.35),t,.28);t+=.34 if t<at('It ran faster') else .23
flop(at('fell asleep')-.05);creak(at('I was stuck'))
for i,a in enumerate((at('came closer'),at('And closer'))):add(fx,boom(.9),a,.6);add(fx,low(.8,90+8*i),a,.2)
add(fx,sweep(180,520,1.0)*np.linspace(.05,1,len(sweep(180,520,1.0))),at('And then')-.1,.07)
def meow(d=.45,f=620):t=tt(d);ph=2*np.pi*np.cumsum(f*(1+.45*np.sin(np.pi*t/d)))/sr;return (np.sin(ph)+.5*np.sin(2*ph)+.25*np.sin(3*ph))*np.sin(np.pi*t/d)**.7*.5
add(fx,meow(),at('Meow')+.5,.14);K=[c[0][1] for t,c in C if t=='IT WAS'][-1]
for i,m in enumerate((659,784,988,1319)):add(fx,bell(m,1.2),K+.3+i*.08,.08)
add(fx,popx(420),at('in front of'),.2);add(fx,meow(.35,760),at('a big lamp')+.6,.07)
for i in range(10):add(fx,popx(900+(i%2)*80),at('afraid')+i*.085,.04)
add(fx,sweep(420,200,.5)*env(.5,.02,4),at('of the dark'),.09)
add(fx,snore(),at('So my shadow')-.05,.14);add(fx,popx(760),at('opened one'),.35);add(fx,bell(1568,.6),at('opened one')+.03,.08)
add(fx,noise(.4,400,3000)*env(.4,.05,8),at('picked up')+.05,.25);add(fx,noise(.5,300,2200)*env(.5,.08,7),at('and tucked')+.25,.22)
for i,m in enumerate((523,659,784,1047)):add(fx,bell(m,1.2),at('the kitten in')+i*.09,.07)
pr=lambda d=1.4:noise(d,80,420)*(.5+.5*np.sin(2*np.pi*24*tt(d)))*np.sin(np.pi*tt(d)/d)
add(fx,pr(1.0),at('the kitten in')+.1,.16);add(fx,pr(1.2),at('a cat')-.1,.12);add(fx,meow(.35,700),at('a cat')+.33,.08)
T0=at('has a teddy');add(fx,popx(520),T0,.3);e=T['end']+.1
for i,m in enumerate((784,988,1175,1568)):add(fx,bell(m,1.3),e+i*.08,.09)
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



o0=None;G=[(60,64,67),(65,69,72),(62,65,69),(67,71,74)];M=[(57,60,64),(53,57,60),(52,56,59),(57,60,64)]
P=[2,o0,1,0,2,o0,3,o0,2,o0,1,2,4,o0,3,o0];Q=[0,o0,o0,1,o0,o0,2,o0,o0,1,o0,o0,3,o0,2,o0]
jingle=lambda d=.35:noise(min(d,.08),5000,11000)*env(min(d,.08),.001,60)*.5
a1,a2,a3,a4,a5,a6=[at(x)-.12 for x in('Last night','I ran.','fell asleep','Meow','It was just','Now I have')]
loop(0,a1,116,G,P,1);loop(a1,a2,92,M,Q,.8,0);loop(a2,a3,150,M,P,1);loop(a3+.3,at('And then')-.1,76,M,Q,.8,0)
loop(a4+1,a5,100,G,Q,.8,0);loop(a5,a6,84,G,Q,.8,0);loop(a6,T['end']+1.4,116,G,P,1)
v,_=sf.read('voice.wav');V=np.zeros(N);V[:min(N,len(v))]=v[:N]
r=np.sqrt(np.convolve(V**2,np.ones(2400)/2400,'same'));sp=np.clip(r/.03,0,1);du=1-.45*np.convolve(sp,np.ones(7200)/7200,'same')
rm=lambda x:np.sqrt(np.mean(x[np.abs(x)>1e-4]**2));V*=.13/np.sqrt(np.mean(V[r>.02]**2));mu*=.02/rm(mu)
mix=V+mu*du/.7+fx*.5*(.6+.4*du)
sf.write('raw.wav',np.tanh(mix),sr);subprocess.run('ffmpeg -v error -y -i raw.wav -af loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000 mix.wav',shell=True,check=True);print('peak',abs(mix).max(),'len',N/sr)
