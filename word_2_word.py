from moviepy import *

# 🎬 Video base
clip = VideoFileClip(
    "./res/videos/video2.mp4"
)\
    .with_volume_scaled(0.8)

# 🧠 Texto base
raw_text = """Hola mi nombre 
es Robotina 
CLEAR 
y me gusta 
programar en Python"""

# 🔹 Separar bloques por CLEAR
blocks = [b.strip() 
    for b in raw_text.split("CLEAR") if b.strip()]

clips = []
start = 0
duration = 0.3

for block in blocks:
    words = block.split()
    buffer = []

    for word in words:
        buffer.append(word)
        text_frame = " ".join(buffer)

        txt_clip = TextClip(
            text=text_frame,
            font="./res/fonts/font2.ttf",
            font_size=120,
            color="black",
            method="caption",
            size=(clip.w, 400)
        ).with_position(("center", "top")) \
         .with_start(start) \
         .with_duration(duration)

        clips.append(txt_clip)
        start += duration

# 🎬 Composición final
video = CompositeVideoClip(
    [clip, *clips])
video.write_videofile(
    "./results/result3.mp4")