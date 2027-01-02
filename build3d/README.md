# build3d: construction videos (the channel's format since 2027-01-01)
A 3D diorama that builds itself (three.js rendered by headless Chromium), narrated in English, with word-by-word captions.

## One episode = two files
- `n_NAME.json`: narration. Lines `["id", "text with *yellow* words", pause]`. `"b1|b2"` with `|` in the text = one spoken sentence split into two timed parts (sounds more natural than two lines).
- `ep_NAME.js`: the scene. Runs between `lib.js` and `tail.js` in ONE module, so never redeclare a lib name (X, Z, B, G, C, M, F, S, T, H, W, U, K is yours, cur, add, top...). It must define `K` (camera), `LB` (pills), `BIG` (big yellow titles), `evening(t)` (0 day..1 sunset), `update(t)`, and may define `SOUNDS`.

**Copy `ep_grow.js` as the template** (full example with phases, years, jar, people). `reference_two_story.js` is the older stand-alone first episode: use it for furniture, pool, barbecue, pergola, cars, excavator and rain-barrel snippets.

## Coordinates and helpers
x = 0..10 across the lot, y = height, d = depth from the street (0) to the back. Units are metres. Keep x in 0..10 (neighbour houses are at x<-2.5 and x>12.6, at d 4..16; another row starts at d 36).
- `at('b1',.5)` = time at 50% of narration part b1. Time everything with it, never with absolute seconds.
- `B(x0,x1,y0,y1,d0,d1,mat)` box; `cyl(x,y0,y1,d,r,mat)`; `sph(x,y,d,r,mat)`; materials `C('#hex')`, `M.wood/deck/tile/wet/conc/grass/dirt/brick/pave/water/roof/solar`, `glass, black, white, steel`.
- `G(time,style,x,d,()=>{...},y)` group that appears: `pop`, `drop`, `rise`, `slide` (slabs), `none`. Set `AN[AN.length-1].out=time` to make it vanish.
- `wall(paint,y0,y1,[brick0,brick1],[paint0,paint1])` gives a material that rises course by course, then gets painted. Use it in `wx(x0,x1,d,y0,h,[[a,b,sill,head],...],mat)` (wall along x) and `wd(d0,d1,x,y0,h,ops,mat)` (along depth). Openings get `winx`/`wind` windows or a door box. Floors: `F`=.28, `H1`=3.0, `S2`=3.2, `H2`=5.9.
- `tileRoof`, `solar`, `rail`, `lot`, `lamps`, `tree`, `plant`, `chair`, `bed`, `seat`, `car`, `person`, `pp` (person who pops in), `pose(p,t,'up|wave|point|laugh|walk|idle')`, `P0(p,x,d,rot,y)`, `rainFx`, `LAPSE.push([t0,t1,turns])` (days spinning by).
- `K` rows: `[time, camX,camY,camD, lookX,lookY,lookD, fov]`. Two rows .001 s apart make a cut. For a room seen from above, put the camera 10 to 13 m high, close to the room and slightly in front of it.
- `LB` rows: `['a',t0,t1,'TEXT',x,y,d,'#color']`; color 0 = big number.
- Sounds are automatic from all of this; `SOUNDS` adds `whoosh, coin, lapse, shine, splash, rain`.

## Whole complexes (city mode)
`ep_village.js` is the template. First line `//@city` switches the library to large scale: no default neighbours, far camera, wide shadows, every `G` group merged into few meshes. Lot there: x -25..35, d 0..100.
- `PREVIEW=[t0,t1,sceneTime]` opens with the finished complex, then cuts to empty land. Put two camera rows .01 s apart at the cut.
- Order that works: finished view, lot size, coloured zones with pills, one zone at a time from the street to the back, a clever detail (rain, sun, no cars), the best place last, final aerial with a summary and a "where would you live?" question.
- Count what is said: 40 spots means 40 spots drawn.

## Narrow lot and cutaway (ep_hole.js)
`ep_hole.js` is the template for a house squeezed between two buildings. Put the left neighbour and the left walls inside `leftG` (with `inL(()=>...)`) and shrink it in `update` to show the whole house cut open from the side; `farL` hides the default houses on that side. `flow(mkA(...))` draws moving arrows for sun and air. To set the sun yourself, change `sun.position` inside `update`.

## Steps
1. `bash setup.sh`
2. `python3 narrate3d.py NAME` (prints timings; final video = this length; aim for 45 to 58 s, never under 35)
3. `python3 render3d.py NAME still .5 a1:.9 b1:.5 ...` then LOOK at `sheet.jpg`. Two moments per narration part. Fix: thing named but not visible, wall hiding the room, label off target, floating parts, empty ground, first frame weak.
4. `python3 render3d.py NAME events` and `python3 mix3d.py NAME SEED KEY` (new seed each video, key -3..4)
5. `bash render_all.sh NAME` in the background (about 20 minutes; wait for `ok NAME_v6.mp4` and `ok NAME_v7.mp4` in the logs)
6. `bash join3d.sh NAME 8 ../videos/build-NAME.mp4` and LOOK at `cs.jpg`.

## Look and originality
Inspired by 3D construction explainers, but never a copy: own houses, own script, own character (Trey, yellow hard hat and orange vest). Do not copy another creator's house, text or character.
