S9=open('../ep9/sound.py').read()
exec(S9[:S9.index("nots=[w[0][1]")])
exec(S9[S9.index("def shing"):S9.index("def nope")]);exec(S9[S9.index("def spark("):S9.index("# ---- school")])
def m(n):return 440*2**((n-69)/12)
HS=[w for x,w in CH if x.startswith('Huss')];H3=[HS[0],HS[1],HS[3]];HF=HS[2][0][1]
def smack(t0,g=1):add(fx,noise(.12,300,5000)*env(.12,.001,26),t0,.55*g);add(fx,sweep(220,50,.35)*env(.35,.002,9),t0,.9*g);add(fx,boom(.9),t0+.01,.7*g)
def crumble(t0,d=1.2,g=.5):
    add(fx,noise(d,60,900)*env(d,.01,2.4),t0,g)
    for i in range(12):add(fx,noise(.06,200,1800)*env(.06,.002,30),t0+.12+i*d/14+.02*(i%3),g*.35)
def yell(f=900):return bark(f)
def moos(d=.9,f=150):t=tt(d);x=sum(np.sin(2*np.pi*k*np.cumsum(f*(1+.18*np.sin(np.pi*t/d)))/sr)/k for k in(1,2,3,4,5));return x*np.minimum(1,t/.12)*np.minimum(1,(d-t)/.2)*.5
def ring(t0):
    for i in range(2):add(fx,(np.sin(2*np.pi*440*tt(.35))+np.sin(2*np.pi*480*tt(.35)))*np.hanning(int(.35*sr)),t0+i*.45,.07)
def fly(t0,d=.8,g=.2):add(fx,sweep(1700,260,d)*env(d,.03,1.5),t0,g*.45);add(fx,whoosh(d),t0,g)
def slurp(t0):add(fx,noise(.4,900,3500)*np.hanning(int(.4*sr))*(.6+.4*np.sin(2*np.pi*22*tt(.4))),t0,.18)
def charge(t0,d,g=.3):add(fx,power(d,45),t0,g);add(fx,sweep(180,1500,d)*np.linspace(.05,1,int(d*sr)),t0,g*.28)
# ---- the villain
x=W('In this town');add(fx,power(1.6,40),x+1.05,.35);smack(x+1.0,1);crumble(x+1.05,1.5,.6)
x=W('His name was');add(mu,bass(m(28),1.3),x+.6,.9);add(fx,boom(1.4),x+.62,.8)
for l in('He punched the bank','He punched the school'):smack(W(l)+.34,1.1);crumble(W(l)+.4,.8,.7)
for i in range(6):add(fx,clang(1200+170*i,.4),W('He punched the bank')+.5+i*.07,.05)
x=W('He punched Tuesday');smack(x+.42,1);fly(x+.5,.6,.2)
x=W('Now we just');add(mu,pluck(m(64),.6),x+.3,.4);add(mu,pluck(m(60),.8),x+.6,.4)
steps(W('The army came'),.8,16,.5);add(fx,hornx(.5),W('The army came')-.05,.09);steps(W('The army left'),1.0,24,.6);add(fx,sweep(500,1400,.5)*env(.5,.05,2),W('The army left')+.1,.10)
x=W('So I stepped');add(fx,whoosh(.4),x,.2);add(fx,shing(),x+.5,.12)
x=W('I threw my');f=wat('I threw my',3)+.04 if 'wat' in globals() else x+.7
f=[w for q,w in CH if q.startswith('I threw my')][0][3][1]+.04;charge(f-.5,.5,.25);smack(f,1.2)
x=W('He asked if');add(fx,popx(500),x+.27,.3);add(fx,drip(900),x+.6,.14);add(fx,drip(1100),x+.95,.14)
x=W('Then he flicked');add(fx,popx(1200),x+.45,.4);smack(x+.47,.8);fly(x+.5,.8,.25)
x=W('I landed in');fly(x-.1,.45,.15);smack(x+.37,.8);crumble(x+.4,.6,.3)
# ---- training
x=W("That's when I");add(fx,noise(1.2,300,1500)*np.hanning(int(1.2*sr)),x,.12);charge(x+.75,.35,.2);add(fx,shing(),x+.95,.16)
for n,h in enumerate(H3):
    for k,w in enumerate(h):a=w[1]+.17;smack(a,[.45,.42,.45][n]);add(fx,whoosh(.25),a-.15,.2)
