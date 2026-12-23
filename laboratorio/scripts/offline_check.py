import json
import socket
from pathlib import Path
import requests

results = []
for host, port in [('1.1.1.1', 443), ('8.8.8.8', 53)]:
    try:
        with socket.create_connection((host, port), timeout=3):
            results.append({'destination': f'{host}:{port}', 'reachable': True})
    except OSError as error:
        results.append({'destination': f'{host}:{port}', 'reachable': False,
                        'error_type': type(error).__name__, 'errno': error.errno})
response = requests.get('http://web:8001/api/method/ping',
                        headers={'Host': 'melissa-sqlite.localhost'}, timeout=20)
response.raise_for_status()
assert response.json()['message'] == 'pong'
assert all(not row['reachable'] for row in results), results
result = {'passed': True, 'egress_probes': results, 'local_api': response.json(),
          'scope': 'Docker internal network; Windows network adapter unchanged.'}
Path('/workspace/development/offline-test.json').write_text(json.dumps(result, indent=2))
print(json.dumps(result, indent=2))
