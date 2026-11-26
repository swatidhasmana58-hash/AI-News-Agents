import ollama
from news_fetcher import get_news


def create_script(articles):
    news_text = ""

    for i, article in enumerate(articles[:8], start=1):
        title = article.get("title", "")
        description = article.get("description", "")

        news_text += f"""
News {i}
Headline: {title}
Description: {description}

"""

    prompt = f"""
You are a professional television news anchor.

Write a YouTube news script using ONLY the news below.

{news_text}

Rules:
1. Start with:
Hello everyone, welcome back to today's news update.

2. Explain every news naturally.

3. Use smooth transitions like:
Now let's move to our next story.

4. Do not invent facts.

5. End with:
That's all for today's news update.
If you enjoyed this video, don't forget to Like, Share and Subscribe.
Thanks for watching, and we'll see you in the next update.

Return only the script.
"""

    response = ollama.chat(
        model="qwen2.5:7b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


if __name__ == "__main__":
    print("Fetching latest AI news...")

    articles = get_news()

    print("Generating news script with Ollama...")

    script = create_script(articles)

    print("\nGenerated Script:\n")
    print(script)

    with open("news_script.txt", "w", encoding="utf-8") as file:
        file.write(script)

    print("\nNews script saved as news_script.txt")