x=H3[0][2][1];add(fx,clang(180,.6),x+.05,.12);add(fx,noise(.5,100,700)*env(.5,.003,8),H3[1][1][1]+.2,.25)
x=W('I carried a cow');add(fx,moos(),x+.35,.20);steps(x,1.4,3,.4)
x=W('Every day, the')
for i in range(4):add(fx,sweep(260-30*i,620-90*i,.18)*env(.18,.01,8),x-.08+i*.4,.16);thud(x+i*.4,.25+.2*i)
add(fx,moos(.8,80),x+.85,.3);add(fx,moos(.4,150),H3[2][2][1]+.45,.16)
x=W('I punched a waterfall');add(fx,noise(2.2,300,5000)*np.minimum(1,np.linspace(8,0,int(2.2*sr))),x-.05,.16)
for i in range(3):smack(x+i*.14,.4)
smack(x+.54,1.2);add(fx,noise(.8,400,6000)*env(.8,.01,4),x+.55,.45);y=[w for q,w in CH if q.startswith('I punched a waterfall')][0][-1][1];add(fx,sweep(420,300,.25)*np.hanning(int(.25*sr)),y,.14);add(fx,sweep(320,220,.35)*np.hanning(int(.35*sr)),y+.25,.14)
x=W('One hundred days')
for i in range(12):add(fx,noise(.02,2000,8000)*env(.02,.001,60),x+i*.09,.10)
y=[w for q,w in CH if q.startswith('One hundred')][0][-2][1];spark(y,(76,80,83,88,92),.2);spark(W('It was a really')+.3,(83,88,95),.14)
# ---- revenge
x=W('I came back');add(fx,power(1.2,50),x,.18);steps(x,1.2,2.6,.6)
x=W('I hit him a')
for i in range(17):smack(x+i*.082,.34+.1*(i%3==0))
x=W('He was asleep');[add(fx,noise(.42,90,520)*np.hanning(int(.42*sr)),x+i*.62,.5) for i in range(2)]
x=W('He sneezed');add(fx,noise(.5,400,2500)*np.linspace(.02,1,int(.5*sr)),x-.0,.18);add(fx,noise(.6,300,7000)*env(.6,.003,7),x+.53,.75);smack(x+.54,.8);fly(x+.56,1.1,.3)
x=W('So I called');ring(x+.15)
x=W('Zoku.');smack(x+.0,.9);add(fx,power(.8,70),x,.28);spark(x,(64,71,76,83),.16)
x=W('He showed up');fly(x,.55,.2);smack(x+.54,1.2);crumble(x+.6,.7,.4)
x=W('He was still');slurp(x+.05);slurp(x+.65);[add(fx,popx(400),x+.45+i*.12,.08) for i in range(2)]
for l,d in(('They fought through the mountains',1.3),('They fought on the moon',1.1),('They fought through a wedding',1.25)):
    x=W(l)
    for i in range(int(d/.135)):smack(x+i*.135,.42+.2*(i%4==0))
    add(fx,whoosh(.4),x-.1,.3)
