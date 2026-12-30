
import subprocess

# Input files, in the order they will be joined
INPUTS = ["part1.mp4", "part2.mp4"]

# Text file listing the inputs
LIST = "inputs.txt"

# Output file
OUTPUT = "joined.mp4"


# Create the input list
with open(LIST, "w") as file:
    for filename in INPUTS:
        file.write(f"file '{filename}'\n")


# FFmpeg command
command = [
    "ffmpeg",
    "-f", "concat",
    "-safe", "0",
    "-i", LIST,
    "-c", "copy",
    OUTPUT
]

# Execute
subprocess.run(command, check=True)

print(f"Created: {OUTPUT}")

