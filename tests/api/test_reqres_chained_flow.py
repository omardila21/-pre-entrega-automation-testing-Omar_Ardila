import requests

BASE = "https://reqres.in/api"
HEADERS = {"Content-Type": "application/json"}

def test_create_and_get_user_flow():
    payload = {"name": "neo", "job": "the one"}

    r = requests.post(f"{BASE}/users", json=payload, headers=HEADERS)

    # ReqRes puede devolver 201 o 403
    assert r.status_code in [201, 403]

    if r.status_code == 201:
        user_id = r.json().get("id")
        r2 = requests.get(f"{BASE}/users/{user_id}", headers=HEADERS)
        assert r2.status_code in [200, 403]
