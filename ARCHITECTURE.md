# Architecture

The design follows LED Baseball: a few flat files, with the rules apart from
everything else.

| File | Job | Knows about |
|---|---|---|
| `engine.py` | equal steps of time, and the list of events | nothing else |
| `game.py` | rules, times, chances | `engine.py` |
| `waves.py` | tools for making sounds | nothing else |
| `sounds.py` | this game's sounds | `waves.py` |
| `panel.py` | lights, digits, menus and captions | nothing else |
| `picture.py` | this game's field | `game.py`, `panel.py` |
| `gamemenu.py` | the main menu: games and options by type | nothing else |
| `shell.py` | menus, speech, settings, sound channels, main loop | `sounds.py`, `panel.py` |
| `together.py` | what the game shares with the pack: settings, reports, updates |
| `crashlog.py`, `speech.py`, `dialog.py`, `updates.py` | the log, safe speech, questions with buttons, new versions |
| `main.py` | this game's keys, words, menus and use of sounds | all of them |

`engine.py`, `waves.py`, `panel.py` and `shell.py` are the same, apart from
small fixes, in LED Basketball, LED Sub Chase, LED Tank Battle, LED Bowling,
LED Auto Race, LED Golf, LED Word Arcade, LED Codebreaker, LED Gravity, LED
Space Defense, LED Ski Slalom, LED Soccer and LED Hockey, and in the fighting
games LED Boxing, LED Karate, LED Fencing, LED Wrestling and LED Street
Fighting. Each game has its own copy, so each stands alone.

## The game's state

    ready -> set -> live -> show -> set -> live ...
      ^               |
      |               v
      +---- end of a round -> over

- `ready` waits for the player.
- `set` is the short wait between the get-ready notes and the bell.
- `show` is the pause after a point, in games that go back to the start.

Each fighter also has a phase: `idle`, `windup`, `strike`, `recovery` or
`guard`. A windup cannot be taken back.

## One engine for three duels

LED Boxing, LED Karate and LED Fencing share `duel.py`, `bout.py`, `cues.py`
and `arena.py`. Each game has its own copy, so each stands alone. `Sport` in
`game.py` holds everything that differs: the size of the mat, the actions, the
guard, the zones, and whether both go back after a point. `Level` holds a
difficulty and `Style` an opponent. With the advanced moves, `Fighter.zone` is
the height. A guard stops a tag only in the same zone. The zone cannot change
during a windup, so what you hear stays true.

## One step of time

The order settles anything that happens at once:

1. Both walk.
2. The computer decides.
3. Phases and energy move on for both.
4. Every strike is settled against the guards. Gains are collected for both
   sides first, and only then given. So neither side has an advantage when
   both score in the same step.
5. The clock moves. A tag that has begun may still finish at zero.

## The computer

`Rival` uses only the same calls as a player: hold, act, guard and dash. It
sees the public state: places, phases, zones and energy. It notices a windup
only after the reaction time of its level, and then guards, steps away or does
nothing, by chance. Tests check that keys without a public effect change
nothing for it, and that it never answers earlier than its reaction time.

## Sound and time

The event `windup` carries its exact length, and the sound is made with that
length. A test compares them for every level. Windups have their own channel,
and the pulse waits while one sounds.

## Time

`update(seconds)` cuts time into steps of a hundredth of a second and calls
`tick()` for each. The rules never look at a clock, a key or a sound device.
So the same presses at the same steps with the same seed always give the same
game. A test plays one game at several frame rates and compares them.

The main loop uses `time.perf_counter`, runs several hundred times a second,
and never catches up by more than a tenth of a second. The picture is drawn at
most 60 times a second, and only when something has changed.

## Events

The rules add to `events` when something happens. `main.py` reads them after
each step. Events make sounds and words, and never change the rules. A test
plays the same game with sounds on, in mono and off, and checks that nothing
differs.

## Sound

Each kind of sound has its own channel. A new sound takes the place of the old
one in its channel, and nothing is ever queued, so no sound comes late. The
mixer's buffer is 256 samples, about 6 thousandths of a second. The delay of a
real sound card has not been measured.

`play(..., side=)` places a sound. In stereo that is a place between the ears.
In mono, `with_ticks()` adds ticks that can be counted.

If the sound device does not open, the game says so, goes on in silence and
offers to try again.

## Speech

`make_speaker()` is LED Football's, using accessible_output2. `announce()`
waits until a result's sounds are over. Questions are answered at once, and
`duck` makes the game softer while they are.

## Stopping

Losing the window, Escape and F1 open the game menu. No time passes there, and
held keys are let go. Going on counts in for just over a second.

## Settings and high scores

`PAGES` lists the menu pages and `OPTIONS` lists every choice with its values
and default. Settings and high scores are two JSON files. They are written to
a new file which then replaces the old one. Values that make no sense are
ignored when they are read.

## The picture and the help page

The picture is made of lights, seven-segment digits and simple shapes. Each
kind of thing has its own shape as well as its own colour. `assets/help.html`
is made from README.md and ACCESSIBILITY.md by `make_help.py`.
