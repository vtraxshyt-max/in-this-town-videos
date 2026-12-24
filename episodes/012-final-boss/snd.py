import json,subprocess
from concurrent.futures import ThreadPoolExecutor as T
S={'sneeze':('One huge monstrous cartoon giant sneeze, achoo, enormous blast of wind, big hall echo',2.2),
'rewind':('Fast tape rewind sound of a whole world going backwards, whoosh in reverse, ends abruptly',1.6),
'doorhit':('Person bonks into a heavy wooden castle door, comedic thud with wood rattle',1.2),
'doorslam':('Gigantic heavy castle door swings open violently and smashes, massive metallic impact, echo',2.5),
'fire':('Big magic fireball launched and flying past, roaring whoosh',1.8),
'chair':('Heavy wooden chair thrown and smashing to pieces on stone floor',1.6),
'bite':('One close up crunchy sandwich bite',1),
'level':('Bright short retro game new item jingle, two notes, chiptune',1),
'gameover':('Short sad retro game over descending tones, chiptune',1.4),
'swing':('Fast sword swoosh through air',.7),
'clash':('Powerful anime sword clash, bright metallic ring',1.2),
'grunt':('Deep monster exhausted straining groan, one push up, armor creaking',1.8),
'spikes':('Metal spikes shooting out of the floor, sharp metallic shing',1),
'boom':('Epic deep cinematic impact hit, short tail',2),
'meadow':('Calm sunny meadow with birds and soft breeze, no music',10),
'lava':('Deep volcano rumble with lava rain hissing outside, no music',10),
'steps':('Armored heavy boots walking on stone, five steps, echo',2.5),
'ding':('Tiny funny smirk sparkle ding',.8)}
def f(k):
    t,d=S[k];r=subprocess.run(['curl','-s','-m','80','-o',f'snd/{k}.mp3','-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/sound-generation','-H','content-type: application/json','-d',json.dumps(dict(text=t,duration_seconds=d,prompt_influence=.5))],capture_output=True,text=True).stdout
    return k,r
print(list(T(4).map(f,S)))
