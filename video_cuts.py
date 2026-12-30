import subprocess
import os

def run_ffmpeg(command):
    try:
        subprocess.run(command, check=True)
        print("Operation completed successfully.")

    except subprocess.CalledProcessError:
        print("FFmpeg processing failed.")

    except FileNotFoundError:
        print("FFmpeg was not found.")


def cut_video(input_file, start, end, output_file):

    command = [
        "ffmpeg",
        "-i", input_file,
        "-ss", start,
        "-to", end,
        "-c", "copy",
        output_file
    ]

    run_ffmpeg(command)


def main():

    input_file = input("Input video: ").strip()
    output_file = input("Output video: ").strip()

    start = input("Start time: ").strip()
    end = input("End time: ").strip()

    cut_video(input_file, start, end, output_file)


if __name__ == "__main__":
    main()
