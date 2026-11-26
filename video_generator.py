from moviepy import (
    ImageClip,
    AudioFileClip,
    TextClip,
    CompositeVideoClip,
    concatenate_videoclips
)
from news_fetcher import get_news
import os

os.makedirs("output", exist_ok=True)

# Load audio
audio = AudioFileClip("audio/news_voice.mp3")

# Get news
articles = get_news()

if not articles:
    raise Exception("No news articles found!")

# Get downloaded images
image_files = sorted(
    [
        os.path.join("images", f)
        for f in os.listdir("images")
        if f.endswith(".jpg")
    ]
)

if not image_files:
    raise Exception("No images found!")

# Match images and articles
count = min(len(image_files), len(articles))

image_files = image_files[:count]
articles = articles[:count]

duration = audio.duration / count

clips = []

for img, article in zip(image_files, articles):

    headline = article.get("title", "Today's India News")

    image = (
        ImageClip(img)
        .resized(height=720)
        .with_duration(duration)
    )

    text = (
        TextClip(
            text=headline,
            font_size=42,
            color="white",
            method="caption",
            size=(1150, None)
        )
        .with_duration(duration)
        .with_position(("center", 620))
    )

    final = CompositeVideoClip([image, text])

    clips.append(final)

video = concatenate_videoclips(clips, method="compose")

video = video.with_audio(audio)

video.write_videofile(
    "output/news_video.mp4",
    fps=24,
    codec="libx264",
    audio_codec="aac"
)

audio.close()
video.close()

print("✅ Video created successfully!")