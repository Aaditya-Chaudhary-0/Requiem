import requests
url = "http://127.0.0.1:8000/health"
responce = requests.get(url,timeout=5)

print(responce.status_code)
