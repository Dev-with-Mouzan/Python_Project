# Python Mini Projects

A collection of simple Python projects for practice and learning, ranging from games to utility scripts.

## Project List

### Games
*   **Tic Tac Toe** (`tic_tac_toe.py`): A classic 2-player Tic Tac Toe game played in the console.
*   **Rock Paper Scissors** (`rock_paper_scissors.py`): Play Rock, Paper, Scissors against the computer.
*   **Hangman** (`hangman.py`): The classic word guessing game where you have limited lives to guess the word.
*   **Quiz Game** (`quiz_game.py`): A simple general knowledge quiz.
*   **Word Guess Game** (`word_Guess_Game.py`): Guess the hidden word from a predefined list.
*   **Dice Roll** (`dice_roll.py`): Simulates rolling a six-sided die using the `random` module.

### Utilities
*   **YouTube Video Downloader** (`Youtube_Video_downloader.py`): A script to download YouTube videos using `yt-dlp`.
*   **To-Do List** (`todo_list.py`): A simple command-line task manager to view, add, and remove tasks.
*   **Password Generator** (`password_generator.py`): Generates secure random passwords with customizable length.
*   **Contact Book** (`contact_book.py`): A simple application to manage contacts (add, view, search).
*   **Countdown Timer** (`countdown_timer.py`): A simple countdown timer that takes input in seconds.
*   **GIF Creator** (`image_gif.py`): Creates an animated GIF from a list of images using `imageio`.
*   **Banner Generator** (`banner.py`): Generates ASCII art banners from text using `pyfiglet`.
*   **Grocery Store** (`grocery store.py`): A simple billing system simulation for a grocery store.

## Dependencies

Some projects require external libraries. You can install them using pip:

```bash
pip install pyfiglet imageio yt-dlp
```

### Note on YouTube Downloader
The YouTube downloader requires [ffmpeg](https://ffmpeg.org/) to be installed on your system for merging audio and video formats in some cases.

## Usage

Run any script using python:

```bash
python <script_name>.py
```

Example:
```bash
python tic_tac_toe.py
```