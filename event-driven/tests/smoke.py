import json
import subprocess
from time import sleep
from urllib.request import Request, urlopen

base = "http://localhost:5002"
with urlopen(Request(base + "/orders", data=b'{"userId":1,"itemId":2,"qty":1}', headers={"Content-Type":"application/json"})) as r:
    assert r.status == 201
    order_id = json.load(r)["id"]
with urlopen(Request(base + "/orders/" + order_id + "/replay", method="POST")) as r:
    assert r.status == 202
for attempt in range(40):
    logs = subprocess.check_output(["docker", "compose", "logs", "--no-color", "billing", "notifications"], text=True)
    matching = [line for line in logs.splitlines() if order_id in line]
    if any("EmailSent" in line for line in matching) and any("Duplicate ignored" in line for line in matching):
        assert sum("PaymentCaptured" in line for line in matching) == 1
        assert sum("EmailSent" in line for line in matching) == 1
        print("Event flow and duplicate check passed:", order_id)
        break
    sleep(1)
else:
    raise AssertionError("Expected events not found in logs")
