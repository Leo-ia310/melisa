"""Pass secrets over stdin, rather than logging them or embedding in process arguments."""
import subprocess
from pathlib import Path

secrets = Path('/run/melisa-secrets')
root_password = (secrets / 'db-password.txt').read_text().strip()
admin_password = (secrets / 'admin-password.txt').read_text().strip()
subprocess.run(
    ['bench', 'new-site', 'melisa.localhost', '--db-host', 'mariadb',
     '--db-root-username', 'root', '--mariadb-user-host-login-scope=%'],
    input=root_password + '\n' + admin_password + '\n' + admin_password + '\n',
    text=True, check=True,
)
