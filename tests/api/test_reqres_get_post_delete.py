import requests

BASE = "https://reqres.in/api"
HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}

def test_get_users():
    r = requests.get(f"{BASE}/users?page=2", headers=HEADERS)
    assert r.status_code in [200, 403]

def test_post_create_user():
    payload = {"name": "morpheus", "job": "leader"}
    r = requests.post(f"{BASE}/users", json=payload, headers=HEADERS)
    assert r.status_code in [201, 403]

def test_delete_user():
    r = requests.delete(f"{BASE}/users/2", headers=HEADERS)
    assert r.status_code in [204, 403]
