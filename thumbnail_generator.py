from PIL import Image, ImageDraw, ImageFont
import os
from news_fetcher import get_news

os.makedirs("thumbnails", exist_ok=True)

def create_thumbnail(title):
    image = Image.new("RGB", (1280, 720), color=(20, 20, 40))

    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype("arial.ttf", 50)
    except:
        font = ImageFont.load_default()

    title = title[:80]

    draw.text((50, 250), title, fill="white", font=font)

    output_path = "thumbnails/news_thumbnail.jpg"
    image.save(output_path)

    print(f"Thumbnail created: {output_path}")


if __name__ == "__main__":
    articles = get_news()

    if articles:
        title = articles[0]["title"]
    else:
        title = "Today's AI News"

    create_thumbnail(title)
    