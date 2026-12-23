import json
import re
from pathlib import Path
import requests

headers = {'Host': 'melissa-sqlite.localhost'}
response = requests.get('http://web:8001/login', headers=headers, timeout=30)
response.raise_for_status()
urls = re.findall(r'''(?:href|src)=["'](/assets/[^"']+)''', response.text)
rows = [{'url': url, 'status': requests.get('http://web:8001' + url, headers=headers,
                                         timeout=30).status_code} for url in urls]
assert rows and all(row['status'] == 200 for row in rows), rows
result = {'passed': True, 'page': 'login', 'assets': rows}
Path('/workspace/development/assets-test.json').write_text(json.dumps(result, indent=2))
print(json.dumps(result, indent=2))
