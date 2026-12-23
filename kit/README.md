# In this town: video kit
1. `npm i` in r3/ (three, @fontsource/montserrat). Python: numpy soundfile sherpa-onnx.
2. asr.py: voice -> word times (sherpa-onnx parakeet-tdt-0.6b-v2-int8, from the k2-fsa/sherpa-onnx GitHub release asr-models).
3. voice.py: trims spoken stage directions, writes voice.wav and r3/timing.json.
4. r3/lib.js = characters and props, r3/sets.js = street, church, restaurant, outside, r3/main.js = shots and captions for this story.
5. Stills: `node render.cjs ../st 405 shots`. Full: `node render.cjs ../frames 1080 range <worker> 4`, workers 0-3 in parallel.
6. sound.py: effects, music, mix. Then ffmpeg frames + mix.wav.
Voice source paths in voice.py and asr.py are specific to the first episode.
