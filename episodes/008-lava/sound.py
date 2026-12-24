S4=open('../../kit/sound_base4.py').read();exec(S4[:S4.index("for c in('My sister'")])
CH=[(' '.join(w[0] for w in c['w']),c['w']) for c in T['ch']]
def W(s,k=0):
    h=[w for x,w in CH if s in x];h=[q for q in h][:1] if len(h)>1 else h;assert len(h)==1,(s,len(h));return h[0][k][1]
def gull():return np.concatenate([sweep(1500,1100,.16)*env(.16,.02,5),np.zeros(2400),sweep(1450,1000,.2)*env(.2,.02,5)])
def clang(f=310,d=1.4):t=tt(d);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*q) for r,a,q in((1,1,3),(2.76,.6,5),(5.4,.35,8),(8.9,.2,12)))*np.minimum(1,t/.002)
def click(t0,g=.9):add(fx,noise(.03,1500,9000)*env(.03,.001,60),t0,g);add(fx,sweep(400,160,.06)*env(.06,.001,40),t0,g*.9);add(fx,noise(.03,1200,7000)*env(.03,.001,60),t0+.07,g*.45)
def hornx(d=.9):t=tt(d);return sum(np.tanh(2.5*np.sin(2*np.pi*f*t+.3*np.sin(2*np.pi*5*t))) for f in(174,220,261))/3*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.12)
def cluck(f=520):return np.concatenate([sweep(f,f*1.5,.05)*env(.05,.004,12),np.zeros(1600),sweep(f*1.1,f*.8,.09)*env(.09,.004,14)])
def squawk():t=tt(.45);return np.tanh(3*np.sin(2*np.pi*np.cumsum(900+260*np.sin(2*np.pi*13*t))/sr))*env(.45,.01,4)
def thud(t0,g=.8):add(fx,boom(.7),t0,g);add(fx,noise(.12,80,700)*env(.12,.002,22),t0,g*.5)
def grab(a,up):add(fx,sweep(700,120,.5)*env(.5,.2,2),a-.5,.12);thud(a,.7);add(fx,sweep(160,900,up)*env(up,.02,1.2),a+.05,.1);add(fx,whoosh(.6),a+.1,.2)
def ding(t0,n=(76,83),g=.3):
    for i,x in enumerate(n):add(fx,bell(m(x),.5),t0+i*.08,g)
def m(n):return 440*2**((n-69)/12)
exec(S4[S4.index("# original winter bed"):S4.index("o0=None")])
def pad(ns,d,g=1):
    t=tt(d);x=sum(np.sin(2*np.pi*m(n)*t+.4*np.sin(2*np.pi*.7*t+n))+.35*np.sin(4*np.pi*m(n)*t) for n in ns)/len(ns);return x*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.35)*g
shots=json.load(open('shots.json'))
for a in shots[1:]:add(fx,whoosh(.28),a-.12,.055)
def steps(t0,d,r,g):
    for i in range(int(d*r)):add(fx,noise(.035,200,1800)*env(.035,.002,40),t0+i/r+.01*(i%3),g*(.7+.3*(i%2)))

def fire(d,g0=1):n=noise(d,120,1800)*env(d,.05,1.2/d);t=tt(d);return n*(.7+.3*np.sin(2*np.pi*11*t)*np.sin(2*np.pi*3.7*t))*g0
def blub(f=140):return sweep(f,f*2.2,.12)*env(.12,.02,8)
def roar(d=1.6,f=52):t=tt(d);return np.tanh(3*np.sin(2*np.pi*np.cumsum(f*(1+.25*np.sin(2*np.pi*1.3*t)))/sr)+.5*np.sin(2*np.pi*f*2.02*t))*np.hanning(len(t))*.6
def coo(f=700):t=tt(.32);return np.sin(2*np.pi*np.cumsum(f+260*np.sin(np.pi*t/.32))/sr)*np.hanning(len(t))
# ---- lava world: bubbles under every outdoor scene
import random;random.seed(4)
t0=.2
while t0<W('But inside the')-.3:
    add(fx,blub(random.choice([110,140,180])),t0,.05);t0+=random.uniform(.35,.9)
