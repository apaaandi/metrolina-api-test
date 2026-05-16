import os
import requests
import random
import string
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api.metrolinagreenhouses.com/Test/GetItemList"
DELETE_URL = "https://api.metrolinagreenhouses.com/Test/DeleteItem"
CREATE_URL = "https://api.metrolinagreenhouses.com/Test/CreateItem"
EDIT_URL = "https://api.metrolinagreenhouses.com/Test/EditItem"
HEALTH_URL = "https://api.metrolinagreenhouses.com/Test/TestEndpoint"

API_KEY = os.getenv("API_KEY")


def get_item_list():
    headers = {"apiKey": API_KEY}
    response = requests.get(API_URL, headers=headers)
    return response.status_code, response.json()


def filter_items(data, item_number, item_desc):
    return [
        item for item in data
        if str(item.get("itemNumber")) == str(item_number)
        and item.get("itemDesc", "").lower() == item_desc.lower()
    ]


def get_exact_item(item_number, item_desc):
    status, data = get_item_list()
    if status != 200:
        return None
    matched = filter_items(data, item_number, item_desc)
    return matched[0] if matched else None


def delete_item(item_key):
    headers = {"apiKey": API_KEY}
    params = {"itemKey": item_key}
    # Try DELETE first, fall back to POST if it fails
    response = requests.delete(DELETE_URL, headers=headers, params=params)
    if response.status_code == 405:
        # Method Not Allowed, try POST instead
        response = requests.post(DELETE_URL, headers=headers, params=params)
    try:
        return response.status_code, response.json()
    except:
        return response.status_code, {"raw_response": response.text}


def health_check():
    response = requests.get(HEALTH_URL)
    try:
        return response.status_code, response.json()
    except:
        return response.status_code, response.text


def create_item(item_number, item_desc):
    headers = {"apiKey": API_KEY}
    params = {"itemNumber": item_number, "itemDesc": item_desc}
    response = requests.post(CREATE_URL, headers=headers, params=params)
    try:
        return response.status_code, response.json()
    except:
        return response.status_code, {"raw_response": response.text}


def edit_item(item_key, item_number, item_desc):
    """Edit an item using POST body JSON."""
    headers = {"apiKey": API_KEY, "Content-Type": "application/json"}
    payload = {
        "itemKey": item_key,
        "itemNumber": item_number,
        "itemDesc": item_desc
    }
    response = requests.post(EDIT_URL, headers=headers, json=payload)
    try:
        return response.status_code, response.json()
    except:
        return response.status_code, {"raw_response": response.text}


def random_desc():
    """Generate a random updated description."""
    suffix = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
    return f"Automated Test Updated {suffix}"
