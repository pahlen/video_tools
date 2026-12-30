# main.0.x.py 
# ====================================================================== #
# testing cut, join, etc, on video.mp4.
# ====================================================================== #
# One distinction worth keeping: 
# stream-copy cutting and frame-accurate cutting are two different tools. 
# Neither makes the other obsolete.
# ====================================================================== #

from videofunctions import cut_video, cut_video_precise, join_videos

cut_video(
    "input.mp4",
    "00:01:02.70",
    "00:02:07.00",
    "test_cut.mp4"
)

cut_video_precise(
    "input.mp4",
    "00:01:02.70",
    "00:02:07.00",
    "precise_cut.mp4"
)

join_videos(
    "part1.mp4",
    "part2.mp4",
    "test_joined.mp4"
)
