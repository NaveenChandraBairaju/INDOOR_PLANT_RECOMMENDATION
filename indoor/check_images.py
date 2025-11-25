import requests
from plants_data import PLANTS

results = []
for plant in PLANTS:
    url = plant.image
    if not url:
        results.append((plant.name, 'missing', 'image field empty'))
        continue
    try:
        resp = requests.get(url, timeout=10)
        results.append((plant.name, resp.status_code, len(resp.content)))
    except Exception as exc:
        results.append((plant.name, 'error', str(exc)))

for name, status, info in results:
    print(f"{name}: {status} ({info})")
