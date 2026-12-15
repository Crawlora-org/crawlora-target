import os

from crawlora_target import TargetClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with TargetClient(api_key=api_key) as client:
    search = client.search(q='coffee')
    print('search', search)
    stores = client.stores(place='98101', limit=3)
    print('stores', stores)
