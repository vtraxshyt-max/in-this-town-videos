import sys;s=open('fxsrc.py').read();exec(s[:s.index("# ---- music: our own battle theme")])
q,_=sf.read('song.wav');Mu=np.zeros((N,2));n=min(N,len(q));Mu[:n]=q[:n];_X=np.fft.rfft(Mu,axis=0);_q=np.fft.rfftfreq(N,1/sr);_X*=(.5+.5/(1+(250/np.maximum(_q,1))**4))[:,None]*(1+.45/(1+(500/np.maximum(_q,1))**4))[:,None];Mu=np.fft.irfft(_X,N,axis=0)
for _h in HS:
    for _w in _h:
        _i=np.arange(int((_w[1]-.08)*sr),int((_w[1]+.42)*sr));Mu[_i]*=(1-.5*np.sin(np.pi*np.linspace(0,1,len(_i)))**.5)[:,None]
Mu/=np.sqrt(np.mean(Mu[:n]**2))
v,_=sf.read('voice.wav');V=np.zeros(N);V[:min(N,len(v))]=v[:N];r=np.sqrt(np.convolve(V**2,np.ones(2400)/2400,'same'));sp=np.clip(r/.03,0,1);du=1-.45*np.convolve(sp,np.ones(7200)/7200,'same');V*=.13/np.sqrt(np.mean(V[r>.02]**2))
G=float(sys.argv[1]);mg=Mu*.05*G*(.45+.55*du)[:,None];ff=fx*.27*(.6+.4*du)
db=lambda q:20*np.log10(np.sqrt(np.mean(q**2))+1e-9)
for a,b in((1,8.5),(24,31),(49,53),(63,69),(72,82),(88,93)):q=slice(int(a*sr),int(b*sr));print(a,b,'music',round(db(mg[q]),1),'fx',round(db(ff[q]),1),'voice',round(db(V[q]),1))
sf.write('raw.wav',np.tanh((V+ff)[:,None]+mg),sr);subprocess.run('ffmpeg -v error -y -i raw.wav -af loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000 mix.wav',shell=True,check=True)
def hp(x):
    x=x if x.ndim==1 else x.mean(1);X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/sr);X[q<350]=0;return np.fft.irfft(X,len(x))
a,b,c=hp(mg),hp(ff),hp(V);d=int(sr*2);ms=[db(a[i:i+d]) for i in range(0,N-d,d)];fs=[db(b[i:i+d]) for i in range(0,N-d,d)]
print('phone speaker: voice',round(db(c[np.abs(c)>.01]),1),'music median',round(float(np.median(ms)),1),'min',round(min(ms),1),'music above effects in',sum(m>f for m,f in zip(ms,fs)),'of',len(ms),'windows')
