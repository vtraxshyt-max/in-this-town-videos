import numpy as np,soundfile as sf,sys
k=sys.argv[1];x,sr=sf.read(f'em/{k}.wav');n=int(94.3*sr);SAD,SIL,HF=61.75,71.2,83.2
cut,bar,nb=dict(dreamy=(SIL,60/112*4,14),hype=(HF+.1,1.6,6))[k];c=int(cut*sr);j=c-int(nb*bar*sr);f=int(.03*sr)
y=np.zeros((n,2));y[:c]=x[:c];z=x[j:j+n-c];y[c:c+len(z)]=z;w=np.linspace(0,1,f)[:,None];y[c-f:c]=y[c-f:c]*(1-w)+x[j-f:j]*w
# even out the volume slowly
p=np.convolve((y**2).mean(1),np.ones(4*sr)/(4*sr),'same') if 0 else None
cs=np.concatenate([[0],np.cumsum((y**2).mean(1))]);i=np.arange(n);a=np.maximum(0,i-2*sr);b=np.minimum(n,i+2*sr);r=np.sqrt((cs[b]-cs[a])/(b-a));y*=np.clip(.2/np.maximum(r,1e-6),.3,4)[:,None]
# muffled and soft while Zoku is down
X=np.fft.rfft(y,axis=0);q=np.fft.rfftfreq(n,1/sr);lo=np.fft.irfft(X*(1/(1+(q/900)**4))[:,None],n,axis=0)
t=i/sr;m=np.clip((t-SAD)/.4,0,1)*(t<SIL)*1.0;y=y*(1-m)[:,None]+lo*.62*m[:,None]
g=np.ones(n);g[(t>HF-.35)&(t<HF+.1)]=.12;g=np.convolve(g,np.ones(960)/960,'same');y*=g[:,None];e=int(.5*sr);v=int(93.95*sr);y[v-e:v]*=np.linspace(1,0,e)[:,None];y[v:]=0
sf.write(f'm_{k}/song.wav',np.tanh(y*1.2)/1.2,sr)
