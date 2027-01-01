# One More Trey: production guide

TikTok channel **@onemoretrey**. Audience: English speakers, mainly US. Narration, on-screen text and captions are in English. The owner speaks Brazilian Portuguese.

## The format (owner's decision, 2027-01-01): 3D CONSTRUCTION VIDEOS
Every new video is a 3D diorama of a house or building that builds itself, like `videos/build-10x25-two-story.mp4` and `videos/build-grow.mp4`. Engine, helpers and steps: **read `build3d/README.md`**.
- Vertical 1080x1920, 45 to 58 s, English narration (am_michael), drone camera always moving, word-by-word captions, pills naming rooms, big yellow titles for sizes and steps.
- Fixed character: Trey, the builder with the yellow hard hat and orange vest. He opens and closes the video.
- Structure: hook with a size, a problem or a surprise in the first 2 seconds; foundation; walls; rooms one by one; a clever detail people learn from; the best part last; end with a question about the house.
- Every thing the narration names must be visible at that moment.
- Vary the concept every time (lot size, number of floors, shape, place, material, colours, story). Whenever it fits, tie it to money: building in stages, rental unit, small cheap home, wasted space.
- Honest: no invented prices, costs, statistics or savings promises. Believable plans: stairs that fit, doors to every room, windows. It is an illustration, not an engineering project.
- Two kinds, alternate them: **one house** (template `ep_grow.js`) and, asked for by the owner on 2027-01-01, **a whole complex** on a big lot: shops, homes, parking, leisure, the owner's house (template `ep_village.js`). At least one of the 3 daily videos is a complex.
- The older formats (`spotlight/`, `engine/`) are retired: do not use them unless he asks.

## Never repeat
Read LOG.md and the real posts first. New house, new idea, new ending question each time.

## How to publish
1. Commit and push the video to `videos/`, the scripts (`n_NAME.json`, `ep_NAME.js`) to `build3d/`.
2. Public link: `https://raw.githubusercontent.com/jhonessinho-blip/onemoretrey/main/videos/FILE.mp4`
3. Windsor.ai tool `tiktok_organic_create_video_post`, account from `get_connectors` (onemoretrey), `is_ai_generated: true`.
4. Add a line to LOG.md and push. Never post the same video twice.

## Permission and checks
- On 2026-12-31 the owner gave standing permission to create and publish the channel's videos without asking each time. Do not ask him to approve or do routine steps.
- Before choosing a theme and before posting, read the real list of posts on TikTok (Windsor `get_data`, tiktok_organic: video_caption, video_views_count) AND LOG.md. The owner sometimes posts videos himself, with other captions. If unsure whether a video is already up, do not post it.

- Keep each video under 40 MB (join3d.sh does this) so the repository does not grow too fast.
