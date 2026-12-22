import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

for name in sorted(os.listdir(ROOT)):
    if name.startswith("lab") and os.path.isdir(os.path.join(ROOT, name)):
        path = os.path.join(ROOT, name)
        if path not in sys.path:
            sys.path.insert(0, path)
