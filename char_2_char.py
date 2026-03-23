from moviepy import *

TIME_PER_CHAR = 0.1
TIME_PER_BREAK = 2

# 🎬 Video base
clip = VideoFileClip(
    "./res/videos/video2.mp4")\
    .with_volume_scaled(0.8)

# 🧠 Texto base
raw_text = """Hola mi nombre 
es Robotina 
CLEAR 
y me gusta 
programar en Python"""

# 🔹 Preprocesar texto
text = raw_text.replace("\n", " ")
tokens = text.split(" ")

# 🔹 Convertir a caracteres + respetar CLEAR
words = []
for token in tokens:
    if token == "CLEAR":
        words.append("CLEAR")
    else:
        if words:
            words.append(" ")
        words.extend(list(token))

# 🎯 Generar clips
clips = []
start = 0
break_line = 0
buffer = []

for i, char in enumerate(words):

    if char == "CLEAR":
        buffer = []
        break_line = i + 1
        continue

    buffer.append(char)
    text_frame = "".join(buffer)

    # ⏱️ duración dinámica
    is_last = (i == len(words) - 1) or (words[i + 1] == "CLEAR")
    duration = TIME_PER_BREAK if is_last else TIME_PER_CHAR

    txt_clip = TextClip(
        text=text_frame,
        font="./res/fonts/font2.ttf",
        font_size=120,
        color="black",
        method="caption",
        size=(clip.w, 400)
    ).with_position(
        ("center", "top")
    ) \
     .with_start(start) \
     .with_duration(duration)

    clips.append(txt_clip)
    start += duration

# 🎬 Composición final
video = CompositeVideoClip([clip, *clips])
video.write_videofile(
    "./results/result3.mp4"
)