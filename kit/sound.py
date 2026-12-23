import numpy as np,json,soundfile as sf,subprocess
sr=48000;T=json.load(open('r3/timing.json'));cuts=T['cuts'];E=lambda t:t-sum(min(max(t-a,0),b-a) for a,b in cuts)
dur=T['end']+1.0;N=int(dur*sr);rng=np.random.default_rng(3)
fx=np.zeros(N);mu=np.zeros(N)
def add(buf,x,t,g=1):
    i=int(t*sr);j=max(0,i);x=x[j-i:][:max(0,N-j)];buf[j:j+len(x)]+=x*g
tt=lambda d:np.arange(int(d*sr))/sr
def filt(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(X*(1/(1+(lo/np.maximum(f,1))**4))*(1/(1+(f/hi)**4)),len(x))
noise=lambda d,lo,hi:(lambda y:y/np.abs(y).max())(filt(rng.standard_normal(int(d*sr)),lo,hi))
def env(d,a=.005,k=6):t=tt(d);return np.minimum(1,t/a)*np.exp(-t*k)
def sweep(f0,f1,d,p=1):t=tt(d)/d;f=f0+(f1-f0)*t**p;return np.sin(2*np.pi*np.cumsum(f)/sr)
def popx(f=420):return sweep(f,f*2.1,.13)*env(.13,.004,16)
def squeak(f=1500):
    d=.17;t=tt(d);f=f*(1+.35*np.sin(np.pi*t/d))+60*np.sin(2*np.pi*55*t);p=2*np.pi*np.cumsum(f)/sr;return (np.sin(p)+.35*np.sin(2*p))*np.sin(np.pi*t/d)
def boom(d=1.1):return (sweep(120,34,d,.4)*env(d,.003,4.5)+.55*noise(d,30,900)*env(d,.002,9))
def whoosh(d=.4):t=tt(d)/d;return noise(d,400,4500)*np.sin(np.pi*t)**2
def bell(f,d=1.):t=tt(d);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m,a,k in((1,1,4),(2.01,.5,6),(3.9,.25,10)))
def step(g=1):return boom(.28)*.6+noise(.28,80,1500)*env(.28,.002,30)*.4
# --- effects
add(fx,popx(300),E(4.5),.25)
for i,a in enumerate((11.65,12.05,12.45,12.85)):add(fx,popx(330+70*i),E(a),.42)
add(fx,whoosh(.45),E(10.1),.16)
for a in(14.6,16.3,25.75,36.7,61.9):add(fx,whoosh(.35),E(a)-.17,.13)
f=7.2
for n in range(200):
    t=n*np.pi/f
    if E(20.25)<=t<E(22.95):add(fx,squeak(1350+250*(n%2)),t,.17)
add(fx,squeak(1900),E(24.75),.22)
for m in(1318,1760,2093):add(fx,bell(m,.9),E(29.9)+(m-1318)/6000,.07)
add(fx,sweep(520,150,.7)*env(.7,.01,2.5),E(41.95),.15);add(fx,boom(),E(41.95),.32)
for a in(43.0,45.05,47.3):
    add(fx,boom(.7),E(a),.38)
    for k in range(2):add(fx,bell(1000,.12)*.6,E(a)+.32+k*.32,.12)
# siren 44.2 -> 49.5 ; softer bed until 61.8
def siren(d):
    t=tt(d);f=820+330*np.sin(2*np.pi*1.25*t);p=2*np.pi*np.cumsum(f)/sr;return filt(np.tanh(1.6*np.sin(p)),250,3200)
a,b=E(44.2),E(61.8);x=siren(b-a);t=a+tt(b-a)[:len(x)];g=np.interp(t,[a,a+.15,E(45.05),E(45.2),E(49.4),E(49.8),E(52),b-.2,b],[0,.15,.15,.05,.045,.03,.016,.014,0]);add(fx,x*g,a)
a,b=E(46.15),E(49.6);t=tt(b-a);chop=noise(b-a,50,1100)*(.5+.5*np.sin(2*np.pi*13*t))**3;add(fx,chop*np.interp(t,[0,.2,1.0,1.2,b-a],[0,.42,.42,.13,.08]),a)
add(fx,boom(1.3),E(49.5),.8);add(fx,noise(.5,300,6000)*env(.5,.001,13),E(49.5),.45);add(fx,boom(.9),E(49.5)+.42,.6)
for i in range(4):add(fx,popx(240),E(50.1)+i*.35,.12)
f=5.2
for n in range(200):
    t=n*np.pi/f
    if E(61.9)<=t<E(66.8):add(fx,step(),t,.42)