add(fx,fire(2.2),.0,.10);add(fx,fire(1.2),W("It's just lava")-.1,.28)
x=W('So we live on');add(fx,whoosh(1.2),x,.16)
x=W('We get to school',-1)+.05;add(fx,popx(260),x-.75,.2);add(fx,sweep(180,900,.3)*env(.3,.01,5),x,.3);thud(x,.6);add(fx,whoosh(.8),x+.02,.4);add(fx,sweep(1300,500,.7)*env(.7,.05,3),x+.1,.07)
x=W('Nobody has ever')-.12
for i in range(6):add(fx,sweep(1200,300,.5)*env(.5,.1,2),x+.05+i*.27,.05);thud(x+.67+i*.27,.35)
add(fx,bell(1568,.6),W('Nobody has ever',-1)+.1,.16)
for i in range(5):add(fx,popx(240+20*(i%2)),W('The only rule')+i*.42,.07)
x=W('Once, I dropped')-.12+.75;add(fx,sweep(1500,220,.9)*env(.9,.03,1.6),x,.14);add(fx,fire(.5),x+.85,.3)
x=W('It came back')-.12;add(fx,sweep(300,1300,.5)*env(.5,.2,2),x,.1);ding(x+.62,(84,),.25);thud(x+.92,.25)
x=W('But every year');add(fx,sweep(60,130,2.0)*np.hanning(int(2.0*sr)),x,.3);add(fx,fire(2.1),x,.2)
for i in range(6):add(fx,bell(700+i*70,.12),x+.15+i*.32,.09)
x=W('The mayor says');add(fx,fire(2.8),x-.1,.22);add(fx,bell(1900,.2),W('The mayor says',-1)+.05,.07);add(mu,bass(m(38),.9),W('His chair',-1)+.05,.6)
x=W('My grandma lost')-.12+.95;add(fx,noise(.35,200,2400)*env(.35,.003,8),x,.45);add(fx,sweep(400,70,.6)*env(.6,.02,3),x,.2);add(fx,fire(.6),x+.5,.25)
x=W('She says she')+.8
for i,n in enumerate((64,67,71,76)):add(mu,pluck(m(n),.9),x+i*.07,.5)
ding(x+.1,(88,),.2)
add(fx,popx(500),W('My name is Nia')+.15,.2);x=W('and this is my',-1);add(fx,popx(180),x,.35);thud(x+.02,.25)
ding(W('I found Doug')+.35,(79,83,86,91),.2);x=W("That's also when");add(fx,sweep(45,110,1.7)*np.hanning(int(1.7*sr)),x+.35,.5);add(fx,fire(1.6),x+.4,.3)
x=W('Nobody thought')+.75
for i,n in enumerate((63,60)):add(mu,pluck(m(n),.7),x+i*.18,.5)
x=W('Doug is a very')
for i,n in enumerate((67,67,67,72)):add(mu,pluck(m(n),.8),x+[0,.14,.28,.42][i],.55)
for i in range(14):add(fx,noise(.025,900,5000)*env(.025,.001,60),x+.2+i*.1,.10)
add(fx,noise(1.1,3000,9000)*env(1.1,.05,1),W("He's always warm")-.05,.09);x=W('He hums at')
for i,n in enumerate((60,64,62,67)):t=tt(.3);add(fx,np.sin(2*np.pi*m(n)*t+.6*np.sin(2*np.pi*5*t))*np.hanning(len(t)),x+i*.27,.16)
x=W('And he keeps')
for i in range(12):add(fx,noise(.05,90,500)*env(.05,.005,30),x+i*.17,.35)
steps(W('I always put'),1.4,2.6,.25)
x=W('But last night, the');add(fx,fire(2.5),x,.2)
for i in range(3):thud(x+1.4+i*.2,.25)
x=W('I went to yell');add(fx,hornx(.35),W('I went to yell',-1)+.45,.10)
for i in range(3):add(fx,noise(.35,200,1200)*np.hanning(int(.35*sr)),W('My boat was')+i*.5,.2)
x=W('They were cooked')-.12
for i in range(24):add(fx,popx(480+37*(i%7)),x+.15+i*.06,.16)
add(mu,bass(m(35),1.0),x+.5,.6)
# ---- volcano
x=W('But inside the');add(fx,whoosh(1.4),x-.1,.2)
for i in range(4):add(fx,blub(700+60*i),x+.5+i*.6,.04)
for i,n in enumerate((84,88,91,88,84,79)):add(mu,bell(m(n),.7),W('There was a tiny')+i*.4,.10)
x=W('And a dragon')-.12
for j in(.2,1.0):add(fx,boom(1.5),x+j,1.0);add(fx,noise(.8,40,300)*env(.8,.01,4),x+j,.5)
add(fx,roar(1.8),x+.3,.45)
x=W('She was crying');add(fx,roar(1.0,78),x-.05,.18)
for i in range(8):add(fx,blub(260+30*(i%3)),x+.1+i*.3,.14)
for i,n in enumerate((76,74,71,69,67)):add(mu,pluck(m(n),1.4),W('She had lost')+i*.42,.4)
f=W('Then, Doug',-1)+.12
for i in range(3):add(fx,coo(500+i*140),f-.45+i*.13,.10)
add(fx,noise(.3,700,6000)*env(.3,.003,12),f,.4);add(fx,fire(.6),f,.5);add(fx,sweep(900,300,.2)*env(.2,.003,9),f,.25)
x=W("Rocks don't")+.45;add(mu,bass(m(36),.8),x,.6);add(mu,bass(m(35),1.0),x+.18,.6)
for i in range(7):add(fx,noise(.04,1500,8000)*env(.04,.001,45),W('Doug cracked')-.05+i*.13,.35)
x=W('Doug was never')-.1;add(fx,popx(420),x,.5);ding(x+.05,(76,79,83,88),.25);add(fx,coo(820),x+.45,.22);add(fx,coo(950),x+.85,.2)
x=W('The dragon stopped');ding(x+.45,(72,76,79,84,88),.22);add(fx,coo(900),x+.7,.16);add(fx,roar(.8,90),x+.6,.12)
x=W('And the lava turned');add(fx,whoosh(1.6),x+.1,.35);add(fx,np.concatenate([bell(m(n),.12)*.8 for n in(72,74,76,79,81,84,86,88,91,93)]),x+.25,.14)
# ---- the new floor
steps(W('For the first')+.7,.9,4,.2)
for i in range(4):add(fx,sweep(300,620,.16)*env(.16,.01,8),W('Nobody knew')+i*.4,.10)
x=W('The mayor fell')-.12;thud(x+.46,.8);thud(x+1.16,.9);add(fx,sweep(700,200,.2)*env(.2,.01,6),x+.3,.12);add(fx,sweep(700,200,.2)*env(.2,.01,6),x+1.0,.12)
x=W('Doug still visits')
for i in range(6):add(fx,whoosh(.14),x+i*.17,.12)
add(fx,coo(880),x+1.35,.18);x=W('He makes the')-.12;add(fx,fire(.6),x+.28,.5);ding(x+.85,(84,),.25)
ding(W('And this morning',-2)-.05,(79,86),.16)
for i in range(12):add(fx,noise(.02,2500,9000)*env(.02,.001,70),W('This one is')+i*.09,.10)
x=W('And it just');add(fx,noise(2.6,300,1500)*np.hanning(int(2.6*sr)),x-.1,.16)
for i,n in enumerate((96,91,98,93,100)):add(mu,bell(m(n-12),1.0),x+i*.3,.09)
add(fx,roar(1.9,42),x+.75,.6);add(fx,boom(1.6),x+.9,.9)
# ---- music
def bed(t0,t1,ch,B=60/104/2,g=1,pat=(0,2,1,2,3,2,1,2),beat=0,oct=12):
    n=0
    while t0+n*B<t1-.05:
        k=ch[(n//8)%len(ch)];p=pat[n%len(pat)];T0=t0+n*B
        if p is not None:add(mu,pluck(m(k[p%3]+12*(p//3)+oct),.6),T0,.3*g)
        if n%8==0:d=min(8*B,t1-T0);add(mu,pad(k,max(d,.7)),T0,.22*g);add(mu,bass(m(k[0]-24),.8),T0,.4*g)
        if beat and n%4==0:add(mu,boom(.22),T0,.35*g)
        if beat and n%4==2:add(mu,noise(.08,900,6000)*env(.08,.002,25),T0,.10*g)
        if beat>1 and n%2==1:add(mu,noise(.03,5000,11000)*env(.03,.001,50),T0,.05*g)
        n+=1

A_=[(62,65,69),(58,62,65),(60,64,67),(57,60,64)];H_=[(65,69,72),(60,64,67),(62,65,69),(58,62,65)]
bed(0,W('The mayor says')-.1,A_,60/126/2,1.0,beat=1)
bed(W('The mayor says'),W('His chair')+1.2,H_,60/84/2,.8,pat=(0,None,2,None,1,None,2,None))
bed(W('My grandma lost'),W("That's also when")-.05,H_,60/112/2,1.0,beat=1)
add(mu,pad((38,45,50),W('Nobody thought')-W("That's also when")+.6),W("That's also when"),.8)
bed(W('Doug is a very')+.6,W('But last night, the')-.1,H_,60/112/2,.95,beat=1)
add(mu,pad((38,41,45),W('So I did')-W('But last night, the')),W('But last night, the'),.9)
bed(W('So I did'),W('But inside the')-.1,[(62,65,69),(65,69,72),(58,62,65),(60,64,67)],60/138/2,1.15,beat=2)
add(mu,pad((50,57,62),W('There was a tiny')-W('But inside the')),W('But inside the'),.8)
add(mu,pad((60,64,67,72),W('And a dragon')-W('There was a tiny')),W('There was a tiny'),.6)
add(mu,pad((38,41,45),W('She was crying')-W('And a dragon')),W('And a dragon'),.9)
add(mu,pad((57,60,64),W('Then, Doug')-W('She was crying')),W('She was crying'),.8)
bed(W('The dragon stopped')+.5,W('And this morning')-.1,[(60,64,67),(65,69,72),(57,60,64),(67,71,74)],60/120/2,1.15,beat=2)
add(mu,pad((60,64,67),W('And it just')-W('And this morning')),W('And this morning'),.6);add(mu,pad((45,52,57,60),2.4),W('And it just'),.95)
exec(S4[S4.index("v,_=sf.read"):]+"\n")
