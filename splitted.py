from moviepy import *

# Video base
clip = VideoFileClip(
    "./res/videos/video1.mp4")
clip = clip.with_volume_scaled(0.8)

text = "Video"
text2 = "Video basico"

clips = []
start = 0

txt1 = TextClip(
    text=text,
    font="./res/fonts/font2.ttf",
    font_size=120,
    color="black",
    method="caption",
    size=(clip.w, 200)
).with_position(("center", "top"))\
    .with_start(start) \
    .with_duration(3)

txt2 = TextClip(
    text=text2,
    font="./res/fonts/font2.ttf",
    font_size=120,
    color="black",
    method="caption",
    size=(clip.w, 200)
).with_position(("center", "top"))\
    .with_start(start + 3) \
    .with_duration(clip.duration - (start + 3)) # duracion maxima

# 🔥 Combinar video + textos
video = CompositeVideoClip(
    [clip, txt1, txt2])

# Exportar
video.write_videofile(
    "./results/result2.mp4")