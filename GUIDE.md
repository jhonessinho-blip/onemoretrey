# One More Trey: production guide

TikTok channel **@onemoretrey**. Audience: English speakers, mainly US. On-screen text and captions are always in English. The owner speaks Brazilian Portuguese.

## Style (the owner's rules)
- The format he called perfect: **split screen, same guy, two choices**. See `videos/one-more-trey-two-choices.mp4` and `videos/one-more-trey-same-paycheck.mp4`.
- Opening is fixed: top "SAME GUY.", bottom "SAME ___.", then the two choices in quotes. Date pill in the middle.
- **Realistic, everyday stories only.** He rejected a rocket story as unrealistic. Success can be shown (shop, house, car, savings).
- **Never repeat an idea.** New theme, new gags, new ending every time. Read LOG.md first.
- Main character Trey: white figure, orange cap with an up arrow, teal hoodie, orange sneakers. The cap means he is trying.
- About 35-40 s, 1080x1920, 30 fps, original motivational instrumental plus sound effects. One visual gag per scene.
- End with the two halves meeting and a short line (IT'S NEVER TOO LATE / START TODAY, DON'T FAKE IT / BUILD IT). Always a new line and a new way of meeting.
- No real people, brands, copyrighted characters or music, no invented statistics, no investment tips, no gambling or crypto, no body shaming, no self-harm themes.

## How to build (in `engine/`)
`pip install --break-system-packages skia-python numpy scipy`
- `lib.py` character, poses, sky, effects. `sc2.py` street, stall, crowd, car. `sc3.py` split screen (`frame`, `room`, `excuse`, `lab`). `sc4.py` paycheck story: the best template to copy.
- `person(c,i,...)` draws other people. `trey(...)` draws Trey.
- Write a new module (e.g. `ep_breakup.py`) with functions `f(c,t)` and a list `SC=[(f,seconds),...]`.
- Audio has two layers:
  1. **Sound effects only**: a script that sets `os.environ['DUR']`, does `from synth import *`, places effects with `put(...)`, `cash`, `ding`, `crowd`, `engine`, `knock`, and ends with `finish('sfx.wav')`. Example with many effects: `example_sfx_paycheck.py`.
  2. **Music** (the owner approved this sound on 2026-12-31: motivational instrumental, NO vocals): `motiv.make(...)`, then `motiv.mix(music, sfx, video, out, dur)`. Example: `example_music.py`. Change key, chord order, sections and seed for every video so that no two sound the same. Quiet piano for the sad or lonely part, full drums for the success, near silence before the turning point, then the big hit.
  Needs `apt-get install -y fluidsynth fluid-soundfont-gm` and `pip install --break-system-packages mido`.
- `python3 render.py MODULE preview out.jpg 1:0.5 1:2 ...`, look at it, and fix overlapping text, hidden faces and cut labels.
- `python3 render.py MODULE scenes ...` (two processes in parallel), then `python3 render.py MODULE join sfx.wav draft.mp4` (this also leaves `joined.mp4`, the silent video, for `motiv.mix`).
- Check the finished file: 1 frame per second contact sheet, duration, audio track present.

## How to publish
1. Commit and push the video to `videos/`.
2. Public link: `https://raw.githubusercontent.com/jhonessinho-blip/onemoretrey/main/videos/NAME.mp4`
3. Windsor.ai tool `tiktok_organic_create_video_post`, account from `get_connectors` (onemoretrey), `is_ai_generated: true`.
4. Add a line to LOG.md and push.
Never post the same video twice.

## Permission and checks
- On 2026-12-31 the owner gave standing permission to create and publish the channel's videos without asking each time. Do not ask him to approve or do routine steps.
- Before choosing a theme and before posting, read the real list of posts on TikTok (Windsor `get_data`, tiktok_organic: video_caption, video_views_count) AND LOG.md. The owner sometimes posts videos himself, with other captions. If unsure whether a video is already up, do not post it.
- Newest full example of an episode: `ep_breakup.py`, `example_sfx_breakup.py`, `example_music_breakup.py`.

## Second format: narrated spotlight ("dark" style)
Made on 2026-12-31 at the owner's request, from a reference he sent. NOT part of the daily routine unless he says so.
Black background, golden light beam from above, simple white peg figure with a small gold cap, neon green numbers, thin gold lines, about 28 s. English narration, captions of 2 to 4 words with one glowing keyword. Every number must be true arithmetic, never an invented statistic.
Files: `ep_onehour.py` (drawing), `example_voice_onehour.py` (narration and `tl.json` timing, Kokoro voice am_michael; the model files come from the GitHub releases of thewh1teagle/kokoro-onnx, tag model-files-v1.0), `example_audio_onehour.py` (mix).
