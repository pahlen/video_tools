import subprocess
import os
from videofunctions_testing import cut_video, cut_video_precise, join_videos, run_ffmpeg, cut_video_in


def main():

    input_file = input("Input video: ").strip()
    #output_file = input("Output video: ").strip()

    # Ask for the output filename (optional)
    output_file = input(
        "Enter output filename (leave blank for automatic name): "
    ).strip()

    if not output_file:
        name, extension = os.path.splitext(input_file)
        output_file = name + "_cut" + extension
    elif not output_file.lower().endswith(".mp4"):
        output_file += ".mp4"

    # Avoid overwriting an existing file
    output_file = avoid_overwrite(output_file)

    # not necessary anymore.
    ## Make sure output is not the same as input
    #if os.path.normcase(os.path.abspath(output_file)) == os.path.normcase(os.path.abspath(input_file)):
    #    print("WARNING: Output filename is the same as input filename. Will rename.")
    #    #raise ValueError("Output filename cannot be the same as input filename.")
    #    return
                

    start = input("Start time: ").strip()
    end = input("End time: ").strip()

    cut_video_in(input_file, start, end, output_file)


if __name__ == "__main__":
    main()
