
import pygame
import time
import os
import shutil

os.chdir(os.path.dirname(os.path.abspath(__file__)))

with open("badapple.mp4.badapple", encoding="utf-8-sig") as f:
    lines = f.read().splitlines()

width, height, delay = map(int, lines[0].split())
body = lines[1:]

frames = []
for i in range(0, len(body), height + 1):
    frame = body[i:i + height]
    if len(frame) == height:
        frames.append(frame)

pygame.mixer.init()
pygame.mixer.music.load("badapple.mp3")

os.system("cls")
print("\033[?25l", end="", flush=True)

try:
    cols, rows = shutil.get_terminal_size()
    cols -= 1
    rows -= 1

    pygame.mixer.music.play()
    start = time.perf_counter()

    for i, frame in enumerate(frames):
        output = []

        for y in range(rows):
            sy = min(height - 1, int(y * height / rows))
            line = frame[sy]

            output.append("".join(
                line[min(width - 1, int(x * width / cols))]
                for x in range(cols)
            ))

        print("\033[H" + "\n".join(output), end="", flush=True)

        wait = start + (i + 1) * delay / 1000 - time.perf_counter()
        if wait > 0:
            time.sleep(wait)

finally:
    pygame.mixer.music.stop()
    pygame.quit()
    print("\033[?25h")
