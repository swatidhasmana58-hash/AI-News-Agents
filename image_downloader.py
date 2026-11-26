import os
import requests
from news_fetcher import get_news

os.makedirs("images", exist_ok=True)

# Delete old images
for file in os.listdir("images"):
    if file.endswith(".jpg"):
        os.remove(os.path.join("images", file))

articles = get_news()

image_count = 0

for article in articles:

    image_url = article.get("urlToImage")

    if not image_url:
        continue

    try:
        response = requests.get(image_url, timeout=20)

        if response.status_code == 200:
            image_count += 1

            filename = f"images/news_{image_count}.jpg"

            with open(filename, "wb") as f:
                f.write(response.content)

            print(f"✅ Downloaded {filename}")

            # Stop after 8 images
            if image_count == 8:
                break

    except Exception as e:
        print(f"❌ {e}")

print(f"\nTotal images downloaded: {image_count}")