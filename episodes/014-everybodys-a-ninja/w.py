import json,subprocess,base64
V='bfGb7JTLUnZebZRiFYyq';t="So in this world, everyone's a ninja. My dog's a ninja. My mom's a ninja."
r=subprocess.run(['curl','-s','-X','POST',f'https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=mp3_44100_128','-H','content-type: application/json','-d',json.dumps(dict(text=t,model_id='eleven_v4'))],capture_output=True);d=json.loads(r.stdout)
open('w.mp3','wb').write(base64.b64decode(d['audio_base64']));a=d['alignment'];s=a['character_start_times_seconds'];e=a['character_end_times_seconds'];i=0;W=[]
for w in t.split():W.append([w,round(s[i]/1.3,2),round(e[i+len(w)-1]/1.3,2)]);i+=len(w)+1
subprocess.run('ffmpeg -v error -y -i w.mp3 -af atempo=1.3 -ar 48000 -ac 1 w.wav',shell=True,check=True)
json.dump(W[:7],open('w.json','w'));print(W[:9])
