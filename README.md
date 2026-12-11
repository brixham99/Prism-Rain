# Prism Rain

Prism Rain is a colourful arcade game for the **128K ZX Spectrum** running **[OpticOS](https://github.com/brixham99/OpticOS)**. It is written entirely in **OpticBASIC** and uses the 128K edition's `SCREEN 2` chunky sprites and its three-channel AY sound.

Paint orbs rain down eight lanes. Change your ship to an orb's colour and catch it, or shoot it down, but don't let them land!

(c) 2026 Optica Technology Design.

| | |
|---|---|
| ![Title screen](docs/screenshots/title.png) | ![Gameplay](docs/screenshots/gameplay_1.png) |
| ![The ship gliding between lanes](docs/screenshots/glide.png) | ![Game over](docs/screenshots/gameover.png) |

![Prism Rain gameplay](docs/screenshots/prismrain_gameplay.gif)

All screen grabs are real captures from Fuse running the 128K machine with the OpticOS 128K ROMs.

> **It needs OpticOS 128K v1.2 or later, including the extension ROM that provides `SOUND`, `NOISE`, `ENVELOPE` and `SPRITE`.** Download `opticos.rom` and `opticos128ext.rom` from the [OpticOS v1.2 release](https://github.com/brixham99/OpticOS/releases/tag/v1.2). The v1.1 ROMs do not have these statements: on an older extension ROM the game stops at start-up and explains which ROMs it needs. It will not run on the Sinclair ROMs.

## Controls

| Key | Action |
|---|---|
| O | Move left (a tap moves one chunk; held, the ship glides 2 chunks every 6 frames) |
| P | Move right (same as O) |
| Q / A | Change the ship's colour |
| SPACE | Fire, or start from the title screen |
| SPACE | Play again after GAME OVER |
| BREAK (CAPS SHIFT + SPACE) | Stop |

## Rules and scoring

- The orbs fall in eight lanes, in one of four colours. Your ship has the same four colours.
- **Catch** an orb that is the same colour as your ship: **50 × level** points.
- Catch an orb of a **different colour**, or let an orb **land**: you **lose a life**. You start with 3 lives.
- **Shoot** any orb: **10 × level** points. A shot can hit an orb in either of the two lanes the ship's sprite covers.
- Every 8 orbs caught or shot moves you up a **level**. The orbs fall faster, more of them fall at once (up to 3), and the sky changes to a new set of colours. A rising arpeggio marks each level.
- The best score is kept as the **high score** while the game is loaded, and shown on the title and game-over screens.

## Sound

The AY chip plays a title tune with melody, echo and bass, a quiet bass line during play, and effects for firing, catching (a chord for each colour), explosions, losing a life, levelling up and game over.

## Loading

- **Fuse:** start a 128K machine with the OpticOS ROMs, for example
  `fuse --machine 128 --rom-128-0 opticos.rom --rom-128-1 opticos128ext.rom`,
  where both ROMs are from the [OpticOS v1.2 release](https://github.com/brixham99/OpticOS/releases/tag/v1.2). Open `tape/prismrain.tzx` or `tape/prismrain.tap` (Media, Tape, Open), then type `LOAD ""` and press ENTER. With tape traps off, start the tape (F8). The program runs itself after loading, and after a short "Mixing the paints..." pause (the sprites are being built) the title screen appears.
- **A 128K Spectrum or clone** running the OpticOS 128K ROMs: load `prismrain.tzx` from your usual storage or tape input, then `LOAD ""`.

The tape holds the program `prismrain`, saved with `SAVE "prismrain" AUTO start`, so it starts automatically.

## Files

| File | What it is |
|---|---|
| `src/prismrain.bas` | The game source, OpticBASIC without line numbers |
| `tools/mktape_prismrain.py` | Builds the tapes from the source |
| `tape/prismrain.tap`, `tape/prismrain.tzx` | The built tapes |
| `docs/screenshots/` | Screen grabs and an animated GIF |

No ROM images or snapshots are included.

## Building

Rebuilding needs Python 3 and a built checkout of OpticOS v1.2 or later, for its ROM, symbols and headless rig. The script types the source into OpticBASIC in the rig and records the ROM's own `SAVE`:

```
git clone -b v1.2 https://github.com/brixham99/OpticOS
(cd OpticOS && ./build.sh && make rig)
export OPTICOS=$PWD/OpticOS
python3 tools/mktape_prismrain.py      # writes tape/prismrain.tap and tape/prismrain.tzx
```

## Credits and licence

Prism Rain is an original game by Optica Technology Design. It contains no Sinclair, Amstrad or other third-party ROM code, and no ROM is included. Licensing follows OpticOS; see [LICENSE](LICENSE).

(c) 2026 Optica Technology Design.
