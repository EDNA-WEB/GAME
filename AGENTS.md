# FROM ZERO TO HERO – instructions for coding agents (Codex, Claude, …)

3D story game for PC (Electron; Steam planned) and browser. A small bullied boy, Edward, builds rockets in the dark town of Blackwood.
Tone: harsh, dark, ironic, in the spirit of "Bully". Written in plain JavaScript + three.js r170. No bundler, no framework.

**The owner speaks Slovak, usually without diacritics. Answer him in simple Slovak, short. Tell him progress during long work.**

## Run and test
- Browser: `npm run serve`, open http://localhost:8123 (it must be served over HTTP, not opened as a file).
- Desktop window: `npm install`, then `npm start`.
- Test: `pip install playwright pillow && playwright install chromium`, then `npm test` (= `python3 tests/smoke.py`). Must print `SMOKE OK`. Run it before every commit that touches `game/`.
- Windows build: `npm run pack:win` → `dist/`.
- `?test=1` in the URL exposes internals on `window` (G, TR, acts, tick, R, cam_, …) for tests. Do not depend on them in game code.

## Layout
| Path | What |
|---|---|
| `game/index.html` | page, CSS, all DOM overlays |
| `game/game.js` | the whole game (~50k lines). **This file is the source; it is not generated any more.** Sections are marked with `// ====` and `// ----` comments: `grep -nE "^// (={3,}|-{3,})" game/game.js` |
| `game/post.js` | post-processing for High quality: AO, screen-space reflections, bloom, depth of field, light shafts, colour grading |
| `game/car.js crane.js lab.js outside.js shop.js wallet.js crazy.js` | separate mini-scenes and models |
| `game/a/*.json` | binary packs: JSON array with one base64 string of gzip data (meshes, animation clips, voices) |
| `game/a/*.jpg` | textures; `lm_*.jpg` are baked lightmaps, `*_n.jpg` normal maps |
| `electron/` | desktop shell |
| `tools/build/` | Blender (`bpy`) scripts that made the assets, voice lines (`*.txt`), exporters |
| `tools/blend/`, `tools/textures/` | source scenes and textures |

## How the code works
- Coordinates in game logic are **Z-up metres** `(x, y, z)`; in three.js world space that is `(x, z, -y)`. `yaw`: 0 = −y, PI = +y, PI/2 = +x. `FZ = -2.52` is the ground floor of the house.
- `G` = game state (`G.st` = 'walk', 'film', 'menu', 'fight', 'school', …; `G.clk` = minutes of the day; `G.euro` money; `G.c1`, `G.c2`, `G.sq` story progress). `TR` = hero position. `tick(dt)` = one step. `zoneOf(x, y)` = name of the room.
- `acts` = things the player can use (E): `{ id, z: 'zone zone', text, ok(), pos(), run() }`.
- Interiors sit far away on the x axis: church −8000, museum −9000, town hall −10000, hospital −11000, cinema −12000, library −13000, garage −14000. They are registered in `PLS` (data) and `PLF` (logic). Copy one of them for a new interior.
- Cutscenes are async scripts: `ceS`, `cin`, `shot(camera, target, fov)`, `lsay`, `ln`, `slp`, `blk`. **Every wait must respect skipping (`CE.sa`)**: the player can hold Space or the Skip button.
- Materials: `mat(name, lightmap)` with definitions in `defs`. Static rooms use baked lightmaps, `DAY` and `LAMP` uniforms change them by time of day. Characters use environment maps `envs[i]`.
- Settings and saves are in localStorage under `mr_*`. Never rename existing keys; old saves must keep working.
- Quality levels: Auto, Low, Medium, High. Anything expensive belongs only to High (`postOn`) and must be off when `LITE` is true.

## Hard rules
1. No gore. Violence towards children is never shown (screen goes dark, only consequences are told). Wetting scenes stay decent and are never mocking close-ups. Nothing sexual.
2. No real brands. Exception by the owner's wish: "H&M Coffee House". **Remind him before release that the name collides with the H&M trademark.**
3. Money and documents are invented (Blackwood dollars), never copies of real banknotes or IDs.
4. Voices are English, subtitles Czech; UI text is English. Spoken text is looked up by exact string in `game/a/voice.json`: **changing one letter of a spoken line makes it silent.** New lines need new recordings (`tools/build/mkvox.py`), otherwise list them in `TODO.md`.
   Extra lines live in `game/a/voice_x.json` (made by `tools/build/voice_x.py`). If you change the hero's voice, re-record those too.
   Never use `alert`, `confirm` or `prompt`: they do not work in the web version. Draw dialogs in the game.
5. Use only assets with a clear free licence (CC0, MIT, …) and record them in `CREDITS.md`.
6. Do not commit builds (`dist/`), `node_modules`, or files above 50 MB.
7. Do not reformat whole files. Formatting is `prettier --print-width 140 --single-quote`; reformatting creates conflicts with the other agent.

## Working together
Two agents work on this repo. Work on a branch (`codex/<topic>` or `claude/<topic>`), keep changes small, open a pull request into `main`.
Before starting, read `TODO.md`, write your name at the task you take, and avoid tasks taken by the other agent. After finishing, move it to "Hotovo".
