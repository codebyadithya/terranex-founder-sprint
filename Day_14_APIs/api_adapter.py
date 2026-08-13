import json
import urllib.request


def get_external_data():

    url = "https://jsonplaceholder.typicode.com/todos/1"

    with urllib.request.urlopen(url) as response:
        data = json.load(response)

    return data


data = get_external_data()

print("API Data:", data)