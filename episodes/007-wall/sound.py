S4=open('../../kit/sound_base4.py').read();exec(S4[:S4.index("for c in('My sister'")])
CH=[(' '.join(w[0] for w in c['w']),c['w']) for c in T['ch']]
def W(s,k=0):
    h=[w for x,w in CH if s in x];assert len(h)==1,(s,len(h));return h[0][k][1]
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
# ---- opening
for t in(.5,1.6,22.6,24.2):add(fx,gull(),t,.05)
add(fx,clang(420,1.2),W('made of metal',-1)+.42,.12);add(fx,popx(300),W('Nobody',-2),.2)
a=W('Every night,') if len([1 for x,w in CH if 'Every night,' in x])==1 else CH[5][1][0][1]
for i in range(4):add(fx,bell(1300 if i%2 else 1000,.06),a+.05+i*.4,.08)
add(fx,clang(233,2.2),W('at exactly',-1)-.02,.16)
c=W('It goes',-1)+.06;click(c);add(fx,sweep(420,40,.8)*env(.8,.01,3),c+.05,.18)
b=W('And then')
for j in(0,.42):add(fx,boom(1.3),b+.32+j,1.0);add(fx,clang(95,1.8),b+.32+j,.28);add(fx,noise(.5,60,500)*env(.5,.004,7),b+.32+j,.5)
g=W('something looks');t=tt(1.6);add(fx,np.tanh(3*np.sin(2*np.pi*np.cumsum(np.linspace(38,58,len(t)))/sr))*np.hanning(len(t))*.6,g-.2,.5);add(fx,noise(1.6,80,420)*np.hanning(int(1.6*sr)),g-.2,.3)
h=W('We call',-1)
# ---- town life
x=W('When the horn');add(fx,hornx(.95),x+.05,.2);add(fx,hornx(.5),x+1.05,.12)
def steps(t0,d,r,g):
    for i in range(int(d*r)):add(fx,noise(.035,200,1800)*env(.035,.002,40),t0+i/r+.01*(i%3),g*(.7+.3*(i%2)))
