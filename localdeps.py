"""Bootstrap for a local wheel directory, including long Windows paths."""
import sys,os
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
lib=root/'.deps'
if lib.is_dir():
    name=str(lib)
    if os.name=='nt' and len(name)>168:
        import ctypes
        short=ctypes.create_unicode_buffer(2048)
        if ctypes.windll.kernel32.GetShortPathNameW(name,short,2048):
            name=short.value
    sys.path.insert(0,name)
for folder in ('art','work','proof'):
    Path(folder).mkdir(exist_ok=True)
