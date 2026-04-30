import requests

BASE_URL = "https://a.4cdn.org"

def get_boards():
    url = f"{BASE_URL}/boards.json"
    response = requests.get(url)
    return response.json()["boards"]

def get_catalogue(board):
    url = f"{BASE_URL}/{board}/catalog.json"
    response = requests.get(url)
    return response.json()

def get_thread(board, thread_no):
    url = f"{BASE_URL}/{board}/thread/{thread_no}.json"
    response = requests.get(url)
    return response.json()["posts"]

