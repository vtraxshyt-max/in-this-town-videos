import subprocess,json
from concurrent.futures import ThreadPoolExecutor as T
B="hard-hitting Japanese trap beat, 150 bpm, shamisen riff, taiko drums, heavy 808 bass, original composition"
P={'hookA':(B+", explicit hype crowd chant. A rowdy male crowd shouts the hook clearly over and over from the very first second, no intro. Lyrics: \"Everybody's a fucking ninja! Everybody's a fucking ninja! Everybody's a fucking ninja! Hey! Everybody's a fucking ninja!\"",12000,False),
'hookB':(B+", explicit funny rap hook, angry male rapper with crowd backing vocals, vocals start immediately. Lyrics: \"Everybody's a fucking ninja! My mom's a ninja! My dog's a ninja! Everybody's a fucking ninja!\"",12000,False),
'bed':(B+", tense and playful underscore for a comedy story, sparse, builds to a battle, no vocals",64000,True)}
def g(k):
    p,ms,ins=P[k];r=subprocess.run(['curl','-s','-m','280','-o',f'snd/{k}.mp3','-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128','-H','content-type: application/json','-d',json.dumps(dict(prompt=p,music_length_ms=ms,force_instrumental=ins))],capture_output=True,text=True).stdout
    return k,r,'' if r=='200' else open(f'snd/{k}.mp3',errors='ignore').read()[:400]
with T(3) as e:
    for x in e.map(g,P):print(x)
