# Number Guessing Game

A command-line number guessing game built with Python. Pick a difficulty level, then try to guess the secret number before you run out of attempts.

## How it works

1. Choose **(P) Play** or **(E) Exit** from the main menu.
2. Pick a level:
   - **Easy:** 0 to 10
   - **Medium:** 0 to 50
   - **Hard:** 0 to 100
3. The computer picks a random number in that range.
4. Enter your guesses. After each wrong guess, the game tells you whether the target number is higher or lower.
5. Guess it within the allowed attempts to win. If you run out, the game reveals the mystery number.
6. After each round, choose to play again or exit.

## Features

- Three difficulty levels
- Limited attempts per round, with a remaining-attempts counter that resets every game
- Higher / lower hints after each guess
- Input validation:
  - Non-numeric input is rejected and asked again
  - Out-of-range guesses are rejected with a message
  - Invalid and out-of-range guesses do not use up an attempt
- Reveals the mystery number when you lose
- Play-again loop with a clean exit
- Organized into small functions with a `main()` entry point

## Sample session

```
(P) Play or (E) Exit :p
-----LEVELS-----
1.Easy 0-10
2.Medium 0-50
3.Hard 0-100
Enter the level:1
Guess the number:11
Out of range! Please guess between 0 and 10
Guess the number:1
The Target number is Higher !
Oops! you guessed Wrong, remaining 2
Guess the number:2
The Target number is Higher !
Oops! you guessed Wrong, remaining 1
Guess the number:3
GAME OVER ! The Mystery Number was :9
```

## How to run

Requires Python 3.

```
python guessing_game.py
```

(Replace `guessing_game.py` with the name of your file.)

## What I learned

- Using Python's `random` module
- Loops, conditionals, and functions
- Input validation with `try` / `except`
- Keeping game state (attempts) local to each round
- Structuring a program with a `main()` function

## Possible improvements

- Track a best score across rounds
- Add a "hot or cold" hint
- Let the player choose a custom range
