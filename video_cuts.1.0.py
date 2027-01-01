import subprocess
import os
from videofunctions import (
    run_ffmpeg, cut_video_in, avoid_overwrite, 
    validate_cutsection, to_seconds
)

def main():

    print("\t Select a section of an mp4 video.\
    \n\t Do not write filenames with quotation marks.\
    \n\t If you need reencoding use video_cuts_precise instead.\n")

    input_file = input("Input video: ").strip()
    #print(repr(input_file))  #debugging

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

    start = input("Start time (SS, MM:SS or HH:MM:SS): ").strip()
    end   = input("End time (SS, MM:SS or HH:MM:SS): ").strip()

    if end:
        try:
            validate_cutsection(input_file, start, end)
        except ValueError as error:
            print(f"Error: {error}")
            return


    cut_video_in(input_file, start, end, output_file)


if __name__ == "__main__":
    main()
