import os

from crawlora_flightradar24 import Flightradar24Client

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with Flightradar24Client(api_key=api_key) as client:
    aircraft_families = client.aircraft_families()
    print('aircraft_families', aircraft_families)
    airline = client.airline(airline='UAL')
    print('airline', airline)
