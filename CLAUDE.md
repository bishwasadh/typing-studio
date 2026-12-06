# Typing Studio: notes for Claude

Read this first when the owner asks for a change. It tells you where the app lives, how it is built and how to ship a new version.

## Where it lives

| What | Value |
|---|---|
| Live app (claude.ai artifact) | https://claude.ai/artifact/EXekeUFZrZtGKZobY3NQsn |
| Artifact slug | `6d8e61a9-b1f5-4faf-85d9-026745423705` |
| Source of truth | `index.html` in this repo (one self-contained file) |
| Owner's desktop shortcut | `C:\Users\bishw\Desktop\Typing Studio.url` (copy in `tools/`) |
| Declared capabilities | `db`, `user`, `sample`, `desktop` |

## How to ship a change

1. Edit `index.html` here.
2. Run the smoke test: `python3 tools/smoke_test.py` (needs Playwright). It types into every view and fails on any page error.
3. Publish to the **same** artifact, so the owner's link, shortcut, installed app and saved progress keep working:
   - get the live version with `get_artifact` (slug above);
   - call `publish_files` with `slug`, `base_version`, `files: [{as: "index.html", path: <abs path>}]`, mode patch, and a short `label`.
   - Never create a new artifact for an edit.
4. If you add or remove a capability, call `declare_capabilities` with the **whole** list (currently `{db:{}, user:{}, sample:{}, desktop:{}}`): declare before publishing code that needs a new one.
5. Commit and push to this repo with a clear message.

## Code map (`index.html`)

All CSS sits in small `<style>` blocks just above the HTML section it styles. All JS sits in one `<script>` block at the end, split by `/* ---------- name ---------- */` comments:

| Section | What it does |
|---|---|
| constants (top of script) | `ORDER` (letter unlock order), `WORDS`, `CODE` lines, `LAYOUTS` (QWERTY/Dvorak/Colemak rows), `COLF` (finger per column), `SH` (shifted symbol → base key), `DEF()` (default state) |
| layout maps | `buildMaps()` builds `FM` (key → finger 0–9), `HOME` (finger → home key), `needed(ch)` (char → key + shift) |
| keyboard | `buildKB()` renders the keyboard; `kbLook()` applies finger zones, label fade and weakness heat |
| hands | `buildHands()` draws the SVG hands; `reach(f)` shows a finger's keys |
| stats | per-key EMA speed and error rate (`stat`, `conf`), `focusKey`, `checkUnlock`, `weakKeys`, `slowPairs`, `streak` |
| text generators | `GEN.letters/words/numbers/symbols/code/pairs/custom/ai/test` and `COURSES` (chips in Practice) |
| session | Practice and Speed test engine: `restart`, `press`, `back`, `live`, `finish`, results, hesitation heat, replay, ghost |
| visual guide | `guide()`/`show()` light the next key, move the finger, draw the arrow; `flash`, `beep` |
| warm-up | the "home position" overlay (press F then J) |
| game | Falling words (`gStart`, `gLoop`, `gPress`, `gOver`) |
| awards | `AW` list `[id, name, description, test(S, ctx)]`; add a badge by adding a row |
| progress view | dashboard: KPIs, SVG speed chart, key strength map, slow pairs, 28-day calendar |
| chrome | top bar (streak, goal ring), toast, `head()` for the session header, `route()` for `#practice #test #games #stats #awards` |
| events | all click and key handlers; `onKey` dispatches to warm-up, game or session |
| Claude: sync and AI text | cross-device sync through `db` and "Write me text" through `sample` |
| desktop app | Install app button and the app icon drawn on a canvas |

## Data

- State object `S` (defaults in `DEF()`), saved to `localStorage["typing-studio"]` on every change.
- Synced copy: db document `data/users/<user.id()>/progress` = `{state: JSON string of S, ts}`. On load, the newer `ts` wins. Writes are debounced 4 s, one at a time.
- Key fields: `keys` (per-letter `{n, ema, er}`), `bi` (letter pairs), `hist` (last 80 results `{w,a,m,d}`), `days` (ms practised per local date), `best` (best wpm per test length), `awards`, `unlocked`, settings (`hint`, `kbv`, `zones`, `hands`, `heat`, `stop`, `sound`, `fs`, `layout`, `goal`, `target`).
- If you rename or reshape a field, keep reading the old shape so saved progress is not lost.

## Design rules

- Graphite keyboard look, Manrope for UI, JetBrains Mono for typing text. Finger colours `--f0`…`--f4` are used only as light (underlines, glow), never as pastel fills.
- Colours come from CSS variables with `light-dark()`; check both themes and a 390 px phone width.
- Values that come from storage or Claude are escaped with `esc()` before they go into HTML.

## Ideas not built yet

Other languages and the Canadian French (CSA) keyboard; dead-key accents; multiplayer races.
