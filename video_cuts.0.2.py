import subprocess
import os
from videofunctions_testing import cut_video, cut_video_precise, join_videos, run_ffmpeg, cut_video_in


def main():

    input_file = input("Input video: ").strip()
    output_file = input("Output video: ").strip()

    start = input("Start time: ").strip()
    end = input("End time: ").strip()

    cut_video_in(input_file, start, end, output_file)


if __name__ == "__main__":
    main()
