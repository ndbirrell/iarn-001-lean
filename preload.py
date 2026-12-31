# Optional helper. Run before verify.py when dependencies are not yet available.
from pathlib import Path
import subprocess
import re
root=Path(__file__).resolve().parent
mods=re.findall(r'^import (Mathlib[.A-Za-z0-9_]+)$',(root/'Light.lean').read_text('utf8'),re.M)
if len(mods)!=20:raise SystemExit('Inspect the import list before running.')
subprocess.run(['lake','exe','cache','get',*mods],cwd=root,check=True)
