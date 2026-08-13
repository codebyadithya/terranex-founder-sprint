import json
import urllib.request

url = "https://jsonplaceholder.typicode.com/todos/1"

with urllib.request.urlopen(url) as response:
    data = json.load(response)

print(data)
print("Title:", data["title"])