# READ FIRST: new direction (owner, 2026-12-23) - this overrides everything below that disagrees

**PAUSED BY THE OWNER (2026-12-24 evening, New York): make, render, schedule and post NOTHING until the owner says to continue. Both daily tasks were turned off; do not turn them back on yourself.**

The owner scrapped the old style ("bland and generic") and gave a reference: a hugely imaginative "In this town" adventure (a whole city on a giant sea animal).
- STATUS: APPROVED by the owner on 2026-12-23 after a sample. Every daily video uses this style. The old snowman and HUSS posts were cancelled at the owner's request (drafts): never schedule them again.
- 010 (Kragg): the owner already posted it on their TikTok by hand on 2026-12-23. Never post it on TikTok again; on YouTube only if they say so.
- 2026-12-24 is covered by 010, which the owner posts by hand with their own song (009 is only a draft): do not add another for that day. The next daily slot is 2026-12-25 17:00 ET.
## MAIN CHARACTER (owner, 2026-12-24; overrides every older rule about heroes and new casts)
- The hero of EVERY video is the owner's own Roblox avatar: all white, shaggy white hair, thick black ^ ^ eyes, red laughing mouth. Build it with `new Rob(scene,{ava:1})` from `episodes/013-hus-hus-hus/ava.js` (textures in its `av/` folder). It must stay 1:1 with the owner's picture: no hats, headphones, other clothes or colours unless the owner asks.
- There is only ONE of him in a video: never clones, look-alikes or background copies. Nobody else is all white or has that hair or face.
- Everyone else is also a `Rob` (same blocky body, cloth folds, soft shading, thick line faces) with their own hair, clothes and colours, new each video. No ink outlines, no cel shading: call `soften(S)` after building the scene.
- When he curses he must look FURIOUS (owner, 2026-12-24): slanted brows, shouting or gritted teeth, shaking, red screen edges, face clearly visible, never smiling. See `CU` and `cuss()` in `episodes/013-hus-hus-hus/_body.js`.
- Check: `bash avr.sh` puts him next to the picture.

- **AUDIENCE = TEENS AND UP, "made for kids" = NO (owner, 2026-12-23).** For every NEW video, from the 2026-12-25 slot on. The video itself must really be for that audience, not just the switch: anime fights, power scaling, mind games, betrayal, real stakes and losses, dry or absurd jokes, teen or adult heroes. No cute-pet or little-kid stories, no toy or nursery look, no words like "kids" or "for kids" in title, description or tags. Still clean: no swearing, gore, sexual content, drugs or real people. If a finished story is clearly aimed at children anyway, rewrite it; never just mark it "not for kids". The three videos already posted keep their setting.
- BEST example to copy from now on: `episodes/010-kragg/` (the owner was not proud of the older avatars and found the older stories bland). fighter.js = anime fighters: cel shading, ink outlines, real hair locks, elbows and knees, poses in PO; sets.js = towns, ruins, desert, moon, flat anime auras, impact stars, smashable buildings; sound.py = battle theme. Use the `Fighter` class for every character, not `Avatar`, `Kid` or `Char`. Story: big stakes, fights, losses, a transformation, a joke every few seconds, an ending that loops. Older example: `episodes/009-not/` (school.js = world, auras, swords; main.js = shots, impact frames, speed lines; put loud hits after a punch word, not on it). Also `episodes/008-lava/` (lava.js = towers, volcano, dragons, cave; main.js = all shots; sound.py).
- **NEVER REPEAT THE STORY SHAPE (owner, 2026-12-23: "same scripts in different fonts").** Used up, do not use again: kid + funny pet, funny grandma, useless mayor,
  "so I did something nobody had ever done", a trip to a scary place that turns out kind, "it was never a monster/rock", ending on a second creature.
  Before writing, read the last three stories in `episodes/*/story.txt` and change ALL of: narrator, kind of story, cast, structure, joke style, ending. Rotate shapes, with an anime feel:
  the strongest who hides it; a genius who wins by thinking (mind games, a plan revealed at the end); a rival tells it; tournament; heist; time loop; detective case;
  team of misfits; villain's day off; body swap; school of magic (009); survival game; ranked guild quests; someone reborn as a useless thing. Own characters only.
- **Music must be HEARD, and never synthesised with numpy (owner called that "terrible music").** Make an original instrumental per episode with the ElevenLabs Music API (sections timed to the story), run the speech check on the song alone to be sure it has no vocals, and mix it at ONE steady volume, about 9 dB under the voice: audible but clearly in the background. Do not muffle, duck, cut, EQ or change the song to match the story (owner, 2026-12-23: too loud, and the suspense changes "made it sound really crappy"). Never use "Numbers" by Temporex or any version of it in a posted video.
- **Idea:** one enormous, never-seen world with its own logic, built from a movie or anime idea with a big twist (giant walls, monsters, tournaments, heists, time loops,
  space...). Never a small household joke. Never retell the reference or any real film/anime, and use none of their characters, names or designs.
