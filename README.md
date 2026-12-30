Bad Apple in Command Prompt

A little project I made that plays Bad Apple!! in Windows Command Prompt using ASCII characters.

The animation and audio play together, and the frames automatically resize to fit the terminal.

Getting it running

You'll need:

Windows 10 or 11

Python 3.10+

Pygame

First, download the repository and extract the ZIP somewhere.

Open CMD inside the BadApple folder and install Pygame:

python -m pip install pygame

Make sure the folder contains all three files:

BadApple/
    player.py
    badapple.mp3
    badapple.mp4.badapple

Then start it with:

python player.py

That's it.

If something doesn't work

Python isn't recognized?

Check that Python is installed and added to PATH.

Pygame isn't installed?

Run python -m pip install pygame.

The music doesn't play?

Check that badapple.mp3 is present and isn't corrupted.

A file is missing?

Make sure you extracted the entire ZIP instead of running the script from inside the archive.

About

Made by aersiq.

Just a small experiment with Python, terminal output and audio playback.
