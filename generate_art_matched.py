import os
import subprocess
from datetime import datetime, timedelta

FONT = {
    'W': [
        "#...#",
        "#...#",
        "#...#",
        "#.#.#",
        "#.#.#",
        "##.##",
        "#...#",
    ],
    'E': [
        "###",
        "#..",
        "#..",
        "###",
        "#..",
        "#..",
        "###",
    ],
    'L': [
        "#..",
        "#..",
        "#..",
        "#..",
        "#..",
        "#..",
        "###",
    ],
    'C': [
        "###",
        "#..",
        "#..",
        "#..",
        "#..",
        "#..",
        "###",
    ],
    'O': [
        "###",
        "#.#",
        "#.#",
        "#.#",
        "#.#",
        "#.#",
        "###",
    ],
    'M': [
        "#...#",
        "##.##",
        "#.#.#",
        "#...#",
        "#...#",
        "#...#",
        "#...#",
    ],
    '2': [
        "###",
        "..#",
        "..#",
        "###",
        "#..",
        "#..",
        "###",
    ],
    'G': [
        "###",
        "#..",
        "#..",
        "#.#",
        "#.#",
        "#.#",
        "###",
    ],
    'I': [
        "###",
        ".#.",
        ".#.",
        ".#.",
        ".#.",
        ".#.",
        "###",
    ],
    'T': [
        "###",
        ".#.",
        ".#.",
        ".#.",
        ".#.",
        ".#.",
        ".#.",
    ],
    ' ': [
        ".",
        ".",
        ".",
        ".",
        ".",
        ".",
        ".",
    ],
}

TEXT = "WELCOME 2 GIT"
TARGET_COMMITS = 5  # Matches your darkest existing August dots (~4-6 commits)

# Approximate existing 2018 commit dates from your screenshot (col_index, row_index): existing_count
# Col 0 = week of Dec 31, 2017; Col 52 = week of Dec 30, 2018
EXISTING_DOTS = {
    (23, 3): 1,  # Jun (Wed) - light green
    (32, 4): 5,  # Aug (Thu) - dark green
    (32, 5): 5,  # Aug (Fri) - dark green
    (33, 3): 3,  # Aug (Wed) - medium green
    (33, 4): 1,  # Aug (Thu) - light green
    (38, 3): 3,  # Sep (Wed) - medium green
    (41, 0): 1,  # Oct (Sun) - light green
    (46, 0): 3,  # Nov (Sun) - medium green
}

grid = ["" for _ in range(7)]
for idx, char in enumerate(TEXT):
    glyph = FONT[char]
    for row in range(7):
        grid[row] += glyph[row]
        if idx < len(TEXT) - 1:
            grid[row] += "."

start_sunday = datetime(2017, 12, 31, 12, 0, 0)

for col in range(len(grid[0])):
    for row in range(7):
        if grid[row][col] == "#":
            commit_date = start_sunday + timedelta(weeks=col, days=row)
            if commit_date.year != 2018:
                continue

            # Subtract existing commits on that cell so total never exceeds TARGET_COMMITS
            already_has = EXISTING_DOTS.get((col, row), 0)
            commits_needed = max(0, TARGET_COMMITS - already_has)

            if commits_needed == 0:
                continue

            date_str = commit_date.strftime("%Y-%m-%dT%H:%M:%S")
            env = os.environ.copy()
            env["GIT_AUTHOR_DATE"] = date_str
            env["GIT_COMMITTER_DATE"] = date_str

            for i in range(commits_needed):
                with open("pixel.txt", "a") as f:
                    f.write(f"{date_str}-{i}\n")
                subprocess.run(["git", "add", "pixel.txt"], env=env, check=True)
                subprocess.run(
                    ["git", "commit", "-m", f"art {date_str}"],
                    env=env,
                    stdout=subprocess.DEVNULL,
                    check=True,
                )

print("Done! Push to GitHub to view your matched 2018 contribution art.")