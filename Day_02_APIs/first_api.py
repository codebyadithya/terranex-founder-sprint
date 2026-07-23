import requests
response = requests.get("https://official-joke-api.appspot.com/random_joke")
data = response.json()
print("😂 Random Joke")
print()
print("Setup:", data["setup"])
print("Punchline:", data["punchline"])