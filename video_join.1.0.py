import subprocess
import os
from videofunctions_testing import (
    cut_video, join_videos_in, 
    run_ffmpeg, cut_video_in, avoid_overwrite, 
    validate_cutsection, to_seconds
)

def main():

    input_file1 = input("Input frst video: ").strip()
    input_file2 = input("Input scnd video: ").strip()
    #output_file = input("Output video: ").strip()

    # Ask for the output filename (optional)
    output_file = input(
        "Enter output filename (leave blank for automatic name): "
    ).strip()

    if not output_file:
        name1, extension1 = os.path.splitext(input_file1)
        name2, extension2 = os.path.splitext(input_file2)
        output_file = name1 + "_join_" + name2 + extension1
    elif not output_file.lower().endswith(".mp4"):
        output_file += ".mp4"

    # Avoid overwriting an existing file
    output_file = avoid_overwrite(output_file)


    join_videos_in(input_file1, input_file2, output_file)


if __name__ == "__main__":
    main()
