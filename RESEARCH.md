# Research

LED Karate is a new design. This says what was read about the handhelds that
inspired it, and what is different on purpose.

## The history

Read on 25 December 2026. Much about these old handhelds is told only by
collectors, so take it with care.

- [Lulu Berlu](https://www.lulu-berlu.com/) lists Electronic Karate King by
  Tiger from 1988. It has an LCD, and not LEDs.
- No karate handheld with LEDs from those years was found. That does not mean
  there was none.
- For handhelds with LEDs, the closest is Coleco's Head to Head Electronic
  Boxing of 1981. Its patent is [US
  4366960](https://patents.google.com/patent/US4366960A/en).

## How others made fighting games accessible

Read on 25 December 2026:

- [TheGamer on the sound options of Street Fighter
  6](https://www.thegamer.com/street-fighter-6-audio-accessibility-options/),
  by Sean Murray, 2022
- [AFB AccessWorld on Mortal Kombat, part
  1](https://afb.org/aw/fall2025/mortal-kombat-accessibility-1), by Dmitriy
  Lazarev, 2025
- [Inverse on Mortal Kombat
  1](https://www.inverse.com/gaming/mortal-kombat-1-accessibility), by Grant
  Stoner
- [DareFightingICE, a fighting game with a sound design for blind
  players](https://arxiv.org/abs/2203.01556), 2022
- [PunchPulse, boxing in virtual reality for blind
  players](https://arxiv.org/abs/2508.02610), 2025
- [Boxing in virtual reality with blind players, CHI
  2025](https://techandpeople.github.io/downloads/2025_chi_vrboxing.pdf), by
  Furtado and others
- [My Zelda Cane, on what blind players need in an action
  game](https://arxiv.org/abs/2301.08031), CHI 2023, by Gonçalves and others
- [Cyght, a fighting game played by
  sound](https://magesinstitute.itch.io/cyght)

What they say, and what this game does with it:

| What was found | What LED Karate does |
|---|---|
| Street Fighter 6 beeps to tell how far the opponent is. | The opponent is a tap on wood, faster as they get nearer. |
| Street Fighter 6 can tell whether a landed attack was low, middle or high. | A low windup growls and a high one whistles, before it lands. |
| Clear left and right, and a sound of its own for every move, let blind players follow Mortal Kombat long before it had any accessibility options. | Every windup, touch, block and miss has its own sound. The opponent is heard from their own side. |
| Mortal Kombat 1 has a cue for the exact place where something can be used. | One bell: your long tag reaches. Two bells: both do. |
| The blind competitor Carlos Vasquez describes a sound that approaches and goes away as the fight does. | Their steps go up when they come closer, and down when they go away. |
| Players learned by letting a training dummy repeat one attack until they had it. | Practice repeats one windup, and says how early or late your guard was. |
| DareFightingICE has a heartbeat for low health and an alert for the border. | A heartbeat tells low energy, and a thud the edge. |
| In DareFightingICE, loud special moves could cover everything else. | Each kind of sound has one channel, and the opponent is quiet while a windup sounds. |
| PunchPulse warns before a punch lands, makes other sounds softer, and took out the crowd because it hid the cues. | The rising sound lasts exactly as long as the windup, and ends at the tag. There is no crowd. |
| PunchPulse found directions like those of a clock hard to follow at speed. | No directions are spoken during play. |
| In the study at CHI 2025, players could not tell whether they had hit or defended. | Six different sounds: touch, block and miss, for each side. |
| Players there asked for fewer and clearer sounds, and for directions that are exaggerated. | Quick, long and feint are the only windups. Low and high come only with the advanced moves. |
| My Zelda Cane reports that too many sounds at once overwhelm, that bumps need a sound, and that long lists of sounds are hard to remember. | Bumps can be heard. Learn the sounds, a quiz and practice teach a few sounds at a time. |

DareFightingICE was tested with sighted people who could not see the screen,
and not with blind players. PunchPulse worked with 6 blind or low-vision
people. So these are good hints, and not proof. This game has not been tested
by blind players yet either.

## Different on purpose

- A mat of 9 by 5 that you walk around on, with a point system of its own
- Quick and long tags with windups that can be heard, a guard with a time
  limit, and energy
- A return to the start after every point, so that everyone knows again where
  both are
- Four opponents with names and habits of their own
- The colours, shapes, layout and every sound

## Where this differs from the plan for the game

- The windups of the prompt, 0.25 and 0.45 seconds, are used as a base. On
  every level they are stretched for both sides, so that there is time to
  react to a sound.
- E is the key for high, so energy is part of the answer to P.
- Only a new press can take you off the mat, and never a held key. Otherwise a
  player who listens to something else would lose points by accident.

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, manual, picture or sound of an old handheld was copied or run for
this game.