crumble(W('They fought through the mountains')+.3,1,.7);crowd(W('They fought through a wedding'),1.2,.3);add(fx,bell(m(76),.8),W('They fought through a wedding'),.12)
x=W('The bride said');add(fx,popx(600),x+.47,.3);crowd(x+.5,.9,.25)
x=W('Then Zoku');charge(x,2.35,.42);[add(fx,boom(.5),x+.4+i*.32,.3+.08*i) for i in range(6)]
x=W('Everything went');add(fx,boom(2.4),x-.05,1.3);add(fx,noise(1.4,80,6000)*env(1.4,.01,3),x-.05,.7);add(fx,np.sin(2*np.pi*3100*tt(1.6))*env(1.6,.3,2),x+.4,.03)
x=W('Kragg was still');add(fx,boom(1.8),x,.9);add(mu,bass(m(27),1.4),x,.8)
x=W("Zoku wasn't");add(mu,pluck(m(57),1.2),x+.1,.5);add(mu,pluck(m(53),1.4),x+.5,.5)
# ---- transformation
x=W('And something in');[add(fx,sweep(70,42,.2)*env(.2,.01,9),x+i*.62+j*.18,.5) for i in range(3) for j in range(2)]
y=[w for q,w in CH if q.startswith('My hair')][0][-1][1]+.02;charge(y-.7,.7,.3);smack(y,1.4);add(fx,power(1.0,80),y,.3);spark(y,(76,83,88,95,100),.2)
y=[w for q,w in CH if q.startswith('My eyes')][0][-1][1]-.08;add(fx,shing(3000,1.0),y,.24);add(fx,boom(1),y,.6)
y=[w for q,w in CH if q.startswith('Even my')][0][-1][1]-.03;add(fx,shing(3600,1.1),y,.26);spark(y,(88,92,95,100),.18);add(fx,boom(.8),y,.5)
x=W('Kragg threw');add(fx,roar(1.2,60),x,.35);add(fx,whoosh(.6),x+.4,.6)
x=W("I wasn't");add(fx,whoosh(.3),x-.05,.45);add(fx,shing(2400,.4),x,.12)
x=W('He threw a')
for i in range(12):add(fx,whoosh(.18),x+i*.09,.34)
x=W('I was finishing');slurp(x+.1);slurp(x+.65)
for i in range(12):add(fx,whoosh(.18),x+i*.09,.18)
x=W('Ultra Instinct');add(fx,power(1.2,60),x,.35);add(fx,boom(1.4),x,.9);spark(x,(64,71,76,83,88),.2)
x=W('I only needed');charge(x,1.55,.4)
smack(HF+.13,1.4);add(fx,boom(2.2),HF+.15,1.4);crumble(HF+.2,.7,.7);fly(HF+.25,.7,.3)
crowd(W('The town was'),1.4,.4);spark(W('The town was')+.2,(72,76,79,84,88),.16);add(fx,sweep(700,300,.5)*env(.5,.03,3),W('There was no town')+.1,.10);spark(W('but it was')+.2,(84,88,91),.16)
x=W('And Kragg?');add(fx,bell(m(96),.8),x+.3,.22)
x=W('He landed in');fly(x-.1,.45,.2);smack(x+.37,1.2);crumble(x+.4,.7,.5)
x=W("That's when he");[add(fx,sweep(520,420,.16)*np.hanning(int(.16*sr)),x+.1+i*.28,.09) for i in range(3)];charge(x+.8,.4,.2)
# ---- music: our own battle theme
kick=lambda:sweep(150,42,.24)*env(.24,.002,12);snare=lambda:noise(.16,900,7000)*env(.16,.001,18)+sweep(240,160,.16)*env(.16,.001,20)*.6;hat=lambda:noise(.04,6000,12000)*env(.04,.001,50)
def saw(f,d):t=tt(d);x=sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,9));return np.tanh(1.6*x)*np.minimum(1,t/.006)*np.exp(-t*3.2)*np.minimum(1,(d-t)/.02)
def lead(f,d):t=tt(d);p=2*np.pi*f*t+.18*np.sin(2*np.pi*5.5*t)*np.minimum(1,t/.15);x=sum(np.sin(k*p)/k for k in(1,3,5,7));return x*np.minimum(1,t/.012)*np.minimum(1,(d-t)/.05)*np.exp(-t*1.1)
def battle(t0,t1,root,bpm=150,g=1,mel=None,full=1,half=0):
    s=60/bpm/4;n=0
    while t0+n*s<t1-.04:
        T0=t0+n*s;k=n%16;r=root[(n//16)%len(root)]
        if k in(0,3,6,8,11,14):
            d=min(s*2.4,t1-T0)
            add(mu,saw(m(r),d),T0,.17*g);add(mu,saw(m(r+7),d),T0,.11*g);add(mu,bass(m(r-12),d+.1),T0,.30*g)
        if full:
            if k in((0,8) if half else(0,4,8,10,12)):add(mu,kick(),T0,.62*g)
            if k in((8,) if half else(4,12)):add(mu,snare(),T0,.26*g)
            if k%2==0:add(mu,hat(),T0,.06*g)
        if mel:
            q=mel[n%len(mel)]
            if q:d=min(q[1]*s,t1-T0);add(mu,lead(m(q[0]),max(d,.08)),T0,.10*g)
        n+=1
def M(s):
    o=[]
    for x in s.split():
        p=x.split(':');o+=[(int(p[0]),int(p[1])) if p[0]!='-' else None]+[None]*(int(p[1])-1)
    return o
E1=M('76:3 79:3 83:2 81:3 79:3 78:2 76:6 74:2 71:8 72:3 76:3 79:2 78:3 76:3 74:2 76:12 -:4')
E2=M('88:4 86:2 83:2 86:3 88:3 91:2 90:6 86:2 83:8 84:3 88:3 91:2 93:3 91:3 90:2 88:12 -:4')
RT=[40,40,36,38]
at0=W("That's when I");rv=W('I came back');zk=W('Zoku.');wh=W('Everything went');hr=[w for q,w in CH if q.startswith('My hair')][0][-1][1]
add(mu,pad((40,47,52,55),1.1),0,.8);battle(W('In this town')+1.05,W('Now we just')-.05,[40,41],132,.85,half=1)
battle(W('The army came'),W('So I stepped')-.05,[40],150,.7);battle(W('So I stepped'),W('He asked if')-.05,RT,150,.95,E1)
add(mu,pad((52,57,60),W('Then he flicked')-W('He asked if')),W('He asked if'),.6)
add(mu,pad((45,52,57,60),at0-W('I landed in')+.6),W('I landed in')+.35,.6)
battle(at0+.9,W('It was a really')-.02,RT,150,1.05,E1);add(mu,pad((64,68,71,76),1.4),W('It was a really'),.9)
battle(rv,W('He was asleep')-.05,[40,41],140,.95,E1);battle(zk,W('He was still')-.05,RT,150,1.05,E2,full=1)
[add(mu,pluck(m(n),.5),W('He was still')+i*.18,.4) for i,n in enumerate((64,68,71,76,71,68,64))]
battle(W('They fought through the mountains')-.05,W('The bride said')-.05,RT,160,1.1,E2);add(mu,pad((60,64,67,72),.6),W('The bride said'),.7);battle(W('Then Zoku')-.05,wh-.1,[40,41,43,45],160,.95)
add(mu,pad((40,46,52),W("Zoku wasn't")-W('And when the')),W('And when the'),.9)
def piano(t0,ns,st,g=.42):
    for i,n in enumerate(ns):
        if n:add(mu,pluck(m(n),1.3),t0+i*st,g);add(mu,bell(m(n),1.2),t0+i*st,.05)
h=W('He handed me');piano(h,(64,71,76,79,78,71,74,76,72,67,64,71,69,64,60,59),.38);add(mu,pad((52,59,64,67),hr-.8-h),h,.6)
battle(hr,W('Kragg threw')-.05,[40,36],150,1.0,E2,half=1);battle(W('Kragg threw'),W('I was finishing')-.05,RT,165,1.15,E2);battle(W('I was finishing'),W('Ultra Instinct')-.05,[40],165,.75)
battle(W('Ultra Instinct'),W('I only needed')-.05,RT,150,1.1,E2,half=1);add(mu,pad((40,47,52,59),1.6),W('I only needed'),.9)
add(mu,pad((64,68,71,76,80),W('There was no town')-W('The town was')),W('The town was'),1.1);[add(mu,pluck(m(n),.7),W('The town was')+i*.13,.45) for i,n in enumerate((64,68,71,76,80,83,88))]
[add(mu,pluck(m(n),.7),W('There was no town')+i*.2,.4) for i,n in enumerate((76,74,71,67))];add(mu,pad((64,68,71,76),W('He landed in')-W('but it was')),W('but it was'),.8)
battle(W("That's when he")+.85,T['end']+.55,RT,150,1.1,E1)
exec(S9[S9.index('exec(S4[S4.index("v,_=sf.read")'):])