steps(W('you have thirty'),2.0,14,.12);x=W('My grandma only');steps(x,1.85,17,.16);add(fx,sweep(300,1500,.5)*env(.5,.05,3),x-.05,.07);add(fx,whoosh(.7),x+.2,.16);ding(W('My grandma only',-1)+.3,(88,),.2)
add(fx,popx(500),W('My name is Milo')+.15,.2);add(fx,cluck(),W('and this is my',-1)+.05,.2);add(fx,cluck(460),W('and this is my',-1)+.55,.16)
k=W("Kevin isn't",-1);steps(W("Kevin isn't"),1.6,13,.08);add(fx,sweep(1400,500,.4)*env(.4,.02,3),k-.5,.12);click(k-.09,.6)
for i,n in enumerate((45,45,48,50)):add(mu,bass(m(n-12),1.6),k-.08+i*.11,.8);add(mu,pluck(m(n+12),.6),k-.08+i*.11,.35)
for i in range(3):add(fx,bell(980,.12),W('The doctor says')+.3+i*.45,.09)
x=W('is the hand');add(fx,sweep(900,70,1.1)*np.minimum(1,tt(1.1)/.4),x-.6,.1);add(fx,boom(1.5),x+.4,1.0);add(fx,noise(.7,50,400)*env(.7,.01,5),x+.4,.5)
grab(W('Every night, it')-.12+.75,1.0);x=W('Last week,')-.12+.85;grab(x,.8);add(fx,noise(.5,150,2500)*env(.5,.005,6),x,.4);x=W('The week before')-.12+1.0;grab(x,1.0);add(fx,sweep(500,1100,.35)*env(.35,.03,4),x+.1,.12)
x=W('The mayor came');add(fx,sweep(900,250,.5)*env(.5,.05,2),x-.1,.12);thud(x+.42,.5)
add(fx,bell(1568,.5),W('He was wearing',-2),.18)
x=W("He won't talk")+.45
for i,n in enumerate((70,69,68,67)):add(mu,pluck(m(n-12),.5),x+i*.16,.5)
add(fx,sweep(320,70,.5)*env(.5,.01,3),x,.25)
x=W('We have a giant')
for i in range(4):thud(x+.1+i*.22,.45);add(mu,pluck(m(48+[0,4,7,12][i]),.7),x+.1+i*.22,.5)
x=W("It's four guys",-1);add(fx,sweep(500,200,.25)*env(.25,.03,4),x-.25,.15);add(fx,clang(700,.4),x+.04,.14)
x=W('The ladder is')
for i,(o,n) in enumerate(((.15,72),(.5,76))):add(fx,popx(500+i*200),x+o,.4);add(mu,pluck(m(n),.6),x+o,.6)
for i,n in enumerate((60,59,58,55)):add(mu,pluck(m(n),.7),W('The ladder is',-1)+.2+i*.09,.35)
x=W('the hand took',2);grab(x-.05,.9);add(fx,squawk(),x+.75,.13)
# ---- climb
x=W('I climbed')
for i in range(9):add(fx,clang(520+40*(i%2),.25),x+i*.33,.07);add(fx,noise(.05,300,2000)*env(.05,.002,30),x+i*.33,.12)
add(fx,bell(784,.7),W('It took me six')+.05,.15);add(fx,bell(622,.9),W('It took me six')+.3,.15)
x=W('I brought a fork',-1);add(fx,bell(2637,1.0),x-.05,.2);add(fx,bell(3951,.8),x+.02,.12)
# ---- bedroom
x=W('It was a bedroom')
for i,n in enumerate((60,64,67,71,74,79)):add(mu,pluck(m(n),1.4),x-.1+i*.07,.5)
click(W('Our sun was',-1)-.02,.7);click(W('Our sun was',-1)+.14,.5)
for i in range(4):add(fx,bell(m(84+[0,4,7,11][i]),.5),W('Our sky was',-1)-.2+i*.07,.08)
x=W('It was a cookie',-2)
for i,n in enumerate((67,72,76)):add(mu,pluck(m(n),1.2),x+i*.1,.55)
add(fx,clang(180,1.6),x,.2);add(fx,clang(210,1.0),W('The kind that',3),.12)
add(fx,np.concatenate([noise(.12,300,1500)*env(.12,.02,8)]*2),W('and a tube',-1),.25);thud(W('He was fixing')+.63,.3);ding(W('He was fixing')+.7,(79,84),.2)
add(fx,cluck(),W('Kevin had a')+.55,.2);ding(W('Kevin had a',-1),(84,88),.12)
for i in range(4):add(fx,popx(420+80*i),W('He was taking')+.2+i*.22,.12)
x=W('Then he saw',-1);add(fx,sweep(300,620,.25)*env(.25,.02,4),x-.2,.16)
for i in range(6):add(fx,clang(1900,.12),W('I held up',2)+i*.09,.05)
x=W('He gave me',-1);add(fx,popx(520),x-.15,.4);ding(x-.05,(79,84,88),.25);add(fx,cluck(560),x+.6,.15)
# ---- ending
x=W('Gary still')-.12+.8;grab(x,1.0);add(fx,sweep(700,1200,.3)*env(.3,.03,4),x+.2,.08)
ding(W('we leave him',-1),(76,79),.18);x=W('My grandma asked',-1)-.35;thud(x,.35);ding(x+.05,(79,83,86),.22)
for i in range(6):add(fx,bell(1300 if i%2 else 1000,.06),W('while Gary was')-.8+i*.4,.07)
x=W('Something was')
for j in(-.75,-.1,.45):add(fx,boom(1.6),x+j,.9);add(fx,noise(.8,40,260)*env(.8,.02,4),x+j,.5)
t=tt(1.9);add(fx,np.tanh(3*np.sin(2*np.pi*np.cumsum(np.linspace(34,62,len(t)))/sr))*np.hanning(len(t))*.6,x-.2,.55);add(fx,popx(700),W('Something was',-1)+.14,.22)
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
C_=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)];D_=[(57,60,64),(53,57,60),(50,53,57),(52,56,59)]
bed(0,c,C_);add(mu,pad((38,45,50),W('We call')-c+.1),c+.25,.8)
for x,dd in((62,0),(66,.18),(69,.36),(74,.54)):add(mu,pluck(m(x),1.2),h+dd-.02,.5)
add(mu,pad((50,57,62,66),1.5),h-.05,.5)
bed(W('you have thirty'),W('My name is Milo')-.12,D_,60/150/2,.95,beat=2)
bed(W('My name is Milo')-.05,W("Kevin isn't",-1)-.55,C_,g=1,beat=1);bed(k+.5,W('But the real')-.1,C_,g=.9)
x0=W('But the real');add(mu,pad((38,41,45),W('Every night, it')-x0),x0,.9);bed(W('Every night, it')-.1,W('The mayor came')-.12,D_,60/118/2,.95,beat=1)
bed(W('The mayor came'),W("He won't talk")+.3,C_,60/84/2,.8,pat=(0,None,2,None,1,None,2,None))
bed(W("We have a giant")+1.05,W('The ladder is',-1)+.1,[(55,59,62),(60,64,67)],60/120/2,1,beat=2)
x0=W('And last night,') if 0 else W('the hand took')-.95;add(mu,pad((45,48,52),2.6),x0,.7)
bed(W('So I did'),W('And on the other')-.1,[(57,60,64),(60,64,67),(53,57,60),(55,59,62)],60/132/2,1.15,beat=2)
add(mu,pad((60,64,67,71),W('It was a bedroom')-W('And on the other')),W('And on the other'),.6)
W_=[(60,64,67),(55,59,62),(57,60,64),(53,57,60)];bed(W('It was a bedroom')+.4,W('Then he saw')-.1,W_,60/92/2,1.05)
add(mu,pad((57,60,63),W('He gave me')-W('Then he saw')+.5),W('Then he saw'),.7);bed(W('He gave me',-1)-.1,W('while Gary was')-.9,W_,60/100/2,1.1,beat=1)
x0=W('while Gary was')-.85;bed(x0,W('I looked out')-.1,D_,60/92/2,.75,pat=(0,None,2,None,1,None,2,None));add(mu,pad((38,45,51),W('Something was')-W('I looked out')+1.7),W('I looked out'),.95)
exec(S4[S4.index("v,_=sf.read"):]+"\n")
