# One More Trey: production guide

TikTok channel **@onemoretrey**. Audience: English speakers, mainly US. Narration, on-screen text and captions are in English. The owner speaks Brazilian Portuguese.

## The format (owner's decision, 2026-12-31): narrated spotlight, AT LEAST 35 SECONDS
Every new video uses this style. The older split-screen cartoon format (`engine/`) is retired: do not use it unless he asks.
- Black background, golden beam of light from above, dashed floor line, floating dust.
- Main character: simple white peg figure with a small gold cap. Other people are dark, dim figures without a cap.
- Thin gold outlines. Neon green for money or victory, blue for water, white and gold for the rest. Small spaced label plus one big glowing headline at the top.
- English narration (Kokoro voice am_michael). Captions of 2 to 4 words, exactly the narrated words, one glowing keyword per caption.
- One clear symbol per scene, something always moving, a new picture every 2 to 4 seconds.
- Music: motivational instrumental, NO vocals, different key, chords and seed each time, well below the voice.
- Length 35 to 45 s. `narrate` prints the duration: add lines or pauses if it is under 35.

## Topic (owner's decision, 2026-12-31 evening): MONEY AND GETTING RICH
Every new video is about money: earning more, saving, spending traps, building a skill or a small business, patience with money, looking rich against being rich. Show amounts on screen, stacks of cash and growth. Keep it honest: true arithmetic only, said clearly when it is an example; no promise that the viewer will get rich, no returns presented as guaranteed, no advice to buy a stock, crypto or product, no gambling, no get-rich-quick. The lesson is always something the viewer controls.
Best examples: `ep_penny.py`, `ep_bucket.py`.

## Stories
- A short parable or a piece of simple arithmetic about money, with discipline, patience or not quitting underneath. Hook in the first sentence, setback, turning point, one-line lesson, and an ending that points at the viewer (a question or a call to start).
- **Never repeat** a theme, symbol or ending. Read LOG.md and the real posts first.
- Realistic and honest: no invented statistics, studies or quotes, only arithmetic that is true. No get-rich promises, investment tips, gambling or crypto. No real people, brands or copyrighted characters. No body shaming, no self-harm themes. Do not retell a famous parable or a passage from a book: invent one.

## How to build (work in a copy of `spotlight/`)
1. `pip install --break-system-packages skia-python numpy scipy soundfile kokoro-onnx mido` and `apt-get install -y fluidsynth fluid-soundfont-gm`.
2. Voice model: download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from `https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/` into the working folder (do not commit them).
3. `n_NAME.py`: the script, with `narrate('NAME', L=[(sentence, [caption chunks with *gold* or #green#], pause), ...])`. Creates NAME.wav and NAME.json with the timing.
4. `ep_NAME.py`: `import spot; spot.load('NAME'); from spot import *`, scene functions `f(c,t)` with absolute time, `T(i)` = start of line i, and `draw,SC=film([(start,scene),...])`. Best examples: `ep_well.py`, `ep_bag.py`, `ep_onehour.py`.
5. `python3 pv.py ep_NAME out.jpg 1.0 2.5 ...` makes a contact sheet. Look at two frames per line. Fix overlaps, cut text, and pictures that do not match the words being said.
6. `s_NAME.py`: sound effects (`synth`), music (`motiv.make`) and `mix`. Copy `s_well.py`.
7. `python3 render.py ep_NAME scenes 1 3` and `scenes 2 4` in parallel, then `python3 render.py ep_NAME join NAME_mix.wav FINAL.mp4`.
8. Check the final file: 35 s or more, 1080x1920, audio present, contact sheet.

## How to publish
1. Commit and push the video to `videos/`, the scripts to `spotlight/`.
2. Public link: `https://raw.githubusercontent.com/jhonessinho-blip/onemoretrey/main/videos/FILE.mp4`
3. Windsor.ai tool `tiktok_organic_create_video_post`, account from `get_connectors` (onemoretrey), `is_ai_generated: true`.
4. Add a line to LOG.md and push. Never post the same video twice.

## Permission and checks
- On 2026-12-31 the owner gave standing permission to create and publish the channel's videos without asking each time. Do not ask him to approve or do routine steps.
- Before choosing a theme and before posting, read the real list of posts on TikTok (Windsor `get_data`, tiktok_organic: video_caption, video_views_count) AND LOG.md. The owner sometimes posts videos himself, with other captions. If unsure whether a video is already up, do not post it.
