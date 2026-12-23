import subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parent
for script in ['01_download.py','02_analyze.py','03_publish.py']:
    print('Running',script,flush=True)
    subprocess.run([sys.executable,str(root/'scripts'/script)],cwd=root,check=True)
print('Pipeline complete. Inspect outputs, confirm provenance and write your interpretations.')
