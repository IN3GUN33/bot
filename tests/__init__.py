import sys, os
# Ensure project root and src are importable when running `python -m unittest`
root = os.path.dirname(os.path.dirname(__file__))
src = os.path.join(root, 'src')
if src not in sys.path:
    sys.path.insert(0, src)
if root not in sys.path:
    sys.path.insert(0, root)
