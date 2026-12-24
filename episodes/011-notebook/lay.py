import numpy as np,soundfile as sf,subprocess,re
sr=48000
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype('f8')
def lufs(x):
    sf.write('l.wav',np.clip(x,-1,1),sr,subtype='FLOAT');e=subprocess.run(['ffmpeg','-hide_banner','-i','l.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
U=rd('up.wav');M=rd('mine.wav');n=min(len(U),len(M));g=(U[:n,0]@M[:n,0])/(M[:n,0]@M[:n,0]);theirs=lufs(U[:n]-g*M[:n])
v=rd('../ep11/mix.wav');s=rd('../ep11/em/song.mp3');db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1)
print('their music LUFS',theirs,'voice mix',lufs(v),'song',len(s)/sr,lufs(s));print('song profile',[db(s[i*sr:(i+4)*sr]) for i in range(0,int(len(s)/sr),4)])
a=np.abs(s).max(1);nz=np.where(a>.003)[0];s=s[nz[0]:nz[-1]];print('audible',nz[0]/sr,nz[-1]/sr)
np.save('song.npy',s)
