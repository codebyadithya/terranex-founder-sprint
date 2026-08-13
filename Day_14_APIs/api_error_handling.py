import urllib.request
import urllib.error


def fetch_data(url):

    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            return response.read().decode("utf-8")

    except urllib.error.HTTPError as error:
        print(f"HTTP Error: {error.code}")

    except urllib.error.URLError as error:
        print(f"Network Error: {error.reason}")

    except TimeoutError:
        print("Request timed out")

    return None


data = fetch_data(
    "https://jsonplaceholder.typicode.com/invalid-endpoint"
)

print("Result:", data)