import os
import shutil

os.umask(0o022)
here = os.path.dirname(os.path.abspath(__file__))
source = os.path.join(here, "entry.png")
out_dir = "/output"
os.makedirs(out_dir, mode=0o755, exist_ok=True)
if not os.path.isfile(source) or os.path.getsize(source) == 0:
    raise SystemExit("entry.png missing beside main.py")
target = os.path.join(out_dir, "entry.png")
shutil.copyfile(source, target)
os.chmod(target, 0o644)
print("wrote /output/entry.png")
