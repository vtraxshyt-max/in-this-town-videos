# Daily "In this town" Short

Owner's choices: a new Short every day at 17:00 America/New_York, posted without asking first, **made for kids = yes**,
faceless channel. Metricool brand 9180993 (YouTube). Each run makes the video for the NEXT free 17:00 slot (normally tomorrow).

## Steps
1. If this folder is missing, clone it again. `git pull`, then `bash setup.sh` (about 1 minute).
2. `getScheduledPosts` for the next 3 days. If tomorrow's 17:00 slot already has a post, stop: never double-post.
   Also check that the previous post went out; tell the owner if it failed.
3. Idea: search the web for what is trending with kids and families now (seasons, school, games, food, animals, funny formats).
   Use the theme, never someone else's script, characters, song, logo or footage. Read `episodes/log.md`; do not repeat a rule, twist or set-up.
4. Story, 45-75 s: "In this town, ..." one absurd rule, a hero, planted details, escalation, a twist that pays off a planted detail.
   Kid-friendly: no brand names, real people, dating, violence beyond slapstick, scares, swearing, or requests to comment or subscribe.
5. Voice: ONLY the owner's ElevenLabs voice "Adam - Distinct, Deep and Engaging" (id bfGb7JTLUnZebZRiFYyq, eleven_v4), for every line.
   Write `story.txt` (captions split by `|`, `#m` `#g` `#b` before a chunk = speaker colour), run `python3 kit/tts11.py story.txt` in the
   episode folder: it writes `voice.wav` and `timing.json` with exact word times. The network proxy adds the API key. If the key, voice or
   credits are missing, skip the day and tell the owner; never use another voice. Transcribe (see `kit/asr.py`) and compare with the script.
6. Picture: copy `kit/r3` to `work/ep`, reuse `lib.js` (cast, props) and `sets.js` (street, church, restaurant, outside), add what the story
   needs, write new shots in `main.js`. New story means new gags, looks and at least one new set or big prop. Every cut and gag lands on its word.
7. Check: `node render.cjs <out> 405 shots`, look at every still, and frame strips of fast action. Fix cropped heads, cameras inside things,
   hidden faces, clipped text, captions over mouths. No fast flashing lights (keep pulses slow and smooth).
8. Sound: adapt `kit/sound.py` (own music and effects; music about 16 dB under the voice). Transcribe the mix: every word must survive.
9. Render 1080 with 4 parallel workers in the background, assemble with ffmpeg (crf 21, faststart), check a sheet of the final file.
10. Upload: put the mp4 alone in a fresh orphan commit on branch `media`, force-push ONLY that branch (keeps the repository small;
    Metricool keeps its own copy). Use the raw.githubusercontent.com link with the commit SHA.
11. `createScheduledPost`: youtube, type short, public, madeForKids true, category FILM_ANIMATION, title "In This Town, ..." (max 70 characters),
    short description, 3-5 hashtags. Confirm the reply shows PENDING and a static.metricool.com media link.
12. Add a line to `episodes/log.md`, save the episode's `main.js` as `episodes/NNN-name.js`, commit to `main`, push.
13. Send the owner the video and two or three lines: title, idea, time it goes out.

If a check fails and cannot be fixed, skip the day and say why. Never post a broken video. Never put the owner's name or email in public text.

Best starting point: `episodes/002-snowmen/` (main.js has the snowmen, boss, snowy street, classroom and pizza shop, and finds times by
caption text with `at('...')`; sound.py does the same for effects). Run it in a copy of `kit/r3` at `work/ep`.
