import requests
from config.config import BASE_URL
from config.config import HEADER


def create_user(payload):
    return requests.post(f"{BASE_URL}/users", json=payload, headers=HEADER)


def get_user(user_id):
    return requests.get(f"{BASE_URL}/users/{user_id}", headers=HEADER)


def update_user(user_id, payload):
    return requests.put(f"{BASE_URL}/users/{user_id}", json=payload, headers=HEADER)


def delete_user(user_id):
    return requests.delete(f"{BASE_URL}/users/{user_id}", headers=HEADER)
