# Testing

## Automatic tests

    uv run pytest

- `tests/test_game.py`: the rules, with no clock or device
- `tests/test_app.py`: this game's keys, sounds and words, and a player who
  uses only the sounds
- `tests/test_shell.py`: menus, settings, speech, stopping, high scores and
  missing sound devices

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled game with `--self-test`, which checks its
files, its sound device and its speech libraries.

## What the tests of this game cover

- Walking, bumps, quick steps and the edge
- The reach and the exact times of every action
- Guards that are in time, too early and too late
- Two touches in the same step, for both sides alike
- Energy, rounds, ties, the last seconds and the end of a match
- Returns to the start, double tags, the edge of the mat, warnings and points
  for it
- Low and high, and feints
- That opponents keep the rules, react no faster than their level allows, and
  do not know your keys
- That the same presses and the same seed give the same match at different
  frame rates
- That the sound of a windup ends at the moment of the tag, and that nothing
  covers it
- That all places and windups differ in mono
- That sounds and speech never change a match
- A scripted player who hears only the sounds, reacts after a third of a
  second, and wins most easy and standard matches. Without guarding on the
  windups, it wins fewer.

That scripted player knows the sounds perfectly. It shows that the information
is there, and not that a person finds it easy.

## Tests that need a person

None of these had been done when version 1.0.0 was released.

- [ ] JAWS: every menu, a whole game, every question key
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] Learn the sounds from scratch with ACCESSIBILITY.md, never having played
- [ ] A whole game in stereo with headphones
- [ ] A whole game in mono with one ear
- [ ] A whole game by keyboard with the screen off
- [ ] A blind and a sighted player taking turns or comparing scores
- [ ] Whether any sound is unpleasant, too loud or hides another
- [ ] Wireless headphones
- [ ] Install, play and uninstall on a clean computer
- [ ] High contrast and full screen, by a player with low vision

## Known limits

- The delay from a key press to the sound was not measured. The mixer's buffer
  is about 6 thousandths of a second, and the sound card adds more.
- The installer is not signed.
- Linux and macOS have not been tried.
