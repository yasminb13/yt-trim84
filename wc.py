import sys
from pathlib import Path

p = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
n = 0
for f in (p.rglob('*') if p.is_dir() else [p]):
    if f.is_file():
        try:
            n += len(f.read_text().split())
        except Exception:
            pass
print(n)
