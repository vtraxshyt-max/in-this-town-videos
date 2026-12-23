import sherpa_onnx,soundfile as sf,glob,json,os
d=os.path.dirname(glob.glob('asr/*/tokens.txt')[0])
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=glob.glob(d+'/encoder*')[0],decoder=glob.glob(d+'/decoder*')[0],joiner=glob.glob(d+'/joiner*')[0],tokens=d+'/tokens.txt',num_threads=4,model_type='nemo_transducer')
a,sr=sf.read('vo16.wav',dtype='float32')
cuts=[0,20.25,41.6,61.85,88.53]   # cut inside silences
W=[]
for s,e in zip(cuts,cuts[1:]):
    st=r.create_stream();st.accept_waveform(sr,a[int(s*sr):int(e*sr)]);r.decode_stream(st)
    for t,x in zip(st.result.tokens,st.result.timestamps):
        if t.startswith((' ','▁')) or not W: W.append([t.strip(' ▁'),round(s+x,2)])
        else: W[-1][0]+=t
json.dump(W,open('words_raw.json','w'))
print(' '.join(f'{w}@{t}' for w,t in W))
