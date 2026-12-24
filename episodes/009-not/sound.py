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

nots=[w[0][1] for x,w in CH if x=='Not.'];assert len(nots)==3
def shing(f=2600,d=.7):t=tt(d);return sum(a*np.sin(2*np.pi*f*r*t) for r,a in((1,1),(1.51,.6),(2.23,.4)))*np.exp(-t*6)*np.minimum(1,t/.004)
def power(d=1.0,f=70):t=tt(d);return np.tanh(2.2*np.sin(2*np.pi*np.cumsum(f*(1+1.6*t/d))/sr)+.6*np.sin(2*np.pi*np.cumsum(f*3*(1+1.6*t/d))/sr))*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.2)
def nope(t0,g=1):
    t0=t0+.36;g=g*.8;add(fx,np.sin(2*np.pi*np.cumsum(np.linspace(900,60,int(.45*sr)))/sr)*env(.45,.003,4),t0,.45*g);add(fx,boom(1.4),t0+.02,1.0*g);add(fx,whoosh(.9),t0+.08,.35*g);add(fx,bell(m(50),1.4),t0,.25*g)
def spark(t0,ns,g=.14):
    for i,n in enumerate(ns):add(fx,bell(m(n),.5),t0+i*.06,g)
def crowd(t0,d,g=.12):n=noise(d,300,2600);t=tt(d);add(fx,n*np.hanning(len(t))*(.7+.3*np.sin(2*np.pi*7*t)),t0,g)
# ---- school
for i in range(5):add(fx,whoosh(.7),.15+i*.42,.13)
x=W('you turn the');[click(x+.1+i*.13,.28) for i in range(5)];add(fx,popx(300),W('and you get')+.38,.35);spark(W('and you get')+.42,(76,80,83,88))
x=W('That word is')+.18;add(fx,power(.9,90),x,.12);spark(x,(72,76,79,84,88,91),.13)
x=W('Forever');add(fx,sweep(900,250,.4)*env(.4,.02,3),x,.10);thud(x+.32,.3);add(mu,bass(m(38),.7),x+.4,.5)
x=W('Ruby got')+.3;add(fx,fire(.8),x,.5);spark(x+.08,(79,83),.18)
x=W('Omar got')+.33;add(fx,power(.5,50),x,.3);thud(x+.35,1.0);spark(x+.08,(67,71),.18)
x=W('Kai got')+.3;add(fx,shing(),x,.16);spark(x+.1,(81,86),.12)
x=W('He has a')
for i in range(12):add(fx,shing(2200+120*(i%5),.35),x+i*.06,.05)
x=W('One kid got')+.3;[add(fx,blub(200+40*i),x+i*.09,.22) for i in range(4)];ding(W("He's actually")+.1,(76,79,84,88),.2);crowd(W("He's actually"),1.3,.12)
x=W('I got Win')+.3;add(fx,power(.7,110),x,.2);spark(x,(72,76,79,84,88,91,96),.15);ding(W('So, I win'),(79,84),.22)
steps(W('Races'),.7,9,.4);crowd(W('Races'),.8,.2);add(fx,popx(700),W('Races')+.28,.3)
x=W('Tests');add(fx,noise(.2,900,6000)*env(.2,.01,10),x-.05,.2);ding(x+.12,(84,),.22)
x=W('Staring contests');[add(fx,popx(210),x+i*.35,.10) for i in range(4)];add(fx,bell(1300,.3),x+1.2,.12)
steps(W('Then, there'),1.5,1.8,.3)
x=W('Theo got Not')+.42;add(fx,popx(260),x,.3);add(mu,pluck(m(57),.8),x+.1,.5);add(mu,pluck(m(56),.9),x+.32,.5)
for i in range(3):add(fx,popx(480+80*i),W('Not what?')+i*.16,.2)
x=W('They scanned');add(fx,sweep(500,1400,.6)*np.hanning(int(.6*sr)),x+.1,.10);add(fx,sweep(1400,500,.6)*np.hanning(int(.6*sr)),x+.7,.10)
x=W('It said zero',-1);[add(fx,sweep(f,f*.97,.22)*env(.22,.01,4),x+.1+i*.22,.16) for i,f in enumerate((420,330))]
x=W('They moved');add(fx,noise(1.0,90,500)*np.hanning(sr),x,.5);thud(x+1.0,.3)
x=W('He just took')
for i in range(11):add(fx,noise(.05,1800,6000)*env(.05,.01,30),x+i*.1,.12)
# ---- tournament
x=W('Then came the');add(fx,hornx(.4),x-.05,.09);add(fx,hornx(.8),x+.42,.11);crowd(x,2.6,.26);add(fx,boom(1.2),x,.6);crowd(W('One hundred'),1.3,.16)
spark(W('One crown'),(84,88,91,96),.13);[add(fx,clang(900+150*i,.4),W('I already had')+.1+i*.22,.06) for i in range(3)]
x=W('She said, Fire',-1);add(fx,power(.5,60),x-.35,.2);add(fx,fire(2.4),x,.9);add(fx,boom(1.2),x,.7);add(fx,fire(2.0),W('The whole arena'),.45)
nope(nots[0]);x=W('And there was');add(fx,noise(.9,3000,9000)*env(.9,.03,3),x-.1,.10);add(fx,popx(200),x+.9,.2)
x=W("He'd known");add(fx,noise(.95,900,7000)*np.minimum(1,np.linspace(6,0,int(.95*sr))),x-.05,.12);nope(x+.83,.3);spark(x+1.05,(84,88,91),.1)
x=W('Omar said',-1);add(fx,power(.7,38),x-.1,.4);add(fx,boom(1.5),x+.3,1.1);crowd(x+.2,.8,.2)
nope(W('Theo said, Not',-1));add(fx,sweep(300,1500,.35)*env(.35,.02,3),W('Theo said, Not',-1)+.15,.15)
x=W('Omar is now');add(fx,sweep(900,1300,.12)*env(.12,.01,8),x+.2,.14);add(fx,sweep(1000,1500,.12)*env(.12,.01,8),x+.36,.14);[add(fx,blub(230),x+.8+i*.12,.16) for i in range(3)]
x=W('Kai dropped')
for i in range(26):add(fx,shing(1900+170*(i%7),.4),x+i*.07,.04)
add(fx,sweep(1800,300,.9)*env(.9,.2,1.2),x+1.15,.09);nope(nots[1])
x=W("They're spoons")
for i in range(16):add(fx,clang(1500+230*(i%5),.25),x+.05+i*.065,.035)
x=W('The soup kid')
for i in range(5):thud(x+.1+i*.35,.2)
ding(x+.1,(76,79,84,88,91),.2);crowd(x,1.2,.18)
# ---- the final
x=W('So the final');add(fx,power(1.4,45),x,.12);[add(mu,bass(m(33),.4),x+i*.42,.7) for i in range(4)]
x=W('I checked the');add(fx,bell(1500,.15),x+.3,.1);add(fx,bell(1500,.15),x+.7,.1)
x=W('It never said')+.35
for i in range(26):add(fx,sweep(700+i*45,760+i*45,.05)*env(.05,.004,20),x+i*.075,.09)
add(mu,bass(m(31),1.4),W('It just ran')+.3,.8)
x=W('I said, Win!',-1);add(fx,power(.55,80),x-.5,.25);add(fx,boom(1.3),x,.9);spark(x,(72,76,79,84,88,91,96),.17)
nope(W('He said, Not',-1),1.1);x=W('And I lost')
for i in range(3):add(fx,clang(700+140*i,.6),x+.55+i*.17,.12)
steps(W("I didn't even"),1.3,5,.25)
x=W('He said, good')
for i,n in enumerate((64,67,72)):add(mu,pluck(m(n),1.0),x+.1+i*.16,.5)
# ---- the headmaster
x=W('Then the headmaster');add(fx,boom(1.8),x+.1,1.0);add(fx,noise(1.2,40,220)*np.hanning(int(1.2*sr)),x,.7);add(fx,bell(m(38),2.0),x+.2,.3)
x=W('It was End',-1);add(fx,power(.5,36),x-.45,.3);add(fx,boom(2.0),x,1.2);add(fx,bell(m(33),2.4),x,.45)
x=W('First, the');add(fx,noise(1.4,200,1500)*np.hanning(int(1.4*sr)),x,.4)
x=W('Then the towers')
for i in range(9):add(fx,sweep(700-50*i,1500,.12)*env(.12,.01,9),x+i*.1,.12)
x=W('Then all the');add(fx,sweep(1200,90,1.1)*env(1.1,.05,1),x,.14)
x=W('He was just');[add(fx,noise(.12,1500,7000)*env(.12,.02,14),x+.2+i*.4,.12) for i in range(5)];add(mu,pluck(m(60),.8),x+1.6,.4);add(mu,pluck(m(58),1.0),x+1.85,.4)
for i in range(3):add(fx,noise(.12,500,2500)*env(.12,.02,14),W('but his voice')+i*.35,.10)
for i in range(4):add(fx,bell(m(74-i*3),.6),W("He'd used it")+i*.4,.10)
steps(W('So I did'),2.1,1.9,.3)
x=W('and I said, Win',-1);add(fx,power(.9,100),x-.6,.22);add(fx,boom(1.3),x,.8);spark(x,(72,76,79,84,88,91,96,100),.18)
x=W('He said, The End',-2);add(fx,boom(1.4),x,.6);add(fx,bell(m(45),1.6),x,.3)
x=W('And Theo said');add(fx,power(1.25,55),x,.2)
nope(nots[2],1.15);spark(nots[2]+.45,(72,76,79,84,88,91,96,100,103),.2);crowd(nots[2]+.4,1.2,.4);add(fx,hornx(.7),nots[2]+.35,.08)
# ---- music: our own school march, a minor battle theme, silence in the white void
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


