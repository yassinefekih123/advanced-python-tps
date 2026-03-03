import requests


if __name__ == "__main__":
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
    print(response.status_code)
    print(response.json())
