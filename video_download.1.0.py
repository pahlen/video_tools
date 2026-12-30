import re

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


import os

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

def download_video():

    # Ask for the YouTube URL
    url = input("Enter the YouTube video URL: ").strip()

    if not url:
        print("Error: You must provide a URL.")
        return

    # Ask for the output filename (optional)
    output_name = input(
        "Enter output filename (leave blank for original name): "
    ).strip()

    if not output_name:
        output_name = "%(title)s.%(ext)s"
    elif not output_name.lower().endswith(".mp4"):
        output_name += ".mp4"

    # Avoid overwriting existing files
    if "%(" not in output_name:
        output_name = avoid_overwrite(output_name)

    # Ask for the download section (optional)
    section = input(
        "Enter download section (e.g. 23:48-25:04), "
        "or leave blank for the whole video: "
    ).strip()

    if section:
        try:
            validate_section(section)
        except ValueError as error:
            print(f"Error: {error}")
            return


    # Ask for maximum resolution (optional)
    resolution = input(
        "Enter maximum resolution (e.g. 480, 720, 1080), "
        "or leave blank for best available: "
    ).strip()

    if resolution:
        if not resolution.isdigit() or int(resolution) <= 0:
            print("Error: Resolution must be a positive integer.")
            return

    # Construct the yt-dlp command
    command = [
        "yt-dlp",
        "-S", "vcodec:h264",
        "--merge-output-format", "mp4",
        "-o", output_name
    ]

    # Add download section if provided
    if section:
        command.extend(["--download-sections", f"*{section}"])

    # Add maximum resolution if provided
    if resolution:
        format_selector = (
            f"bv*[height<={resolution}][vcodec^=avc1]"
            f"+ba[ext=m4a]/b[height<={resolution}]"
        )
        command.extend(["-f", format_selector])

    # Add URL
    command.append(url)

    # Execute command
    try:
        subprocess.run(command, check=True)
        print("Download completed successfully!")

    except subprocess.CalledProcessError:
        print("Error: Download failed.")
    except FileNotFoundError:
        print("Error: yt-dlp was not found. Make sure it is installed.")


if __name__ == "__main__":
    download_video()

