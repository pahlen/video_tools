import os

#import subprocess  #in older versions.
from videofunctions import (
    avoid_overwrite, 
    join_videos_in, 
    #run_ffmpeg,   #in older versions.
    #to_seconds,  #in older versions.
    #validate_cutsection,   #in older versions.
    #validate_input_file, #to be used.
)

def main():

    input_file1 = input("Input frst video: ").strip()
    input_file2 = input("Input scnd video: ").strip()
    #output_file = input("Output video: ").strip()

    # Ask for the output filename (optional)
    output_file = input(
        "Enter output filename (leave blank for automatic name): "
    ).strip()

    name1, extension1 = os.path.splitext(input_file1)
    name2, extension2 = os.path.splitext(input_file2)


    if extension1.lower() != extension2.lower():
        raise ValueError("Input files have different extensions")

    if extension1.lower() != ".mp4":
        raise ValueError("Only MP4 files are currently supported")

    if not output_file:
        output_file = name1 + "_join_" + name2 + ".mp4"
    elif not output_file.lower().endswith(".mp4"):
        output_file = os.path.splitext(output_file)[0] + ".mp4"


    # Avoid overwriting an existing file
    output_file = avoid_overwrite(output_file)


    join_videos_in(input_file1, input_file2, output_file)


if __name__ == "__main__":
    main()
