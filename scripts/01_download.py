from pathlib import Path
import hashlib
from datetime import datetime, timezone
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'data/raw/statcast_2026.csv'
if DEST.exists():
    print('Raw CSV exists; not overwriting:', DEST)
else:
    from pybaseball import statcast
    print('Downloading 2026 MIL team games from Statcast. Network connection required.')
    # Query entire potential regular season; actual regular-season filtering happens in 02.
    df = statcast(start_dt='2026-03-01', end_dt='2026-11-15', team='MIL', verbose=True)
    if df.empty:
        raise RuntimeError('No rows downloaded. Please export manually from Baseball Savant.')
    DEST.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(DEST, index=False)
    print('Saved', len(df), 'rows to', DEST)
sha = hashlib.sha256(DEST.read_bytes()).hexdigest()
with (ROOT/'documentation/data_provenance.md').open('a', encoding='utf-8') as f:
    f.write(f'\nLocal inspection time (UTC): {datetime.now(timezone.utc).isoformat()}\n')
    f.write(f'Raw file: {DEST.name}; bytes: {DEST.stat().st_size}; SHA256: {sha}\n')
print('SHA256:', sha)
