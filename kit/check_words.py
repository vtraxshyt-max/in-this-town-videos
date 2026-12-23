import sherpa_onnx,soundfile as sf,glob,json,os
d=os.path.dirname(glob.glob('asr/*/tokens.txt')[0])
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=glob.glob(d+'/encoder*')[0],decoder=glob.glob(d+'/decoder*')[0],joiner=glob.glob(d+'/joiner*')[0],tokens=d+'/tokens.txt',num_threads=4,model_type='nemo_transducer')
a,sr=sf.read('s16.wav',dtype='float32')
D=len(a)/sr;cuts=[0]+[c for c in(19.8,39.2,58.6,80) if c<D-2]+[D]
W=[]
for s,e in zip(cuts,cuts[1:]):
    st=r.create_stream();st.accept_waveform(sr,a[int(s*sr):int(e*sr)]);r.decode_stream(st)
    for t,x in zip(st.result.tokens,st.result.timestamps):
        if t.startswith((' ','▁')) or not W: W.append([t.strip(' ▁'),round(s+x,2)])
        else: W[-1][0]+=t
json.dump(W,open('s_words.json','w'))
print(' '.join(f'{w}@{t}' for w,t in W))
