# Wordle-clone

## About

This is my first ever project, and is a clone of the game Wordle (hence the name) in Python.

Written by Alex Duan.

## Features

- Picks a random five letter word from a list stored in a text file.
- Validates each guess: must be exactly 5 letters and letters only, case-insensitive.
- Gives coloured feedback after each guess: green for right letter in right place, yellow for right letter in wrong place, and grey for a letter that isn't in the word.
- Handles repeated letters correctly, so a letter is never marked as present more times than it appears in the answer.
- Gives the player 6 attempts, with a win message or a reveal of the answer at the end.
- Offers a play again option after each game.
- Saves games played and games won to a file called stats.txt, which is created automatically the first time you play so stats carry over between sessions.

## How to run it

1. Make sure Python is installed (download from python.org if not).
2. Either download the code from GitHub (green code button, then download zip) or clone it with Git.
3. Open a terminal in the project folder, the one containing wordle.py and words.txt. The game reads words.txt from wherever it is run.
4. Run the game with this command:

   ```
   python wordle.py
   ```
    
5. Play! Enter 5 letter guesses, you get 6 attempts.

## Screenshot

![Wordle game screenshot](wordle.png)

## What I learned

1. Repeated letters: A simple check such as "is this a letter in the word?" marks too many letters, I had to fix it by using two passes, first marking the exact matches and removing them from the available letters, then marking the wrong place letters from what's left.
2. Saving stats to a file: This was a completely new concept to me so took some learning to get the hang of, I had to write the games played and won to stats.txt and read them back when the game starts. On the first run, the file doesn't even exist yet, so I checked using os.path.exists and started from zero.
3. Colours in the terminal: Another new concept to me was using ANSI codes to colour the tiles and I learned to turn the colour on, print the text, then reset it. This also took a while to familiarise myself with.

## Next steps

Next time, I would add more words and check guesses against a full dictionary of real words.