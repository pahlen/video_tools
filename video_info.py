from fractions import Fraction
import subprocess
import json
import sys


def display_video_info(info):

    # Container information
    fmt = info.get("format", {})

    print("\nFile information")
    print("----------------")
    print(f"Filename:  {fmt.get('filename', 'Unknown')}")

    duration = float(fmt.get("duration", 0))
    minutes, seconds = divmod(int(duration), 60)

    print(f"Duration:  {minutes:02d}:{seconds:02d}")
    print(f"Format:    {fmt.get('format_long_name', 'Unknown')}")

    # Stream information
    for stream in info.get("streams", []):

        codec_type = stream.get("codec_type", "unknown")

        if codec_type == "video":

            print("\nVideo")
            print("-----")

            print(f"Codec:       {stream.get('codec_name', 'Unknown')}")

            width = stream.get("width", 0)
            height = stream.get("height", 0)
            print(f"Resolution:  {width} x {height}")

            #fps = stream.get("avg_frame_rate", "Unknown")
            #print(f"Frame rate:  {fps}")

            fps = stream.get("avg_frame_rate", "0/0")

            if fps != "0/0":
                fps = float(Fraction(fps))
                print(f"Frame rate:  {fps:.3f} fps")
            else:
                print("Frame rate:  Unknown")


        elif codec_type == "audio":

            print("\nAudio")
            print("-----")

            print(f"Codec:       {stream.get('codec_name', 'Unknown')}")
            print(f"Sample rate: {stream.get('sample_rate', 'Unknown')} Hz")
            print(f"Channels:    {stream.get('channels', 'Unknown')}")


def get_video_info(filename):

    command = [
        "ffprobe",
        "-v", "quiet",
        "-print_format", "json",
        "-show_format",
        "-show_streams",
        filename
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True
    )

    return json.loads(result.stdout)




def main():

    if len(sys.argv) != 2:
        print("Usage: python video_info.py video.mp4")
        sys.exit(1)

    filename = sys.argv[1]

    try:
        info = get_video_info(filename)
        display_video_info(info)

    except (subprocess.CalledProcessError, FileNotFoundError) as error:
        print(f"Error running ffprobe: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()



