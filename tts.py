"""python tts.py lines.json out.wav   lines: [{"voice":"adam","text":"...","pause":0.35,"speed":1.0}, ...]
Writes out.wav plus out.json with the start and end of every line. Text is story only: never stage directions."""
import sys,json,glob,os,numpy as np,soundfile as sf,sherpa_onnx as so
V=dict(af=0,bella=1,nicole=2,sarah=3,sky=4,adam=5,michael=6,emma=7,isabella=8,george=9,lewis=10)
d=os.path.dirname(glob.glob(os.path.join(os.environ.get('WORK','work'),'tts/*/model.onnx'))[0])
t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=d+'/model.onnx',voices=d+'/voices.bin',tokens=d+'/tokens.txt',data_dir=d+'/espeak-ng-data'),num_threads=4)))
out=[];T=[];n=0
for l in json.load(open(sys.argv[1])):
    a=t.generate(l['text'],sid=V[l.get('voice','adam')],speed=l.get('speed',1.0));x=np.array(a.samples,dtype='float32')
    k=np.where(np.abs(x)>.01)[0];x=x[max(0,k[0]-400):k[-1]+1200]
    T.append(dict(l,start=n/a.sample_rate,end=(n+len(x))/a.sample_rate));p=np.zeros(int(l.get('pause',.35)*a.sample_rate),'float32');out+=[x,p];n+=len(x)+len(p)
sf.write(sys.argv[2],np.concatenate(out),a.sample_rate);json.dump(T,open(os.path.splitext(sys.argv[2])[0]+'.json','w'),indent=1)
