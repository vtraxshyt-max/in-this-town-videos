S4=open('../../kit/sound_base4.py').read();exec(S4[:S4.index("for c in('My sister'")])
import re
H=[c['w'] for c in T['ch'] if re.match('huss',c['w'][0][0],re.I)];TI=[[w[1] for w in h] for h in H]
AL=[c['w'][0][1] for c in T['ch'] if c['w'][0][0].startswith('Ahhh')]
eq=lambda s:[w for t,w in C if t==s.upper()][0][0][1]
bk=lambda f=900:np.concatenate([np.tanh(3*np.sin(2*np.pi*np.cumsum(np.linspace(a,b,int(d*sr)))/sr))*np.hanning(int(d*sr))*.6 for a,b,d in((f*.6,f*.75,.07),(f*.6,f*.8,.07),(f*.7,f*1.25,.2))])
chat=lambda:sweep(1500,2300,.05)*env(.05,.004,18)
breath=lambda g=1:noise(.16,700,3800)*np.hanning(int(.16*sr))*g
sad4=[392,370,349,311]
def spr(d=.5):t=tt(d);return np.sin(2*np.pi*(260+140*np.exp(-t*5))*t+4*np.sin(2*np.pi*23*t)*np.exp(-t*5))*env(d,.004,6)
def ding(t0,g=.18):
    for f in(2093,3140):add(fx,bell(f,.9),t0,g*.7)
for c in('Want toast','Want the light','Even the',"There's only",'My neighbor','This morning','So I locked','So I called','My whole','Then the whole','Then I heard','So I looked',"There's one",'They never','So I said','He looked'):add(fx,whoosh(.28),at(c)-.24,.1)
big={5:.6,6:.9,7:1.0}
for i,h in enumerate(TI):
    for k,a in enumerate(h):
        add(fx,breath(),a+.05,.10);
        if i in big:add(fx,boom(.6),a,.5*big[i]);add(fx,noise(.25,80,600)*env(.25,.004,12),a,.25*big[i])
        elif i<4:add(fx,popx(300+90*k),a,.16)
n=at('nothing works');add(fx,sweep(700,120,.7)*env(.7,.01,3),n+.05,.16);add(fx,zap(.3),n,.16);add(fx,boom(.4),n+.35,.3)
add(fx,sweep(200,900,.35)*env(.35,.01,3),TI[0][2],.12);ding(TI[0][2]+.1)
p=TI[1][2]+.15;add(fx,spr(.5),p,.3);ding(p+.05,.2);add(fx,popx(700),p+.5,.2)
g=TI[2][2]+.12;ding(g);t=tt(.9);add(fx,np.tanh(2*np.sin(2*np.pi*np.cumsum(np.linspace(70,210,len(t)))/sr)+np.sin(2*np.pi*np.cumsum(np.linspace(141,420,len(t)))/sr))*np.hanning(len(t))*.5,g+.05,.22)
f=TI[3][2]+.1;add(fx,noise(.6,250,3200)*np.hanning(int(.6*sr)),f,.35);
for i in range(5):add(fx,drip(500+90*i),f+.05+i*.09,.14)
add(fx,boom(.6),at('never stop'),.35)
s=at('stopped at two');add(fx,bell(1400,.06),s+.05,.06);z=at("Now he's")+.4
poof=lambda:noise(.45,200,3000)*env(.45,.006,8)
add(fx,sweep(200,1000,.35)*np.linspace(.1,1,int(.35*sr)),z-.35,.07);add(fx,poof(),z,.45);add(fx,bk(900),z+.75-.05,.2)
b=at('my toaster');add(fx,zap(.4),b+.05,.2);add(fx,boom(.5),b+.05,.4);add(fx,noise(1.0,1500,6000)*env(1.0,.05,3),b+.3,.07)
n=at('Nothing.')
for i in range(3):
    for j in range(3):add(fx,np.sin(2*np.pi*4300*tt(.03))*np.hanning(int(.03*sr)),n+.42+i*.0+j*.05+i*.16,.05)
l=at('So I locked')+.45;add(fx,boom(1.1),l,.6);add(fx,sweep(90,420,.9)*np.linspace(.1,1,int(.9*sr)),l,.10);add(fx,noise(.9,200,1800)*np.linspace(.1,1,int(.9*sr)),l,.12)
m=wat('The toast moved',2);d=.5;add(fx,np.tanh(4*sweep(170,240,d))*env(d,.05,2)*.3,m,.10)
for a in AL[:2]:
    for i,q in enumerate(sad4[:3]):add(fx,np.tanh(1.5*np.sin(2*np.pi*q*tt(.3)))*env(.3,.03,4)*.5,a+.15+i*.42,.06)
