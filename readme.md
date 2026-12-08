# copilot-choose-your-own-adventure

Python 3 command-line choose-your-own-adventure game generated with GitHub Copilot (Copilot Free plan - no card, no payment, no trial).

Created for the MLH Global Hack Week: Open Source Week challenge "Use GitHub Copilot to Build a Simple Application".

## How it was built

Signed in to github.com as super-naiba, opened Copilot Chat (https://github.com/copilot) and used this prompt:

> Write a single-file Python 3 command-line choose-your-own-adventure game with at least 6 branching scenes, input validation, and a play-again option. Keep it under 120 lines and explain how to run it.

Copilot returned a 91-line single-file program in its workbench. The downloaded file is committed in this repository unchanged as `adventure-767dc24a.py`.

Copilot chat conversation (visible from this account): https://github.com/copilot/c/7c86b112-a5d0-4e2f-9d5c-6d1b19288319

## What the game does

* 9 branching scenes (crossroads, forest, cave, fox, tree, lit tunnel, dark tunnel, bridge, sneak/wake) and 4 different endings.
* `choose()` re-prompts until the player enters a valid option (input validation).
* After each ending the player is asked whether to play again.

## How to run

Run `python3 adventure-767dc24a.py` in a terminal. Python 3 standard library only, no third-party packages.

## Technologies used

Python 3, GitHub Copilot (free plan), GitHub.