S_=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)];F_=[(57,60,64),(53,57,60),(55,59,62),(52,56,59)]
bed(0,W('Then, there')-.1,S_,60/128/2,1.05,beat=1)
bed(W('Then, there'),W('Then came the')-.1,[(57,60,64),(62,65,69)],60/96/2,.75,pat=(0,None,2,None,1,None,2,None))
bed(W('Then came the'),W('Theo looked')-.05,F_,60/146/2,1.15,beat=2)
bed(W('And there was'),W('Omar said')-.1,S_,60/104/2,.8,pat=(0,None,2,None,1,None,2,None))
bed(W('Omar said'),nots[1]-.35,F_,60/146/2,1.15,beat=2)
bed(W("They're spoons"),W('So the final')-.1,S_,60/128/2,1.0,beat=1)
add(mu,pad((45,52,57),W('I said, Win!')-W('So the final')),W('So the final'),.9)
add(mu,pad((57,60,64),W('Then the headmaster')-W('And I lost')),W('And I lost'),.7)
add(mu,pad((33,45,51),W('He was just')-W('Then the headmaster')),W('Then the headmaster'),1.0)
add(mu,pad((60,64,69),W('So I did')-W('Theo opened')),W('Theo opened'),.45)
add(mu,pad((60,64,67,71),W('The headmaster smiled')-W('So I did')),W('So I did'),.8)
add(mu,pad((57,64,69),nots[2]-W('And Theo said')),W('And Theo said'),.6)
add(mu,pad((60,64,67,72,76),1.3),nots[2]+.3,1.2)
exec(S4[S4.index("v,_=sf.read"):]+"\n")
