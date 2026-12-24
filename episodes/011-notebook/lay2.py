import numpy as np,soundfile as sf,subprocess,re
exec(open('lay.py').read().split("U=rd")[0])
s=np.load('song.npy');v=rd('../ep11/mix.wav');N=len(v);m=s.mean(1);H=480
W=2048;w=np.hanning(W);F=np.log1p(20*np.abs(np.fft.rfft(np.stack([m[i:i+W]*w for i in range(0,len(m)-W,H)]),axis=1))[:,2:220]);F-=F.mean(1,keepdims=True)
hz=sr/H;L=int(4*hz);best=(-1,)
need=N/sr
# start a (after the soft intro), leave at e, come back at b where the music matches
for e in np.arange(84,91.5,.05):
    q=F[int((e-2)*hz):int((e-2)*hz)+L]
    for b in np.arange(12,60,.05):
        d=F[int((b-2)*hz):int((b-2)*hz)+L]
        if len(d)<L or len(q)<L:continue
        c=(q*d).sum()/np.sqrt((q*q).sum()*(d*d).sum())
        if c>best[0]:best=(c,e,b)
c,e,b=best;i=np.arange(-int(.06*sr),int(.06*sr));
# sample-accurate line-up
x=m[int(e*sr)-9600:int(e*sr)+9600];y=m[int(b*sr)-9600-4800:int(b*sr)+9600+4800];cc=np.correlate(y,x,'valid');b=b+(int(np.argmax(cc))-4800)/sr
print('loop match',round(c,3),'leave',e,'return',round(b,3))
a=9.0;r=np.abs(m[int(8*sr):int(13*sr)]);en=np.convolve(r,np.ones(480)/480,'same');dd=en[2400:]-en[:-2400];a=8+(int(np.argmax(dd)))/sr;print('start',a)
xf=int(.04*sr);A=s[int(a*sr):int(e*sr)+xf].copy();B=s[int(b*sr):].copy();r=np.linspace(0,1,xf)[:,None];A[-xf:]=A[-xf:]*np.sqrt(1-r)+B[:xf]*np.sqrt(r);o=np.r_[A,B[xf:]]
assert len(o)>=N,(len(o)/sr);o=o[:N];o[:480]*=np.linspace(0,1,480)[:,None];f=int(1.2*sr);o[-f:]*=np.linspace(1,0,f)[:,None]
o*=10**((-30-lufs(o))/20);z=v+o;sf.write('z.wav',z,sr,subtype='FLOAT');sf.write('m16.wav',o,sr)
subprocess.run(['ffmpeg','-v','error','-y','-i','z.wav','-af','aresample=192000,alimiter=limit=.84:level=0:attack=3:release=60,aresample=48000','final.wav'],check=True)
print('music by 7s',[db(o[k*sr:(k+7)*sr]) for k in range(0,98,7)]) if 'db' in globals() else print('music by 7s',[round(20*np.log10(np.sqrt((o[k*sr:(k+7)*sr]**2).mean())),1) for k in range(0,98,7)])
