VIDEO TOOLS PROJECT

* Download a YouTube video (us yt-dlp) with video_download.py . v1.0 works. prompts to input url, output_name (opt.), start and end times (opt), resolution (opt.)
* Cut an mp4 video: video_cuts.py and video_cuts_precise.py . prompts input and output files, start and end times for cut. Eventually also resolution.
* videofunctions.py neeeded for the above.
* cutandjoin.0.1.py: template, need modify names of files and times. Use basic cut and join functions. Could update. Does not do checks of consistency.
* older functions (now in videofunctions.py) cutting.0.1.py, joining.0.1.py

RESTART PROMPT (for AI help)

## Environment and requirements

### Development environment

- Operating system: Linux
- Python: 3.11.18
- Environment manager: Conda / Mamba
- Environment name: `video-tools`

see video_tools.yml to set the environment.

### External programs

Installed in the Conda environment:

- FFmpeg (including ffprobe)
- yt-dlp

These programs are used from Python through `subprocess` and should be available in the environment's PATH.

Check installation with:

```bash
python --version
ffmpeg -version
ffprobe -version
yt-dlp --version
```

### Python dependencies

The project currently uses Python's standard library. No additional Python packages are required.

INTENT
I want to continue developing a small collection of Python tools for
editing and inspecting local MP4 files with FFmpeg and ffprobe.

PROJECT PHILOSOPHY - Start from scratch rather than translating old Bash
scripts. - Use Python’s standard library wherever possible. - Use
subprocess to call FFmpeg and ffprobe; do not introduce video-editing
Python libraries. - Python should be a clean, readable way to organize
FFmpeg commands, not an elaborate application. - Explain changes and
Python/FFmpeg details as we go. - Work one small step at a time. Avoid
unnecessary dependencies, classes, frameworks, interfaces, or premature
complexity. - Preserve working code. Do not suggest broad environment
changes unless necessary.

ENVIRONMENT - Linux desktop. - Mamba/Conda environment for this
project. - FFmpeg and ffprobe are installed and working. - The project
has been tested in its Python environment. Avoid reopening earlier
confusion about multiple system Python versions unless a real problem
arises.

CURRENT PROJECT STATE The project directory contains: - video_info.py —
standalone ffprobe inspector; working. - cutting.py — standalone
stream-copy cutting script; working. - joining.py — standalone
concat-demuxer joining script; working. - videofunctions.py — now
contains functions for cutting and joining. - main.py — currently a
small test driver that imports and calls functions with hard-coded
arguments.

The working functions in videofunctions.py are intended to be
approximately:

    import subprocess
    import tempfile
    import os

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

    def join_videos(video1, video2, joinedvideo):
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".txt", delete=False
        ) as file:
            listfile = file.name
            file.write(f"file '{os.path.abspath(video1)}'\n")
            file.write(f"file '{os.path.abspath(video2)}'\n")

        try:
            command = [
                "ffmpeg",
                "-f", "concat",
                "-safe", "0",
                "-i", listfile,
                "-c", "copy",
                joinedvideo
            ]
            subprocess.run(command, check=True)
        finally:
            os.remove(listfile)

        print(f"Created: {joinedvideo}")

Important: the temporary concat list is created internally and removed
afterwards. The absolute paths are necessary because the list file lives
in /tmp; otherwise FFmpeg looks for relative input paths there. The
function currently joins two files. We may later decide whether to make
it accept any number of input files.

The exact current file may differ slightly; ask me to show it if needed
rather than assuming.

FUNCTIONALITY PLANNED - Inspect a video: duration, resolution, codecs,
frame rate, audio streams, etc. - Cut a section, with fast stream-copy
and eventually frame-accurate re-encoding options. - Join compatible
video files. - Later: speed up a section and suppress its sound. -
Conversion and other audio operations may be considered later, but are
not priorities now.

NEXT TASK: DESIGN main.py I want to stop editing Python source code
every time I want to perform a basic operation. I would like a practical
command-line interface.

Two possible approaches are under consideration, and I have not decided
which I prefer:

1.  A command-line command for each operation, for example: python
    main.py cut infile.mp4 outfile.mp4 00:01:02.70 00:02:07.00 python
    main.py join infile1.mp4 infile2.mp4 outfile.mp4

    The precise order of arguments can be discussed. The goal is short,
    memorable commands, and ideally joining should eventually accept
    more than two input files.

2.  An editable template in main.py, where I change filenames and
    operation parameters and run the program. This may be more familiar
    for some workflows, but it means editing the file for each job.

I am not sure which approach I prefer. Do not decide on my behalf or
immediately build a complicated interface. First compare the two
approaches briefly, perhaps suggest a very simple compromise, and help
me choose. If command-line arguments are chosen, use Python’s standard
library (argparse is a possibility, but explain it simply). Do not
introduce a menu or graphical interface.

OUTPUT FILENAMES I want to avoid overwriting existing files. I have used
this function before:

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

This could go in videofunctions.py or a small utilities module. I would
like the main program to use it when choosing output filenames. Do not
add it until we decide where and how it should be called.

IMPORTANT DESIGN PREFERENCES - Keep the project compact. One
videofunctions.py plus main.py may be enough for now. - I previously
used one or two general-purpose files such as myfunctions.py and
functions.py; I am comfortable with that organization. - Use main.py to
test functions as well as eventually run the real operations. A separate
testing framework is unnecessary. - I prefer a straightforward
command-line workflow and familiar FFmpeg-style arguments. - Explain the
reasoning behind each change, but do not overwhelm me with future
code. - Do not add the speed operation yet. It is independent and can
wait. - Do not start by rewriting the working cutting/joining functions.
Build on what already works.

Start by discussing the choice between an editable template and
operation-specific command-line arguments. Then proceed one small step
at a time.

# ------------------------------------------------------------------------------

videofunctions.py
    inspect_video()
    cut_video()
    join_video()
    resize_video()
    change_speed()
    mute_audio()
    remove_audio()
    extract_audio()

ask the user what to do and collect the necessary parameters.
 
+ fade to black , iris from/out to black, 
or crossfade