a=at('Minus one')+1.05;add(fx,sweep(1500,300,.45)*env(.45,.05,1),a-.45,.08);add(fx,boom(1.2),a,.9);add(fx,noise(.4,80,1500)*env(.4,.004,9),a,.4);add(fx,spr(.6),a+.05,.16)
a=at('So I called')
for i in range(5):add(fx,boom(.6),a+.05+i*.35,.5)
m=wat('My whole house',3)-.25
for i in range(3):add(fx,boom(.7),m+.25+i*.25,.45);add(fx,np.tanh(4*sweep(110,80,.22))*env(.22,.02,5)*.3,m+i*.25,.14)
add(fx,bk(1000),m+.35,.1)
add(fx,bell(1500,.06),wat("The toast didn't",2),.05)
a=at('Then the whole')
for i in range(9):add(fx,popx(260+45*i),a+.33+i*.1,.2);add(fx,noise(.1,100,900)*env(.1,.003,25),a+.33+i*.1,.16)
a=AL[2];add(fx,sweep(300,1400,.5)*env(.5,.05,1),a,.10);add(fx,sweep(1300,250,.25)*env(.25,.01,3),a+1.08,.12);add(fx,boom(.6),a+1.32,.5)
for i,q in enumerate(sad4):add(fx,np.tanh(1.5*np.sin(2*np.pi*q/2*tt(.22)))*env(.22,.02,4)*.5,a+1.4+i*.16,.07)
a=at('It was a hamster');[add(fx,bell(q,.9),a+.2+i*.07,.08) for i,q in enumerate((784,988,1319))];add(fx,chat(),a+.05,.12)
a=at('Eating my')
for i in range(9):
    if a+i*.1<wat('Eating my',2)+.35:add(fx,noise(.05,1200,6000)*env(.05,.002,40),a+i*.1,.16)
add(fx,chat(),wat('Eating my',2)+.5,.14)
a=at("There's one")
for i in range(5):add(fx,popx(500+110*i),a+.1+i*.16,.2);add(fx,chat(),a+.16+i*.16,.09)
a=eq('The light.')
for i in range(3):add(fx,popx(900 if i%2 else 1200),a+i*.147*2-.05,.12)
a=eq('The toilet.');[add(fx,drip(500+110*i),a+i*.1,.14) for i in range(5)];add(fx,noise(.7,300,2500)*np.hanning(int(.7*sr)),a-.05,.16)
a=at('They never')
for i in range(5):add(fx,breath(),a+.05+i*.31,.07)
a=at('They just')
for i in range(9):add(fx,chat(),a+.02+i*.115,.08)
a=at("You're fired");add(fx,boom(.6),a,.4);add(fx,chat(),a+.55,.14)
a=at('He looked');add(fx,sweep(110,140,1.0)*np.hanning(sr),a,.12)
a=TI[9][1]+.45;add(fx,boom(.7),a,.4)
z=at("I'm a")-.08;add(fx,poof(),z,.45);e=wat("I'm a",2)
add(fx,bk(950),e+.55,.34);add(fx,bk(1100),e+1.05,.3)
for i in range(8):add(fx,chat(),e+.6+i*.1,.10)
exec(S4[S4.index("# original winter bed"):S4.index("o0=None")])
def cow(f,d=.22):t=tt(d);return np.tanh(2*(np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.48*t))))*env(d,.002,16)*.35
hat=lambda:noise(.05,6000,12000)*env(.05,.001,50)
clap=lambda:noise(.14,900,5000)*env(.14,.002,22)
def beat(a,b,bpm,root,mel,g,hard=0):
    s=60/bpm/4;n=0
    while a+n*s<b-.05:
        t=a+n*s;k=n%16;o=[0,0,-4,-2][(n//16)%4]
        if k in(0,3,6,10):add(mu,bass(m(root+o)),t,.42*g)
        if k in(0,8)+((6,11) if hard else (10,)):add(mu,kick(),t,.5*g)
        if k in(4,12):add(mu,clap(),t,.22*g)
        if k%2==0:add(mu,hat(),t,.07*g)
        p=mel[k]
        if p is not None:add(mu,cow(m(root+24+o+p)) if hard else pluck(m(root+24+o+p),.4),t,(.13 if hard else .3)*g)
        n+=1
N_=None;A=[0,N_,7,N_,3,N_,7,10,N_,7,N_,3,5,N_,3,N_];D=[0,0,N_,12,N_,10,N_,7,0,N_,3,N_,7,N_,5,3]
beat(0,at('Nothing.')-.1,120,41,A,1);beat(l,at('The toast moved')-.1,132,41,D,1.35,1)
beat(at('So I called')-.1,at('My whole')-.1,132,41,D,1.2,1);beat(at('My whole')-.1,at("The toast didn't")-.1,120,41,A,1)
beat(at('Then the whole')-.1,AL[2]-.1,132,41,D,1.35,1);beat(at('It was a hamster')-.1,at('He looked')-.1,120,43,A,1);beat(z+.0,T['end']+1.4,126,43,A,1.1)
exec(S4[S4.index("v,_=sf.read"):])
