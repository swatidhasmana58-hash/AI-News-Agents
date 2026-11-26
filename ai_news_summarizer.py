import requests
import ollama
import os

API_KEY = "**************************"           #Put Your API Key

url = (
    f"https://newsapi.org/v2/everything?"
    f"q=AI OR artificial intelligence OR OpenAI OR ChatGPT OR Google Gemini OR Nvidia"
    f"&language=en"
    f"&sortBy=publishedAt"
    f"&pageSize=5"
    f"&searchIn=title,description"
    f"&apiKey={API_KEY}"
)

response = requests.get(url)
data = response.json()

if data["status"] == "ok":
    articles = data["articles"]

    # Create the scripts folder if it doesn't exist
    os.makedirs("scripts", exist_ok=True)

    for i, article in enumerate(articles, start=1):
        title = article["title"]
        description = article["description"] or ""

        print("=" * 70)
        print(f"NEWS {i}: {title}\n")

        prompt = f"""
Create a 45-second YouTube Shorts script.

Title:
{title}

Description:
{description}

Requirements:
- Start with a strong hook.
- Explain the news simply.
- End with: Follow for more AI updates!
"""

        result = ollama.chat(
            model="qwen2.5:7b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        script = result["message"]["content"]

        # Save the script to a text file
        with open(f"scripts/news_{i}.txt", "w", encoding="utf-8") as file:
            file.write(script)

        print(script)
        print(f"\n✅ Script saved as scripts/news_{i}.txt\n")

else:
    print("Error:", data)

