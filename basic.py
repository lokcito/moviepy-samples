from moviepy import *

# Video base
clip = VideoFileClip(
    "./res/videos/video1.mp4"
)
clip = clip.\
    with_volume_scaled(0.8)

text = "Video basico"

clips = []
start = 0

txt = TextClip(
    text=text,
    font="./res/fonts/font2.ttf",
    font_size=120,
    color="black",
    method="caption",
    size=(clip.w, 200)
).with_position(("center", "top"))\
    .with_start(start) \
    .with_duration(7)

# 🔥 Combinar video + textos
video = CompositeVideoClip(
    [clip, txt]
)

# Exportar
video\
.write_videofile(
    "./results/result1.mp4"
)