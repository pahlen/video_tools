import subprocess
import tempfile
import os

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
