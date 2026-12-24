import subprocess,json,sys
from concurrent.futures import ThreadPoolExecutor as T
V='bfGb7JTLUnZebZRiFYyq'
L={'d1':'[cold, sinister, menacing whisper] Delete.','d2':'[dark, threatening, growling] Delete!','d3':'[sinister, voice shaking with excitement] Delete!','d4':'[deranged, shouting] DELETE!','d5':'[unhinged, screaming] DELETE! [manic, screaming] DELETE! [insane, screaming louder] DELETE! [completely insane, screaming at the top of his lungs] DELEEEEEETE!','laugh':'[deranged evil laughter] Ha ha ha ha ha!'}
def f(a):
    k,i=a;p=json.dumps(dict(text=L[k],model_id='eleven_v4',seed=100+i,voice_settings=dict(stability=0.0,similarity_boost=.75)))
    r=subprocess.run(['curl','-s','-m','90','-o',f'del/{k}_{i}.mp3','-w','%{http_code}','-X','POST',f'https://api.elevenlabs.io/v1/text-to-speech/{V}?output_format=mp3_44100_128','-H','content-type: application/json','-d',p],capture_output=True,text=True).stdout
    return k,i,r,(open(f'del/{k}_{i}.mp3','rb').read(200) if r!='200' else '')
print(list(T(3).map(f,[(k,i) for k in L for i in(0,1)])))
