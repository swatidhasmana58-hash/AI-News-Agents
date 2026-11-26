import requests

API_KEY = "***************************"       # Your generated API Key
url = (
    f"https://newsapi.org/v2/top-headlines?"
    f"country=in"
    f"&pageSize=10"
    f"&apiKey={API_KEY}"
)

response = requests.get(url, timeout=30)
data = response.json()

if data["status"] == "ok":
    articles = data["articles"]

    print("\nToday's India News\n")

    for i, article in enumerate(articles, start=1):
        print(f"{i}. {article['title']}")
        print(f"Source: {article['source']['name']}")
        print(f"Description: {article['description']}")
        print("-" * 60)
else:
    print(data)