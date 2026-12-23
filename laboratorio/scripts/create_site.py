import subprocess
from pathlib import Path

secret = Path('/run/lab-secrets/admin-password.txt').read_text().strip()
subprocess.run(['bench', 'new-site', 'melissa-sqlite.localhost', '--db-type', 'sqlite'],
               input=secret + '\n' + secret + '\n', text=True, check=True)
