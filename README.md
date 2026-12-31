# LED Karate

A karate tournament on a mat of lights, in the style of old LED handhelds.
Find your distance by ear, tag your opponent, and guard before their tag
lands. The first to 5 points wins a bout. You can play it entirely by ear.
Sighted players get a mat made of lights. Both play the same game by the same
rules. It is an abstract arcade game with rules of its own, and it does not
teach real karate.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-karate/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it.

To run from the source code instead, install [uv](https://docs.astral.sh/uv/)
and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

1. Press the Space bar to start a bout. Two low notes say get ready, and a
   bell says go.
2. Walk with the arrow keys toward the wooden tap. One bell after it means
   that your long tag reaches. Two bells mean that the quick one does too.
3. Press the Space bar for a quick tag, or Z for a long tag.
4. When you hear a rising sound, your opponent is about to tag you. Hold X
   before it ends.
5. After every point, both go back to the start. The get-ready notes tell you
   when it goes on.

## Keys

| Key | What it does |
|---|---|
| Arrows | Walk. Hold one to keep going. |
| Space bar | Start a bout. A quick tag: 1 point, from the next square. |
| Z | A long tag: 2 points, from up to 2 squares away |
| X | Guard, as long as you hold it, up to 1.2 seconds |
| C | A quick step away, or the way of the arrow you hold |
| V | A feint, with the advanced moves |
| Q and E | Low and high, with the advanced moves |
| S | Score |
| D | Where your opponent is, which of your touches reaches, and where you are |
| G | What both are doing and their energy |
| T | Time left |
| K | Numbers of this match |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the match and open the game menu |

The question keys never change the match, and they work before a bout starts
too.

## Rules

- The mat has 9 columns and 5 rows. You always face your opponent, and nobody
  can walk through the other.
- The first to 5 points wins the bout. After 90 seconds, the side with more
  points wins it. After a tie, the next one who scores does.
- Two bouts win the match.

| | Reach | Windup | It can score for | Recovery | Points | Energy |
|---|---|---|---|---|---|---|
| Quick tag | 1 square | 0.25 seconds | 0.10 seconds | 0.30 seconds | 1 | 8 |
| Long tag | 1 or 2 squares | 0.45 seconds | 0.10 seconds | 0.55 seconds | 2 | 18 |

- Squares are counted diagonally too.
- Windups last longer on every level, for both sides: 2.4 times as long on
  easy, 1.8 times on standard and 1.4 times on challenging.
- A guard works 0.15 seconds after you press X. After it, you need 0.3 seconds
  before the next one.
- If both score at the same moment, nobody gets a point, and both go back to
  the start.
- After a point, the clock stands still until the bell.
- A step takes 0.24 seconds, and a quick step can be used every 0.9 seconds.
- Energy goes from 100 to 0. Everything costs some, and it comes back while
  you stand or walk.

### The edge of the mat

At the edge you hear a thud, and you stop there. Only a new press takes you
off the mat. The first time in a bout is a warning. After that, each time
gives the other side a point. Holding the key never takes you off.

### Advanced moves

- There are two heights. Q is low and E is high. You tag and guard at the
  height you are at.
- A guard only stops tags at its own height.
- V is a feint. It starts like a quick tag, but its sound drops, and it cannot
  score.
- The computer uses all of this too, and you hear when it changes its height.

### The opponents

- **Even Tide** keeps a steady rhythm.
- **Swift Ember** is quick, and comes to you.
- **Still Cedar** guards well, and waits for a mistake.
- **Wild Comet** never does the same thing twice.

They follow the same rules as you, pay the same energy, and react only to what
you can be seen and heard doing. Before they react, they need between 0.25 and
0.5 seconds, depending on the level. They do not know which keys you press.

## Choose a game

The main menu has these lines, in this order:

1. **Play** starts the chosen game at once.
2. **Game** chooses which one that is.
3. **Options** has the choices of the custom match and the practice.
4. **High scores**, **Settings** and **Help** come last.

The game remembers what you chose, also the next time you start it.

## Kinds of matches

- **Fight the computer:** the first opponent, standard level.
- **Easy match:** the same opponent with slower windups.
- **Challenging match:** the hardest opponent, with the advanced moves.
- **Career:** one opponent after the other, until you lose. It gets harder.
- **Two players, one after the other:** both fight the same opponent. The
  better result wins.
- **Custom match:** difficulty, opponent, moves, and more: bouts and their
  length.
- **Practice**, in Options: moving around, scoring, reading one windup,
  reading mixed windups, and sparring. There are no clocks.

## Options

The Custom match and the match for two players use these. Practice uses the
Difficulty and the Moves. The other matches have settings of their own.

- **Difficulty:** easy; standard; challenging. At first easy.
- **Opponent:** Even Tide; Swift Ember; Still Cedar; Wild Comet. At first Even
  Tide.
- **Moves:** simple; advanced. At first simple.
- **Bouts:** 1, 3 or 5. At first 3.
- **Seconds in a bout:** 60, 90 or 120. At first 90.
- **Practice:** Moving around; Scoring; Reading one windup; Reading mixed
  windups; Sparring; Practice guide.

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### In the game

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Walk. Hold one to keep going. |
| A | Start a bout. A quick tag: 1 point, from the next square. |
| B | Guard, as long as you hold it, up to 1.2 seconds. |
| X | A long tag: 2 points, from up to 2 squares away. |
| Y | A quick step away, or the way of the arrow you hold. |
| Left bumper | Low. |
| Right bumper | High. |
| Left trigger | A feint, with the advanced moves. |
| Right trigger | Where your opponent is, which of your touches reaches, and where you are. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Score; What both are doing and their energy; Time left; Numbers of this match. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Karate`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off. These are all the other sounds in a game. When off,
  the sounds for blind players and the opening announcement do not change.
- Announcements: full, short or off
- Speakers: stereo or mono. Mono replaces left and right with ticks that you
  can count.
- Pulse of the opponent: on or off. When off, you hear only steps, windups and
  results.
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works, but is never needed. Leaving the window stops
the game. When you go on, three ticks count you in.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them:

    uv run make_announcement.py

That uses Windows speech. To use a better voice, record the words and the last
line as two 16-bit WAV files:

    uv run make_announcement.py --voice words.wav --call shout.wav

The other sounds in it are made by `sounds.py`. There is no music. If the file
is missing, the game's own speech welcomes you.

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDKarateSetup-<version>.exe` with Inno Setup 6. The installer
needs no administrator password, and players do not need Python. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

This runs the tests, builds the installer, and publishes it on GitHub with the
changelog's part as the notes. You need the [GitHub command
line](https://cli.github.com/).

## Files

- `game.py`: the rules, with no sound, picture or keys
- `duel.py`: the rules that all duels share, and the computer's side
- `bout.py`: keys, words and use of sounds that all duels share
- `cues.py` and `arena.py`: sounds and drawing that all duels share
- `engine.py`: the steady clock under the rules
- `gamemenu.py`: the main menu, with the games and their options
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: this game's keys, words and use of sounds
- `shell.py`: menus, speech, settings and the window
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `picture.py` and `panel.py`: the drawing
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Karate is open source under the [MIT License](LICENSE). It is by Ken Perry
and builds on [LED Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a new game in the style of old LED handhelds. It is not connected with
Mattel or any other maker, and contains no part of their programs, manuals or
artwork.
