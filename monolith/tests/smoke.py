import json
from urllib.request import urlopen, Request

base = "http://localhost:8080"
with urlopen(base + "/health") as r:
    assert r.status == 200 and json.load(r) == {"status": "ok"}
req = Request(base + "/products", data=b'{"name":"Desk","price":199.9}', headers={"Content-Type":"application/json"})
with urlopen(req) as r:
    assert r.status == 201
    product_id = json.load(r)["id"]
with urlopen(base + "/products") as r:
    assert any(p["id"] == product_id and p["name"] == "Desk" for p in json.load(r))
print("Smoke tests passed")