add(fx,sweep(700,200,.45)*env(.45,.05,2),E(67.25),.1);add(fx,boom(),E(67.25)+.48,.7)
add(fx,sweep(1500,260,1.0)*np.linspace(.1,1,sr),E(70.73)-1.02,.09)
add(fx,boom(1.6),E(70.73),.95);add(fx,noise(.8,100,3000)*env(.8,.002,7),E(70.73),.3)
for k in range(4):add(fx,squeak(1200),E(72.05)+(k+.25)*2*np.pi/9*.9,.1)
add(fx,bell(2400,.7),E(73.5),.09)
add(fx,whoosh(.3),E(79.4),.22);add(fx,boom(.9),E(80.6),.45);add(fx,boom(.9),E(82.2),.3)
add(fx,sweep(900,300,1.0)*env(1.,.02,1.5)*(1+.4*np.sin(2*np.pi*7*tt(1.))),E(85.0),.07)
add(fx,boom(1.0),T['end']+.12,.55)
# --- original music bed
def pluck(f,d=.5):t=tt(d);return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.12*np.sin(8*np.pi*f*t)*np.exp(-t*20))*np.minimum(1,t/.004)*np.exp(-t*7)
def bass(f,d=.4):t=tt(d);return np.tanh(1.4*np.sin(2*np.pi*f*t))*np.minimum(1,t/.008)*np.exp(-t*4.5)
hat=lambda:noise(.05,6000,15000)*env(.05,.001,70);kick=lambda:sweep(130,45,.2,.5)*env(.2,.002,14);snr=lambda:noise(.15,700,7000)*env(.15,.001,24)
m=lambda n:440*2**((n-69)/12)
def loop(t0,t1,bpm,ch,pat,g,drums=1):
    s=60/bpm/4;n=0
    while t0+n*s<t1-.05:
        t=t0+n*s;c=ch[(n//16)%len(ch)];k=n%16;p=pat[k]
        if p is not None:add(mu,pluck(m(c[p%len(c)]+12*(p//len(c)))),t,.30*g)
        if k in(0,6,8,14):add(mu,bass(m(c[0]-24)),t,.34*g)
        if drums:
            if k in(0,8,10):add(mu,kick(),t,.5*g)
            if k in(4,12):add(mu,snr(),t,.2*g)
            if k%2==0:add(mu,hat(),t,.07*g)
        n+=1
o=None
loop(0,E(14.6),112,[(72,76,79),(69,72,76),(65,69,72),(67,71,74)],[0,o,1,2,o,1,3,o,2,o,1,3,o,2,1,o],1)
loop(E(14.6),E(25.7),112,[(72,76,79),(65,69,72)],[0,o,1,o,2,o,3,o,4,o,3,o,2,o,1,o],.9,0)
loop(E(25.7),E(36.65),112,[(72,76,79),(69,72,76),(65,69,72),(67,71,74)],[0,o,1,2,o,1,3,o,2,o,1,3,o,2,1,o],1)
loop(E(36.65),E(41.85),84,[(69,72,76,79),(65,69,72,76)],[0,o,o,2,o,o,3,o,1,o,o,2,o,3,o,o],.9,0)
loop(E(43.0),E(61.7),132,[(57,60,64),(57,60,63)],[0,0,o,0,1,o,0,o,0,0,o,2,1,o,0,o],.75)
loop(E(61.85),E(67.7),132,[(57,60,64),(56,59,64)],[0,0,o,0,1,o,0,o,0,0,o,2,1,o,0,o],.85)
for c,a,b in((45,69.0,76.2),(44,76.2,82.2),(41,83.9,86.9)):
    d=E(b)-E(a);t=tt(d);x=sum(np.sin(2*np.pi*m(c+k)*t*(1+dt)) for k in(0,7,12,15) for dt in(-.002,.002))/8;add(mu,x*np.minimum(1,np.minimum(t/.4,(d-t)/.3)),E(a),.35)
v,_=sf.read('voice.wav',dtype='float64');V=np.zeros(N);V[:min(N,len(v))]=v[:N]
r=np.sqrt(np.convolve(V**2,np.ones(2400)/2400,'same'));sp=np.clip(r/.03,0,1);k=np.ones(7200)/7200;duck=1-.45*np.convolve(sp,k,'same')
vr=np.sqrt(np.mean(V[r>.02]**2));V*=.13/vr
rm=lambda x:np.sqrt(np.mean(x[np.abs(x)>1e-4]**2));mu*=.017/rm(mu)
mix=V+mu*(duck/.7)+fx*.5*(1-.25*np.convolve(sp,k,'same'))
sf.write('mix_raw.wav',np.tanh(mix*1.0),sr)
print('voice rms',rm(V),'music',rm(mu),'fx',rm(fx*.5),'peak',np.abs(mix).max())
subprocess.run('ffmpeg -v error -y -i mix_raw.wav -af loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000 mix.wav',shell=True,check=True)
