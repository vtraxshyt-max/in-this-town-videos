import sherpa_onnx,soundfile as sf,glob,numpy as np,json
d='asr/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8';g=lambda k:glob.glob(d+f'/{k}*')[0]
r=sherpa_onnx.OfflineRecognizer.from_transducer(encoder=g('encoder'),decoder=g('decoder'),joiner=g('joiner'),tokens=d+'/tokens.txt',num_threads=2,model_type='nemo_transducer')
a,sr=sf.read('s16.wav',dtype='float32');C=json.load(open('timing.json'))['ch']
for i,c in enumerate(C):
    s=' '.join(w[0] for w in c['w'])
    if s in('He died.','Then the whole world rewound.','He ducked the sneeze.','Try nine.','Try two.'):
        for p in(0,1):
            x=C[max(0,i-p)]['w'][0][1]-.15;y=C[min(len(C)-1,i+p)]['w'][-1][2]+.25
            st=r.create_stream();st.accept_waveform(sr,np.r_[np.zeros(4800,'f4'),a[int(x*sr):int(y*sr)],np.zeros(4800,'f4')]);r.decode_stream(st);print(s,'|',st.result.text)
