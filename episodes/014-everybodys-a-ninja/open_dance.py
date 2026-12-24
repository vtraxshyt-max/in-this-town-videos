# "So in this world," + 2.5 s of the dance and song + the rest of the story (needs cut2/, full/, mix.wav, mix_song.wav)
import os,subprocess,numpy as np,soundfile as sf
A,B,R,S,FPS=29,75,63,1869,30
L=[f'cut2/f{i:05d}.jpg' for i in range(A)]+[f'full/f{S+i:05d}.jpg' for i in range(B)]+[f'cut2/f{i:05d}.jpg' for i in range(R,1905)]
os.makedirs('seq3',exist_ok=True)
for i,f in enumerate(L):
    o=f'seq3/f{i:05d}.jpg'
    if not os.path.exists(o):os.link(f,o)
m,sr=sf.read('mix.wav');h,_=sf.read('mix_song.wav');k=sr//FPS
def cl(x,i,o):
    x=x.copy();i=int(i*sr);o=int(o*sr);x[:i]*=np.linspace(0,1,i)[:,None];x[-o:]*=np.linspace(1,0,o)[:,None];return x
y=np.concatenate([cl(m[:A*k],.002,.02),cl(h[S*k:(S+B)*k],.005,.12),cl(m[R*k:],.01,.05)]);sf.write('mix3.wav',y,sr);print(len(L)/FPS,len(y)/sr)
