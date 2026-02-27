# tools/ddg_search_tool.py

import requests
from bs4 import BeautifulSoup

def ddg_search(query):

    url = f"https://html.duckduckgo.com/html?q={query}"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    results = []

    for item in soup.find_all("a", {"class": "result__a"}, limit=10):
        results.append({
            "title": item.get_text(),
            "link": item.get("href")
        })

    return results