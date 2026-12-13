import json
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError
from time import sleep

base = "http://localhost:8080"
for attempt in range(20):
    try:
        with urlopen(base + "/catalog/items", timeout=3) as r:
            assert r.status == 200 and json.load(r)[0]["id"] == 1
        break
    except (URLError, TimeoutError):
        if attempt == 19:
            raise
        sleep(1)
with urlopen(base + "/users/1") as r:
    assert json.load(r)["email"] == "user@example.com"
req = Request(base + "/orders", data=b'{"userId":1,"itemId":1,"qty":1}', headers={"Content-Type":"application/json"})
with urlopen(req) as r:
    assert r.status == 201 and json.load(r)["id"] > 0
print("E2E tests passed")