- **Story, 85-110 s:** impossible place -> how daily life works there -> hero (teen or adult) -> one problem -> clues planted as throwaway jokes -> hero does what nobody
  ever did -> a NEW place -> reveal that explains every clue -> warm ending -> last line that opens it again. Deadpan, short, concrete lines.
- **A completely new world, scenery and palette every episode**, with at least 3 different places. Giant scale, wide moving cameras, new shot every 1.5-2.5 s.
- **Meme cameos in SOME videos:** one or two quick references to any big, kid-safe meme of the last year or older, dropped in for a second as a reaction
  (not only "huss"). Never the subject of the video; recreate the gesture or phrase, never use the clip, sound or a copied character.
  The owner asked for original meme audio (2026-12-23): use a real recording only when its licence clearly allows it (public domain, CC0, or one the owner has rights to; note the source in log.md). Otherwise make a sound-alike effect ourselves. Never rip audio from TikTok or YouTube.
- **How to build one:** copy `episodes/007-wall/` as the starting point (main.js = opening + post effects, story.js = shots, world.js = town/people, room.js = second place, sound.py).
  Write a NEW world; do not reuse the town. `work/stills.sh` renders two stills of every shot with 4 workers; look at all of them, fix, then render.
  Common faults: held objects hiding faces, runners crossing the camera, things lifted before the hand grabs them, loud effects over words (check with ASR).
- **Look:** `work/ep7` -> `episodes/007-wall/`: world.js (baked instanced town, detailed faces, day/night, giant), main.js (glow and colour grade, one yellow word at a time).

# Daily "In this town" Short

Owner's choices: a new Short every day at 17:00 America/New_York, posted without asking first, **made for kids = no, aimed at teens and up (changed 2026-12-23)**,
faceless channel. Metricool brand 9180993 (YouTube). Each run makes the video for the NEXT free 17:00 slot (normally tomorrow).

## Steps
1. If this folder is missing, clone it again. `git pull`, then `bash setup.sh` (about 1 minute).
2. `getScheduledPosts` for the next 3 days (drafts do not count). Fill the first free 17:00 slot; if the next two are both taken, stop. Check again
   right before scheduling, because another chat may have filled it: never double-post.
   Also check that the previous post went out; tell the owner if it failed.
