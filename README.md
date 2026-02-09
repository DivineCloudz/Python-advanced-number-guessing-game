# Number Guessing Game 🎯

A simple number guessing game built using Python.  
The player has limited attempts to guess a randomly generated number, with hints provided after each guess.

## How the Game Works
- The computer randomly selects a number between **1 and 100**
- The player has **7 attempts** to guess the number
- After each guess, the game tells the player:
  - **Higher!** if the guess is too low
  - **Lower!** if the guess is too high
- The game ends when:
  - The player guesses the correct number, or
  - The player runs out of attempts
- The player can choose to **play again** after each round

## Features
- Random number generation
- Input validation using `try / except`
- Limited attempts system
- Replay option
- Simple and clean game logic

## Built With
- Python
- `random` module
- Developed and tested using **Pydroid (Mobile)**

## How to Run
1. Make sure Python is installed
2. Run the file using:
   ```bash
   python number_guessing_game.py
