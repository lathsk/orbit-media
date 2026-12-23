import sys,importlib
n=sys.argv[1]; R=importlib.import_module('render_e'+n)
R.cover(1.0).convert('RGB').save(sys.argv[2])
