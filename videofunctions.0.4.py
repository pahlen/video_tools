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
# #    video_duration = ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 input.mp4
def get_video_duration(input_file):
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            input_file
        ],
        capture_output=True,
        text=True,
        check=True
    )
    return float(result.stdout.strip())

# ==================================================================== #
# time input format validation. 
# used originally for video_download.1.0.py, for yt-dlp input.
def validate_section(section):

    if section.count("-") != 1:
        raise ValueError(
            "Invalid format. Use start-end (e.g. 23:48-25:04)."
        )

    start, end = section.split("-")

    pattern = r"^\d+(?::[0-5]?\d){0,2}$"

    def to_seconds(timestamp):

        if not re.fullmatch(pattern, timestamp):
            raise ValueError(
                f"Invalid timestamp: '{timestamp}'. "
                "Use SS, MM:SS or HH:MM:SS."
            )

        parts = [int(x) for x in timestamp.split(":")]

        if len(parts) == 1:
            seconds = parts[0]
        elif len(parts) == 2:
            seconds = parts[0] * 60 + parts[1]
        else:
            seconds = parts[0] * 3600 + parts[1] * 60 + parts[2]

        return seconds

    start_seconds = to_seconds(start)
    end_seconds = to_seconds(end)

    print(f"DEBUG: Start = {start_seconds}s, End = {end_seconds}s")

    if end_seconds <= start_seconds:
        raise ValueError(
            "End time must be greater than start time."
        )

    return True

# ==================================================================== #
def to_seconds(timestamp):
    parts = [int(x) for x in timestamp.split(":")]

    if len(parts) == 1:
        return parts[0]
    elif len(parts) == 2:
        return parts[0] * 60 + parts[1]
    else:
        return parts[0] * 3600 + parts[1] * 60 + parts[2]

# ==================================================================== #
# time input format validation. based o validate_section()
def validate_cutsection(input_file, start, end):

#    section=f"{start}-{end}"

    pattern = r"^\d+(?::[0-5]?\d){0,2}$"

    for timestamp in (start, end):
        if not re.fullmatch(pattern, timestamp):
            raise ValueError(
                f"Invalid timestamp: '{timestamp}'. "
                "Use SS, MM:SS or HH:MM:SS."
            )

    start_seconds = to_seconds(start)
    end_seconds = to_seconds(end)

    video_duration=get_video_duration(input_file)

    if end_seconds > video_duration:
        raise ValueError(
            f"End time exceeds video duration "
            f"({video_duration:.2f}s)."
        )

    print(f"DEBUG: Start = {start_seconds}s, End = {end_seconds}s")

    if end_seconds <= start_seconds:
        raise ValueError("End time must be greater than start time.")

    return True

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

    duration = to_seconds(end) - to_seconds(start)

    command = [
        "ffmpeg",
        "-ss", start,
        "-i", input_file,
        "-t", str(duration),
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
#def cut_video_precise_in(input_file, start, end, output_file, resolution=None):
def cut_video_precise_in(input_file, start, end, output_file):

    duration = to_seconds(end) - to_seconds(start)

    command = [
        "ffmpeg",
        "-i", input_file,
        "-ss", start,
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
# ==================================================================== #
def join_videos_in(video1,video2,joinedvideo):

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
        run_ffmpeg(command)
        #subprocess.run(command, check=True)

    finally:
        os.remove(LIST)

    print(f"Created: {joinedvideo}")


# ==================================================================== #
#resize_video("input.mp4", "output.mp4", 1280)
# ==================================================================== #
def resize_video(input_file, output_file, width, height=-2):

    command = [
        "ffmpeg",
        "-i", input_file,
        "-vf", f"scale={width}:{height}",
        "-c:v", "libx264",
        "-crf", "18",
        "-preset", "medium",
        "-c:a", "aac",
        "-b:a", "192k",
        output_file
    ]

    run_ffmpeg(command)
    print(f"Created: {output_file}")

# use avoid_overwrite()
