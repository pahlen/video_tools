import subprocess

# Input and output files
ORIGINAL = "input.mp4"
OUTPUT = "cut_segment.mp4"

# Section to extract
START = "00:01:02.70"
END = "00:02:07.00"

# FFmpeg command
command = [
    "ffmpeg",
    "-ss", START,
    "-i", ORIGINAL,
    "-to", END,
    "-c", "copy",
    OUTPUT
]

# Execute
subprocess.run(command, check=True)

print(f"Created: {OUTPUT}")



