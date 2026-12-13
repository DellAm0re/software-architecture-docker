import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError

base = "http://localhost:8081"
req = Request(base + "/orders", data=b'{"sku":"ABC","qty":2}', headers={"Content-Type":"application/json"})
with urlopen(req) as r:
    assert r.status == 201
    order_id = json.load(r)["id"]
with urlopen(base + "/orders/" + order_id) as r:
    assert r.status == 200 and json.load(r) == {"id":order_id,"sku":"ABC","qty":2}
try:
    urlopen(base + "/orders/missing")
except HTTPError as error:
    assert error.code == 404
else:
    raise AssertionError("Expected 404")
print("Smoke tests passed")
