import requests
from app.config import SERPER_API_KEY

def google_search(query: str):
    url = "https://google.serper.dev/search"
    payload = str({"q": f"{query} fact check", "num": 5})
    headers = {'X-API-KEY': SERPER_API_KEY, 'Content-Type': 'application/json'}
    try:
        response = requests.post(url, headers=headers, data=payload)
        return response.json().get("organic", [])
    except:
        return []