import json,numpy as np,soundfile as sf,subprocess
sr=48000;v,_=sf.read('base.wav');B=json.load(open('base.json'))['ch']
def ff(i,af):
    subprocess.run(['ffmpeg','-v','error','-y','-i',i,'-af',af,'-ac','1','-ar','48000','tmp.wav'],check=True);return sf.read('tmp.wav')[0]
rng=np.random.default_rng(3)
def ir(d):n=int(d*sr);return rng.standard_normal(n)*np.exp(-np.arange(n)/sr*6.9/d)
def conv(x,h):
    n=len(x)+len(h);X=np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(h,n),n);return X/(np.abs(X).max()+1e-9)
def dark(f,a,b,k):                      # k 0..1 = how insane
    A=f'atrim={a}:{b},asetpts=N/SR/TB'
    x=ff(f,A);lo=ff(f,A+',asetrate=44100*0.80,aresample=48000,atempo=1.25' if 0 else A+',asetrate=48000*0.80,aresample=48000,atempo=1.25');sub=ff(f,A+',asetrate=48000*0.56,aresample=48000,atempo=1.7857')
    n=max(map(len,(x,lo,sub)));p=lambda q:np.pad(q,(0,n-len(q)));x,lo,sub=map(p,(x,lo,sub))
    y=.62*x+.75*lo+(.3+.3*k)*sub;y/=np.abs(y).max();y=np.tanh(y*(1.4+3.2*k))/np.tanh(1.4+3.2*k)
    w=conv(y,ir(1.1+.9*k));return y,w      # dry, tail
Y=[('del/d1_0.wav',.1,.82,.0),('del/d2_1.wav',.15,1.1,.2),('del/d3_1.wav',.15,1.15,.4),('del/d4_0.wav',.05,.75,.6),
   ('del/d5_1.wav',.05,.72,.7),('del/d5_1.wav',1.05,1.72,.8),('del/d5_1.wav',2.15,2.85,.9),('del/d5_1.wav',3.25,4.6,1.)]
W=[(w,c['c'],i) for i,c in enumerate(B) for w in c['w']]
isd=lambda w:w.startswith('DELE')
out=[];wet=[];marks=[];new=[[] for _ in B];T=0.0;k=0;pos=0
buf=np.zeros(int(130*sr));tail=np.zeros(int(130*sr))
for j,((w,a,b),c,i) in enumerate(W):
    nx=W[j+1][0][1] if j+1<len(W) else None
    if isd(w):
        dry,wt=dark(*Y[k]);n=len(dry);p=int(T*sr);g=[.5,.7,.8,.95,1,1,1,1.05][k]
        buf[p:p+n]+=dry*g*.62;tail[p:p+len(wt)]+=wt*g*(.16+.12*Y[k][3]);d=n/sr
        new[i].append([w,round(T+.03,2),round(T+d-.08,2)]);marks.append(round(T,2));T+=d+(.0 if k in(4,5,6) else .10);k+=1
        if k==8:
            l,_=dark('del/laugh_1.wav',.2,1.35,.5);p=int(T*sr);buf[p:p+len(l)]+=l*.5;T+=len(l)/sr+.42;tail[int((T-.42)*sr):]=0;marks.append(round(T-.42,2))
        continue
    g=(nx-b) if nx is not None else .4;nd=nx is not None and isd(W[j+1][0][0]);pd=j and isd(W[j-1][0][0])
    big=w in('gone.','"Who?"','lunch.','Dramatically.','one."','name.','one.','himself.','was.','stranger.','page.')
    ng=min(g,.10 if nd else .42 if big else .26);s=int((a-(.03 if (j==0 or pd) else 0))*sr);e=int((b+(min(g,.14) if g>ng else g))*sr)
    s=max(0,s);seg=v[s:e].copy();f=int(.006*sr);seg[:f]*=np.linspace(0,1,f) if (j==0 or pd or prevcut) else 1
    if g>ng:h=int(.05*sr);seg[-h:]*=np.linspace(1,0,h)
    p=int(T*sr);buf[p:p+len(seg)]+=seg;t0=T+(a-s/sr);new[i].append([w,round(t0,2),round(t0+b-a,2)]);T=t0+(b-a)+ng;prevcut=g>ng
N=int((T+.5)*sr);sf.write('voice.wav',buf[:N],sr);sf.write('tail.wav',tail[:N],sr)
json.dump(dict(cuts=[],ch=[dict(c=c['c'],w=n) for c,n in zip(B,new)],end=N/sr,yells=marks),open('timing.json','w'))
print('length',N/sr,'yells',marks);print(' | '.join(' '.join(w[0] for w in n)+'@'+str(n[0][1]) for n in new))
# echo steps back as soon as the next word starts
ev=[(w[1],w[0]) for n in new for w in n]
for i,(t0,w) in enumerate(ev):
    if not isd(w) and i and isd(ev[i-1][1]):
        p=int((t0-.05)*sr);q=int(.09*sr);g=np.linspace(1,.12,q);tail[p:p+q]*=g;nxt=[u for u,x in ev[i:] if isd(x)];r=int((nxt[0]-.02)*sr) if nxt else len(tail);tail[p+q:r]*=.12
sf.write('tail.wav',tail[:N],sr)
mix=buf[:N]+tail[:N];sf.write('chk.wav',mix/max(1,np.abs(mix).max()/.95),sr)
