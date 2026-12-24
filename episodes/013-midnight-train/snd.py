import json,subprocess
from concurrent.futures import ThreadPoolExecutor as T
S={'train':('Inside an old night train carriage moving steadily, wheels clacking on rails, low hum, no voices, loop',12),
'horn':('Distant old night train horn, eerie, lonely, two notes',2.5),
'lock':('Heavy train doors slam shut and lock, big metallic clunk',1.6),
'open':('Old train doors slide open with a hiss of air',1.5),
'chime':('Creepy old train station announcement chime, three notes, tinny speaker with static',2),
'paper':('Newspaper rustling quickly',1),
'run':('One person running away very fast on a station platform, comedic',1.6),
'pop':('Funny quick cartoon pop, stamp',.6),
'hit':('Deep suspense cinematic impact, short tail',2),
'sting':('Sharp mystery reveal orchestral sting, short',1.6),
'horns':('Two magical pops growing horns, squishy cartoon',.9),
'ghost':('Soft ghostly whoosh, airy',1.4),
'slide':('Leather wallet sliding across a bench',.9),
'munch':('Potato chips crunch, one close bite',1),
'heart':('Nervous fast heartbeat, close',2.5),
'ding':('Tiny funny smirk sparkle ding',.8)}
def f(k):
    t,d=S[k];r=subprocess.run(['curl','-s','-m','80','-o',f'snd/{k}.mp3','-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/sound-generation','-H','content-type: application/json','-d',json.dumps(dict(text=t,duration_seconds=d,prompt_influence=.5))],capture_output=True,text=True).stdout
    return k,r
print(list(T(4).map(f,[k for k in S])))
