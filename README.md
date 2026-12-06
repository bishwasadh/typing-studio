# Typing Studio

A visual touch-typing trainer. The next key lights up on a graphite keyboard, a pair of hands shows which finger to use, and lessons add letters as you improve.

**Open the app:** https://claude.ai/artifact/EXekeUFZrZtGKZobY3NQsn

## Features

- **Practice courses:** adaptive Letters lessons, plus Common words, Numbers, Symbols, Code, Weak pairs, My text, and Write me text (Claude writes a paragraph on any topic).
- **Visual guide:** the next key glows in its finger's colour, an arrow shows the reach from the home row, and the guide hand moves its finger toward the key. Hints can be set to always, only when you pause, or off.
- **Learn without looking:** key letters can fade as you improve or be hidden completely.
- **Speed test:** 15 seconds to 2 minutes, optional capitals, punctuation and numbers, and a ghost marker that races your best.
- **Results:** shows where you paused, with a 2× replay of your typing.
- **Falling words:** a game that uses only the letters you have unlocked.
- **Progress:** a speed chart, key-strength map, slowest letter pairs and a 28-day practice calendar.
- **Daily goal, streak and 18 awards.**
- **Layouts:** QWERTY, Dvorak and Colemak.
- **Sync:** progress is saved to your Claude account and shared across devices.
- **Desktop app:** the page can be installed as an app from the Claude desktop app.

## Ideas taken from

keybr ([GitHub](https://github.com/aradzie/keybr.com)) for adaptive lessons and per-key stats, Monkeytype ([GitHub](https://github.com/monkeytypegame/monkeytype)) for the minimal test, TypingClub and Ratatype for the guide hands, Typing.com for problem keys, AgileFingers for reach arrows, and Typing Pal for hints that appear when you hesitate.

## Files

- `index.html`: the whole app in one file
- `CLAUDE.md`: how the code is organised and how to publish changes
- `tools/smoke_test.py`: automated check that types into every view
- `tools/Typing Studio.url`: Windows desktop shortcut

## Run locally

Open `index.html` in a browser. Progress then saves in that browser only; sync and Write me text need the claude.ai version.
