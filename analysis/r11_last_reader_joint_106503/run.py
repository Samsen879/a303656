import os
import subprocess
import sys

from catalog import regenerate
from descend import main as unfold, source
from anchor import main as anchors
import extend193
import group

if not __debug__:
    raise SystemExit("Run Python with assertions enabled")
H,_,_=regenerate()
subprocess.run([os.getenv('CXX','c++'),'-O3','-std=c++17','caps.cpp','-o','caps'],check=True)
with open('caps.in','w') as f:
    for p,(_,a,b,A,B) in source().items():
        for q in sorted(A.keys()&B.keys()):
            if q>=17:print(p,q,a,b,file=f)
with open('caps.in') as u, open('caps.out','w') as v:
    subprocess.run(['./caps'],stdin=u,stdout=v,check=True)
unfold()
anchors()
if '--base' in sys.argv:
    extend193.baseline(H)
else:
    extend193.main(H)
    if '--193-only' not in sys.argv:
        group.main(H)