3. **Funny first, built on a trending meme (owner's request, 2026-12-23): follow "Memes and comedy" below.** Idea: search the web for what is trending with teens and young adults now (anime, games, memes) (seasons, school, games, food, animals, funny formats).
   Use the theme, never someone else's script, characters, song, logo or footage. Read `episodes/log.md`; do not repeat a rule, twist or set-up.
4. Story, 45-75 s: "In this town, ..." one absurd rule, a hero, planted details, escalation, a twist that pays off a planted detail.
   Clean, for teens and up: no brand names, real people, dating, violence beyond slapstick, scares, swearing, or requests to comment or subscribe.
5. Voice: ONLY the owner's ElevenLabs voice "Adam - Distinct, Deep and Engaging" (id bfGb7JTLUnZebZRiFYyq, eleven_v4), for every line.
   Write `story.txt` (captions split by `|`, `#m` `#g` `#b` before a chunk = speaker colour), run `python3 kit/tts11.py story.txt` in the
   episode folder: it writes `voice.wav` and `timing.json` with exact word times. The network proxy adds the API key. If the key, voice or
   credits are missing, skip the day and tell the owner; never use another voice. Transcribe (see `kit/check_words.py`) and compare with the script.
6. Picture: copy `kit/r3` to `work/ep`, reuse `lib.js` (cast, props) and `sets.js` (street, church, restaurant, outside), add what the story
   needs, write new shots in `main.js`. New story means new gags, looks and at least one new set or big prop. Every cut and gag lands on its word.
7. Check: `node render.cjs <out> 405 shots`, look at every still, and frame strips of fast action. Fix cropped heads, cameras inside things,
   hidden faces, clipped text, captions over mouths. No fast flashing lights (keep pulses slow and smooth).
8. Sound: adapt `kit/sound.py` (own music and effects; music about 16 dB under the voice). Transcribe the mix: every word must survive.
9. Render 1080 with 4 parallel workers in the background, assemble with ffmpeg (crf 21, faststart), check a sheet of the final file.
10. Upload: put the mp4 alone in a fresh orphan commit on branch `media`, force-push ONLY that branch, and only when every earlier post already has its static.metricool.com copy (keeps the repository small;
    Metricool keeps its own copy). Use the raw.githubusercontent.com link with the commit SHA.
11. `createScheduledPost`: youtube, type short, public, madeForKids false, category FILM_ANIMATION, title "In This Town, ..." (max 70 characters),
    short description, 3-5 hashtags. Confirm the reply shows PENDING and a static.metricool.com media link.
12. Add a line to `episodes/log.md`, save the episode's `main.js` as `episodes/NNN-name.js`, commit to `main`, push.
13. Send the owner the video and two or three lines: title, idea, time it goes out.

If a check fails and cannot be fixed, skip the day and say why. Never post a broken video. Never put the owner's name or email in public text.

Best starting point: `episodes/004-presents/` (living presents, snowy houses with doors, Christmas living room, day/dusk/night moods), `episodes/003-power-levels/` (street cast, floating numbers, pigeon, Brick, gym teacher, babies) or `episodes/002-snowmen/`
(snowmen, snowy street, classroom, pizza shop). Both find times by caption text with `at('...')`, also in `sound.py`.

## Setting up a fresh chat (each day starts in a new one, to save tokens)
- Read only: this file, `episodes/log.md`, `kit/README.md` and the ONE episode you build on. Do not print whole files twice.
- `mkdir -p work/ep && cp -r kit/r3/. work/ep/ && cp episodes/003-power-levels/*.js work/ep/ && cp kit/tts11.py work/ep/`
- `kit/check_words.py` transcribes `work/s16.wav` (16 kHz mono); run it from `work/` with `venv/bin/python ../kit/check_words.py`.
- `bash kit/sheet.sh <dir>` makes contact sheets of stills: look at those, not at single frames.
- Voice speed is 1.2x (owner's choice, set in `kit/tts11.py`). Never print the audio data or any key.
- 9:16 framing: visible width = 0.65 x distance at fov 60. Sprites and signs need that much room.
- `git push origin main` needs push access to vtraxshyt-max/in-this-town-videos (attach it with add_repo, access push).
- Keep the last word free of sound effects, and hold the final gag about 1.5 s after it. Faces must sit above the caption line (0.715 of the height).

## Memes and comedy (every new video)
- Each run, search for the memes trending THIS week and build the story on one main meme; a second may be a quick gag. Skip memes that have died.
- The meme is part of the plot, not a sticker: heard or seen in the first 3 seconds, repeated about three times with each one bigger,
  and used again in the twist or last line.
- Aim for a joke every 5 seconds or so: deadpan narration, silly faces, slapstick, overreactions, absurd escalation. Funny beats cute or touching.
- Put the meme phrase in the title when it fits, and one meme hashtag.
- Use the phrase, rhythm and situation, performed fresh by Adam and our own characters. Never the original audio clip, footage, song, script,
  a real person's name or likeness, or someone else's character. Skip memes that are sexual, violent, hateful or about drugs: the channel stays clean.
- Known now (December 2026, check they are still alive):
  - "Huss huss huss": heavy effort breathing while grinding or locking in as everyone else has fun; it spread from an "In this town" video, so do not retell that one.
  - "Ahhh, almost, almost": a painful near miss, said again and again as it keeps failing.
  - Also around: aura points gained and lost, 6-7.
- Used: "everyone must go huss huss huss" (episode 6). Starter idea not used yet: a town where everything misses by one inch and all people can say is "ahhh, almost, almost".

## Characters: random Roblox-looking avatars (owner's request, 2026-12-23; REPLACED by `Fighter` in episodes/010-kragg/fighter.js, see the top)
- Everyone in every new video is an `Avatar` from `kit/r3/avatars.js`, never the old hand-made `Char` cast. `new Avatar(scene, seed)` gives a random
  blocky player (flat printed face, printed shirt, silly hat, odd skin colour); pass options to fix parts, as in `episodes/006-huss/main.js` (HERO, STR, ...).
- Use a NEW hero and new seeds every episode, so the cast always changes. Mix colours, hats and faces; put crowds of them in the town.
- Our own designs only: no real player's avatar, no Roblox logo, no copied catalogue items.
- `kit/r3/props.js` has the toaster, hamster, chicken (wears any hat), traffic light, toilet, `room()` and `kitchen()`.
- Best starting point now: `episodes/006-huss/` (fast meme comedy, `huss()` breathing move, big meme captions, crowd shots, drop music in `sound.py`).
- Reset every scaled or recoloured thing at the start of each shot: four workers render different seconds, so nothing may depend on earlier frames.

## Characters and episode 011 (2026-12-23)
- The owner noticed when avatars repeat: every video needs a visibly NEW cast. Best cast kit now: `episodes/011-notebook/blok.js` (`Blok`: classic block bodies, painted clothes with folds, simple or anime faces, hats, headphones). Change hair, clothes, hats, colours and skin every time; do not reuse episode 011's cast.
- The owner loved the scenery of 011 (`places.js`: rainy neon city, rooftop chess, plane cabin, notebook on a desk).
- 010 is the owner's to post by hand. 011 is scheduled for YouTube 2026-12-24 09:00 ET at the owner's request with our original beat (`episodes/011-notebook/song.mp3`, one steady level about 16 dB under the voice). It does NOT fill the 2026-12-25 slot.
- Hashtags (owner's wish, replaces the 3-5 rule): lots of them, about 20-25 in the description plus about 25 search tags (under 500 characters), all matching the video, never over 60.
- Used-up story shape: genius with a rule notebook and a forgotten best friend.
