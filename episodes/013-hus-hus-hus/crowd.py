import subprocess,json,os
from concurrent.futures import ThreadPoolExecutor as T
def cu(*a):return subprocess.run(['curl','-s','-m','100',*a],capture_output=True).stdout
V=[v for v in json.loads(cu('https://api.elevenlabs.io/v1/voices'))['voices'] if v.get('category')=='premade' and v['voice_id']!='bfGb7JTLUnZebZRiFYyq'][:7]
def f(i):
    v=V[i];o=f'snd/hus{i}.mp3';r=cu('-o',o,'-w','%{http_code}','-X','POST',f"https://api.elevenlabs.io/v1/text-to-speech/{v['voice_id']}",'-H','content-type: application/json','-d',json.dumps(dict(text='[cheerful] Hus, hus, hus!',model_id='eleven_v4')));return v['name'],r.decode()
S={'cannon':('huge cartoon cannon fires, massive boom with rolling echo',2),'whoosh':('person launched into the sky, long comical whistle flying far away',1.5),'twinkle':('tiny bright star twinkle ding far in the sky',1),'fuse':('cannon fuse lit, hissing sparks',1),'reload':('heavy metal ball rolls into cannon barrel, clank and ram',1.5),'wheels':('heavy iron cannon rolling on street, squeaky wheels, stops',1.5),'tumble':('empty town wind, dry tumbleweed rolling, lonely',2.5),'pencil':('pencil crossing out a line on paper, quick scribble',.6),'landing':('person crashes into a grass field with a big thud and dirt',1.2),'wallbreak':('wall smashed through, bricks and planks falling',1.3),'ringing':('ear ringing tension drone, unsettling',1.5),'birds':('happy small town street ambience, birds and people',3),'bell':('small shop door bell jingle',.8)}
def g(k):
    p,d=S[k];return k,cu('-o',f'snd/{k}.mp3','-w','%{http_code}','-X','POST','https://api.elevenlabs.io/v1/sound-generation','-H','content-type: application/json','-d',json.dumps(dict(text=p,duration_seconds=max(.5,d),prompt_influence=.5))).decode()
with T(4) as e:print(list(e.map(f,range(len(V)))),list(e.map(g,S)))
