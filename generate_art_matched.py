import os
import subprocess
from collections import Counter
from datetime import datetime, timedelta

FONT = {
    'W': ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    'E': ["###", "#..", "#..", "###", "#..", "#..", "###"],
    'L': ["#..", "#..", "#..", "#..", "#..", "#..", "###"],
    'C': ["###", "#..", "#..", "#..", "#..", "#..", "###"],
    'O': ["###", "#.#", "#.#", "#.#", "#.#", "#.#", "###"],
    'M': ["#...#", "##.##", "#.#.#", "#...#", "#...#", "#...#", "#...#"],
    '2': ["###", "..#", "..#", "###", "#..", "#..", "###"],
    'G': ["###", "#..", "#..", "#.#", "#.#", "#.#", "###"],
    'I': ["###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
    'T': ["###", ".#.", ".#.", ".#.", ".#.", ".#.", ".#."],
    ' ': [".", ".", ".", ".", ".", ".", "."],
}

TEXT = "WELCOME 2 GIT"
TARGET = 5  # Matches the dark green shade on W E L C O

# Count commits already in this repo per YYYY-MM-DD
log_output = subprocess.check_output(
    ["git", "log", "--format=%ad", "--date=short"], text=True
)
repo_counts = Counter(log_output.strip().splitlines())

# Build grid
grid = ["" for _ in range(7)]
for idx, char in enumerate(TEXT):
    for row in range(7):
        grid[row] += FONT[char][row] + ("." if idx < len(TEXT) - 1 else "")

start_sunday = datetime(2017, 12, 31, 12, 0, 0)

for col in range(len(grid[0])):
    for row in range(7):
        if grid[row][col] == "#":
            dt = start_sunday + timedelta(weeks=col, days=row)
            if dt.year != 2018:
                continue

            day_key = dt.strftime("%Y-%m-%d")
            current = repo_counts[day_key]
            needed = max(0, TARGET - current)

            if needed == 0:
                continue

            date_str = dt.strftime("%Y-%m-%dT%H:%M:%S")
            env = os.environ.copy()
            env["GIT_AUTHOR_DATE"] = date_str
            env["GIT_COMMITTER_DATE"] = date_str

            for i in range(needed):
                with open("pixel.txt", "a") as f:
                    f.write(f"{date_str}-topup-{i}\n")
                subprocess.run(["git", "add", "pixel.txt"], env=env, check=True)
                subprocess.run(
                    ["git", "commit", "-m", f"balance {date_str}"],
                    env=env,
                    stdout=subprocess.DEVNULL,
                    check=True,
                )

print("Done! Run 'git push origin main' to update.")