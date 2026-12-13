from billing import Billing
from consumer import consume
from events import publish, timestamp

if __name__ == "__main__":
    consume("billing", Billing(publish, timestamp).handle)
