import requests

url = "https://YOUR-SERVER-URL/run"

response = requests.get(url)

print(response.text)
