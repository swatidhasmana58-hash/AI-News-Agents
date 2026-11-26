import requests
from config import NEWS_API_KEY

URL = "https://newsapi.org/v2/everything"

def get_news():
    params = {
        "q": "India OR Indian OR Delhi OR Mumbai OR Bengaluru",
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 10,
        "apiKey": NEWS_API_KEY
    }

    try:
        response = requests.get(URL, params=params, timeout=20)

        print("Status Code:", response.status_code)

        data = response.json()

        if data.get("status") == "ok":
            return data.get("articles", [])
        else:
            print(data)
            return []

    except Exception as e:
        print("Error:", e)
        return []


if __name__ == "__main__":
    articles = get_news()

    print("\nToday's India News\n")

    if not articles:
        print("No news articles found.")
    else:
        for i, article in enumerate(articles, 1):
            print(f"{i}. {article['title']}")
            print(f"Source: {article['source']['name']}")
            print("-" * 60)