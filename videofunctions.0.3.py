import subprocess
import tempfile
import os
import re

# ==================================================================== #
def run_ffmpeg(command):
    try:
        subprocess.run(command, check=True)
        print("Operation completed successfully.")

    except subprocess.CalledProcessError:
        print("FFmpeg processing failed.")

    except FileNotFoundError:
        print("FFmpeg was not found.")


# ==================================================================== #
def avoid_overwrite(filename):

    if not os.path.exists(filename):
        return filename

    name, extension = os.path.splitext(filename)

    counter = 1

    while os.path.exists(f"{name}.{counter}{extension}"):
        counter += 1

    new_filename = f"{name}.{counter}{extension}"

    print(f"File already exists. New filename: {new_filename}")

    return new_filename

import subprocess

# ==================================================================== #




























# ==================================================================== #
def cut_video(inputfile, start, end, outputfile):

    command = [
        "ffmpeg",
        "-ss", start,
        "-i", inputfile,
        "-to", end,
        "-c", "copy",
        outputfile
    ]

    subprocess.run(command, check=True)

    print(f"Created: {outputfile}")

# ==================================================================== #
def cut_video_in(input_file, start, end, output_file):

    command = [
        "ffmpeg",
        "-ss", start,
        "-i", input_file,
        "-to", end,
        "-c", "copy",
        output_file
    ]

    run_ffmpeg(command)

    print(f"Created: {output_file}")

# ==================================================================== #
# replace -c copy to make it smoother. corrects slightly misplaced cuts
#
# -ss	Starting position
# -t	Duration of the output
# libx264	Re-encode video as H.264
# -crf 18	High visual quality
# -preset medium	Encoding speed/efficiency balance
# -c:a aac	Re-encode audio as AAC
# -b:a 192k	Audio bitrate
# ==================================================================== #
def cut_video_precise(inputfile, start, end, outputfile):

    # Convert timestamps to seconds
    def to_seconds(timestamp):
        h, m, s = timestamp.split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)

    duration = to_seconds(end) - to_seconds(start)

    command = [
        "ffmpeg",
        "-ss", start,
        "-i", inputfile,
        "-t", str(duration),
        "-c:v", "libx264",
        "-crf", "18",
        "-preset", "medium",
        "-c:a", "aac",
        "-b:a", "192k",
        outputfile
    ]

    subprocess.run(command, check=True)

    print(f"Created: {outputfile}")

# ==================================================================== #
def cut_video_precise_in(input_file, start, end, output_file):

    # Convert timestamps to seconds
    def to_seconds(timestamp):
        h, m, s = timestamp.split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)

    duration = to_seconds(end) - to_seconds(start)

    command = [
        "ffmpeg",
        "-ss", start,
        "-i", input_file,
        "-t", str(duration),
        "-c:v", "libx264",
        "-crf", "18",
        "-preset", "medium",
        "-c:a", "aac",
        "-b:a", "192k",
        output_file
    ]

    run_ffmpeg(command)

    print(f"Created: {output_file}")

# ==================================================================== #
def join_videos(video1,video2,joinedvideo):

    # Create a temporary input list
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".txt", delete=False
    ) as file:
        LIST = file.name
        file.write(f"file '{os.path.abspath(video1)}'\n")
        file.write(f"file '{os.path.abspath(video2)}'\n")

    try:
        command = [
            "ffmpeg",
            "-f", "concat",
            "-safe", "0",
            "-i", LIST,
            "-c", "copy",
            joinedvideo
        ]

        # Execute
        subprocess.run(command, check=True)

    finally:
        os.remove(LIST)

    print(f"Created: {joinedvideo}")
