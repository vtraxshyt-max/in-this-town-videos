S4=open('../../kit/sound_base4.py').read();exec(S4[:S4.index("for c in('My sister'")])
import sys
LIM=16.5;W=lambda s,k:[c['w'] for c in T['ch'] if s in ' '.join(w[0] for w in c['w'])][0][k][1]
for s in("It's two",'Nobody','Every night','the sun turns','And then','We call'):add(fx,whoosh(.35),W(s,0)-.28,.09)
def gull():return np.concatenate([sweep(1500,1100,.16)*env(.16,.02,5),np.zeros(2400),sweep(1450,1000,.2)*env(.2,.02,5)])
for t in(.5,1.6):add(fx,gull(),t,.05)
def clang(f=310,d=1.4):t=tt(d);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*q) for r,a,q in((1,1,3),(2.76,.6,5),(5.4,.35,8),(8.9,.2,12)))*np.minimum(1,t/.002)
m=W('made of metal',-1);add(fx,clang(420,1.2),m+.42,.12)
add(fx,popx(300),W('Nobody',-2),.2)
a=W('Every night',0)
for i in range(4):add(fx,bell(1300 if i%2 else 1000,.06),a+.05+i*.4,.08)
add(fx,clang(233,2.2),W('at exactly',-1)-.02,.16)
c=W('It goes',-1)+.06;add(fx,noise(.03,1500,9000)*env(.03,.001,60),c,.9);add(fx,sweep(400,160,.06)*env(.06,.001,40),c,.8);add(fx,noise(.03,1200,7000)*env(.03,.001,60),c+.07,.4);add(fx,sweep(420,40,.8)*env(.8,.01,3),c+.05,.18)
b=W('And then',0)
for j in(0,.42):add(fx,boom(1.3),b+.32+j,1.0);add(fx,clang(95,1.8),b+.32+j,.28);add(fx,noise(.5,60,500)*env(.5,.004,7),b+.32+j,.5)
g=W('something looks',0);d=1.6;t=tt(d);add(fx,np.tanh(3*np.sin(2*np.pi*np.cumsum(np.linspace(38,58,len(t)))/sr))*np.hanning(len(t))*.6,g-.2,.5);add(fx,noise(1.6,80,420)*np.hanning(int(1.6*sr)),g-.2,.3)
h=W('We call',-1)
for f in(98,196,247):pass
exec(S4[S4.index("# original winter bed"):S4.index("o0=None")])
def pad(ns,d,g):
    t=tt(d);x=sum(np.sin(2*np.pi*m(n)*t+.4*np.sin(2*np.pi*.7*t+n))+.35*np.sin(4*np.pi*m(n)*t) for n in ns)/len(ns);e=np.minimum(1,t/.25)*np.minimum(1,(d-t)/.35);return x*e*g
B=60/104/2;ch=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)];n=0;pat=[0,2,1,2,3,2,1,2]
while n*B<c-.05:
    k=ch[(n//8)%4];p=pat[n%8];add(mu,pluck(m(k[p%3]+12*(p//3)+12),.6),n*B,.3)
    if n%8==0:add(mu,pad([x for x in k],8*B,1),n*B,.22);add(mu,bass(m(k[0]-24),.8),n*B,.4)
    if n%4==2:add(mu,jingle(.12),n*B,.05)
    n+=1
add(mu,pad((38,45,50),W('We call',0)-c+.1,1),c+.25,.8)
s0=W('We call',0)-.05
for i,(x,dd) in enumerate(((62,0),(66,.18),(69,.36),(74,.54))):add(mu,pluck(m(x),1.2),h+dd-.02,.5)
add(mu,pad((50,57,62,66),2.4,1),h-.05,.5)
exec(S4[S4.index("v,_=sf.read"):]+"\n")
