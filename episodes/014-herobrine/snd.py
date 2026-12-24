import json,subprocess
from concurrent.futures import ThreadPoolExecutor as T
S={'place':('Placing a heavy sand block, soft blocky thud, game',.6),
'fizz':('Failed magic fizzle, sad little poof',1.2),
'dark':('Sky suddenly goes dark, deep ominous whoosh and rumble',2.5),
'roar':('Giant three headed undead monster shriek roar, terrifying, echo',2.5),
'blast':('Huge explosion destroying a building, debris falling',2.5),
'skull':('Fast magic projectile fired, dark whoosh',1),
'swing':('Fast sword swoosh through air',.7),
'clink':('Weapon bouncing off hard armor, metallic clink, comedic',.7),
'arrow':('Bow shot, arrow whoosh and thunk',.8),
'yeet':('Person thrown through the air, cartoon whoosh, then distant bonk',1.6),
'fire':('Flint and steel lighting a small fire, whoosh',1.2),
'thunder':('Single massive lightning strike right here, crack and thunder',2.5),
'steps':('Slow heavy footsteps on stone, four steps, ominous',2.8),
'punch':('Powerful anime punch impact, deep bass',1.2),
'cheer':('Small crowd of people cheering and clapping happily outside',3),
'lampoff':('Street lamp power shutting off, electric clunk',.8),
'boom':('Epic deep cinematic impact hit, short tail',2),
'heart':('Slow dark heartbeat, close, tense',3),
'riser':('Short horror tension riser ending abruptly',2),
'ding':('Tiny funny sparkle ding',.8),
'wind':('Dark eerie wind outdoors, low, no music, loop',10)}
def f(k):
    t,d=S[k];r=subprocess.run(['curl','-s','-m','80','-o',f'snd/{k}.mp3','-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/sound-generation','-H','content-type: application/json','-d',json.dumps(dict(text=t,duration_seconds=d,prompt_influence=.5))],capture_output=True,text=True).stdout
    return k,r
print(list(T(4).map(f,[k for k in S])))
