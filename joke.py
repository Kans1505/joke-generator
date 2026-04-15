import requests

url = "https://official-joke-api.appspot.com/random_joke"

response = requests.get(url)

data = response.json()

print("😂 Joke for you:\n")
print(data['setup'])
print(data['punchline'])