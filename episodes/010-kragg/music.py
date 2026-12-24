"""Our own dreamy indie tune (A major, 112 bpm). Original chords and melody."""
import numpy as np
def song(sr,N,marks):
    rng=np.random.default_rng(7);L=np.zeros(N+sr*3);R=np.zeros(N+sr*3);W=np.zeros(N+sr*3)  # W = reverb send
    f=lambda n:440*2**((n-69)/12);B=60/112;S=B/2;bar=4*B
    def put(x,t,g,pan=0,wet=.3):
        i=int(t*sr)
        if i<0 or i>=N:return
        j=min(len(L),i+len(x));x=x[:j-i];L[i:j]+=x*g*np.sqrt((1-pan)/2)*1.4;R[i:j]+=x*g*np.sqrt((1+pan)/2)*1.4;W[i:j]+=x*g*wet
    def gtr(n,d,t0):
        t=np.arange(int(d*sr))/sr;wow=.0035*np.sin(2*np.pi*.8*(t+t0));ph=2*np.pi*f(n)*(t+wow*.35/1);x=0
        for k in range(1,9):x=x+np.sin(k*ph)*np.exp(-t*(1.6+.9*k))*(1/k**1.15)*(1 if k!=5 else .4)
        return x*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.05)
    def pad(ns,d):
        t=np.arange(int(d*sr))/sr;x=0
        for n in ns:
            for dt in(-.05,.05):
                for k in range(1,6):x=x+np.sin(2*np.pi*k*f(n+dt)*t+n+k)/k**1.8
        return x/len(ns)*np.minimum(1,t/.35)*np.minimum(1,(d-t)/.45)
    def bass(n,d):t=np.arange(int(d*sr))/sr;return np.tanh(1.5*(np.sin(2*np.pi*f(n)*t)+.35*np.sin(4*np.pi*f(n)*t)))*np.minimum(1,t/.008)*np.minimum(1,(d-t)/.04)*np.exp(-t*.9)
    def lead(n,d):
        t=np.arange(int(d*sr))/sr;p=2*np.pi*f(n)*t+.09*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/.25)*4;return(np.sin(p)+.28*np.sin(2*p)+.16*np.sin(3*p))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)
    def nz(d,lo,hi):n=int(d*sr);X=np.fft.rfft(rng.standard_normal(n));q=np.fft.rfftfreq(n,1/sr);X[(q<lo)|(q>hi)]=0;x=np.fft.irfft(X,n);return x/np.abs(x).max()
    def kick():t=np.arange(int(.28*sr))/sr;return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*22))/2.2))*np.exp(-t*11)
    def snare():t=np.arange(int(.22*sr))/sr;return nz(.22,700,6500)*np.exp(-t*19)*.7+np.sin(2*np.pi*190*t)*np.exp(-t*26)*.6
    def hat():t=np.arange(int(.06*sr))/sr;return nz(.06,6000,13000)*np.exp(-t*60)
    CH=[(50,(66,69,73,76)),(45,(64,68,69,73)),(42,(64,66,69,73)),(40,(64,66,68,71)),(50,(66,69,73,76)),(49,(64,68,71,73)),(47,(62,66,69,73)),(40,(62,64,68,71))]
    PT=(0,2,1,3,2,1,3,2)
    # melody: (beat, note, beats) for eight bars
    ME=[(0,81,1),(1,80,.5),(1.5,76,1.5),(3,73,1),(4,76,1.5),(5.5,78,.5),(6,76,2),(8.5,73,.5),(9,76,.5),(9.5,78,1),(10.5,81,1.5),(12,80,1),(13,78,1),(14,76,2),(16,81,1),(17,83,.5),(17.5,85,1.5),(19,81,1),(20,80,1.5),(21.5,76,.5),(22,80,2),(24.5,78,.5),(25,76,.5),(25.5,74,1),(26.5,73,1.5),(28,71,1),(29,73,1),(30,76,2)]
    quiet=lambda t:marks['sad']<=t<marks['silver'];gap=lambda t:marks['punch']-.45<=t<marks['punch']+.12
    n=0
    while n*bar<N/sr:
        T=n*bar;r,c=CH[n%8]
        put(pad([x-12 for x in c],bar+.35),T,.17*(1.25 if quiet(T) else 1),0,.5)
        for i in range(8):
            t=T+i*S
            if gap(t):continue
            if quiet(t) and i%2:continue
            put(gtr(c[PT[i]]+(12 if i==5 else 0),1.3,t),t+.006*rng.random(),.21,-.45 if i%2 else .4,.45)
            put(gtr(c[PT[i]]+.07,1.1,t+.4),t+.018,.09,.6 if i%2 else -.6,.3)
        if not quiet(T):
            for b,d,o in((0,.9,0),(1.5,.45,0),(2,.9,0),(3.5,.45,7)):
                t=T+b*B
                if not gap(t) and not quiet(t):put(bass(r-12+12*(r<43)+o,d*B*1.6),t,.36,0,.04)
        full=T+bar>marks['drums']
        for i in range(8):
            t=T+i*S
            if gap(t) or quiet(t) or t<marks['soft']:continue
            if i in((0,3,4) if full else(0,4)):put(kick(),t,.62,0,.03)
            if i in(2,6):put(snare(),t,.24 if full else .13,.05,.35)
            put(hat(),t,(.09 if i%2 else .055),.25,.08)
        n+=1
    for t0 in marks['lead']:
        k=round(t0/(8*bar)*2)/2*8*bar if False else t0
        for b,no,d in ME:
            # keep the tune on the bar grid and on its own chords
            t=k+b*B
            if t<N/sr and not gap(t) and not quiet(t):put(lead(no,d*B*.96),t,.105,.12,.6)
    M=len(L);ir=int(1.7*sr);ti=np.arange(ir)/sr;m=2**int(np.ceil(np.log2(M+ir)))
    for X,s in((L,1),(R,2)):
        h=np.random.default_rng(s).standard_normal(ir)*np.exp(-ti*3.6);H=np.fft.rfft(h,m);q=np.fft.rfftfreq(m,1/sr);H[q>5200]*=.15;H[q<220]=0;y=np.fft.irfft(np.fft.rfft(W,m)*H,m)[:M];X+=y*.055
    o=np.stack([L,R],1)[:N];o=np.tanh(1.1*o/np.sqrt(np.mean(o**2))*.22)/.22
    e=int(1.0*sr);o[-e:]*=np.linspace(1,0,e)[:,None];return o/np.sqrt(np.mean(o**2)),bar
