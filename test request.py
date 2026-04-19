import requests

try:
    r = requests.get("https://api.themoviedb.org", timeout=5)
    print("Connected")
except Exception as e:
    print(e)