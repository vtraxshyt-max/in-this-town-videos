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
for c in('My sister','My dad','My grandma',"There's only",'If you chase','I waited','One tiny','It was looking','I wanted','So I sat','It was shivering','It knocked','Then it sat','Who do you','I looked','So I opened',"It wasn't",'The next'):add(fx,whoosh(.3),at(c)-.25,.1)
feet(0,at('On Christmas')-.1,.065,.16)
for i in range(7):add(fx,yip(500+90*i),.15+i*.33,.09)
for i in range(7):add(fx,popx(500+60*i),at('they wake up')+.15+i*.05,.16);add(fx,popx(700+70*i),at('grow little')+i*.05,.2)
for i,m in enumerate((784,988,1175)):add(fx,bell(m,.9),at('On Christmas')+i*.12,.09)
feet(at('and run')-.1,at('My sister')-.1,.07,.18)
b=at('got a big')+.1;add(fx,boom(.9),b,.6);add(fx,noise(.3,80,700)*env(.3,.004,10),b,.3)
l=at('got a loud')+.12
for i in range(4):
    d=.2;q=tt(d);add(fx,np.tanh(3*np.sin(2*np.pi*(330 if i%2 else 392)*q+1.5*np.sin(2*np.pi*6*q)))*env(d,.01,3)*.5,l+i*.22,.22)
for i in range(9):add(fx,popx(420+45*i),at('My grandma')+.3+i*.1,.2)
add(fx,boom(.6),at('never chase'),.35)
r0=at('it runs away');feet(at('If you chase'),r0,.09,.25);add(fx,sweep(300,2200,.6)*env(.6,.01,3),r0,.14);add(fx,whoosh(.7),r0,.35);add(fx,yip(900),r0-.1,.16)
for i in range(4):add(fx,bell(1500,.05),at('One hour')+i*.25,.05);add(fx,bell(1500,.05),at('Two hours')+i*.25,.05)
add(fx,noise(1.8,300,1100)*np.sin(np.pi*tt(1.8)/1.8),at('Nothing came')-.3,.12)
add(fx,popx(300),at('One hour')-.05,.2);add(fx,popx(260),at('Two hours')-.05,.2)
for i,m in enumerate((659,831,988)):add(fx,bell(m,.8),at('Then I saw')+.35+i*.08,.08)
sad=lambda f=620:sweep(f,f*.6,.35)*env(.35,.04,4)
add(fx,sad(),at('lost'),.1);feet(at('It was looking'),at('I wanted')-.2,.35,.18)
add(fx,sweep(200,420,1.0)*np.linspace(.1,1,sr),at('I wanted'),.05);add(fx,boom(.5),at('But I remembered'),.3)
add(fx,noise(.35,300,2400)*env(.35,.01,10),at('So I sat')+.3,.25);h=at('my hat')+.2;add(fx,popx(480),h,.35);add(fx,yip(620),h+.2,.14)
for i in range(12):add(fx,popx(900+(i%2)*80),at('It was shivering')+i*.085,.05)
for i in range(4):
    for q in(0,.12,.24):
        t=at('It knocked')+.25+i*.42*2+q
        if t<at('Not here')-.15:add(fx,sweep(260,150,.07)*env(.07,.001,35),t,.5)
for i in range(3):add(fx,np.tanh(3*sweep(210,300,.2))*env(.2,.02,8)*.4,at('Not here',i)-.12,.08);add(fx,sad(560-50*i),at('Not here',i)+.45,.08)
a=at('and fell asleep')
for i in range(3):add(fx,noise(.7,150,500)*np.sin(np.pi*tt(.7)/.7)**2,a+.2+i*1.0,.12)
w=at('To whoever');add(fx,whoosh(.25),w-.2,.2)
for i,m in enumerate((523,659,784,1047)):add(fx,bell(m,1.2),w+i*.09,.08)
o=at('So I opened')+.35;add(fx,np.tanh(3*sweep(180,320,.45))*env(.45,.04,5)*.4,o,.1)
for i in range(6):add(fx,bell(1047*2**([0,4,7,12,16,19][i]/12),.7),o+.1+i*.06,.05)
add(fx,sweep(500,250,.5)*env(.5,.02,4),at('It was empty')+.3,.1)
u=at('hugged me');add(fx,noise(.3,150,900)*env(.3,.01,9),u,.3);add(fx,yip(760),u+.1,.16)
for i,m in enumerate((659,784,988,1319)):add(fx,bell(m,1.2),u+i*.08,.08)
p=at('a pet');add(fx,yip(700),p-.15,.2);add(fx,yip(820),p+.3,.2)
e=at('puppies')
for i in range(5):add(fx,popx(600+80*i),e-.1+i*.07,.1)
for i in range(9):add(fx,yip(850+110*(i%5)),e+.7+i*.13,.13)
for i,m in enumerate((784,988,1175,1568)):add(fx,bell(m,1.3),e+.75+i*.08,.08)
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


o0=None;G=[(60,64,67),(65,69,72),(62,65,69),(67,71,74)];M=[(57,60,64),(53,57,60),(60,64,67),(55,59,62)]
P=[2,o0,1,0,2,o0,3,o0,2,o0,1,2,4,o0,3,o0];Q=[0,o0,o0,1,o0,o0,2,o0,o0,1,o0,o0,3,o0,2,o0]
loop(0,at('I waited')-.12,124,G,P,1);loop(at('I waited')-.12,at('One hour')-.15,110,G,P,.8,0)
loop(at('One hour')-.1,at('Who do you')-.1,84,M,Q,.8,0);loop(at('Who do you')-.1,at('Then the box')-.1,84,G,Q,.8,0)
loop(at('Then the box')-.1,at('The next')-.12,112,G,P,.9);loop(at('The next')-.12,T['end']+1.4,124,G,P,1)
v,_=sf.read('voice.wav');V=np.zeros(N);V[:min(N,len(v))]=v[:N]
r=np.sqrt(np.convolve(V**2,np.ones(2400)/2400,'same'));sp=np.clip(r/.03,0,1);du=1-.45*np.convolve(sp,np.ones(7200)/7200,'same')
rm=lambda x:np.sqrt(np.mean(x[np.abs(x)>1e-4]**2));V*=.13/np.sqrt(np.mean(V[r>.02]**2));mu*=.02/rm(mu)
mix=V+mu*du/.7+fx*.5*(.6+.4*du)
sf.write('raw.wav',np.tanh(mix),sr);subprocess.run('ffmpeg -v error -y -i raw.wav -af loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000 mix.wav',shell=True,check=True);print('peak',abs(mix).max(),'len',N/sr)
