import os
import subprocess
import sys
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
py=sys.executable

def run(*args, **kw):
    subprocess.run(args,check=True,**kw)

def build(name,source):
    run(os.getenv('CXX','c++'),'-O3','-std=c++17',source,'-o',name)

def filter_process(args,src,dst):
    with open(src) as u,open(dst,'w') as v:
        run(*args,stdin=u,stdout=v)

run(py,'catalog.py')
build('old_caps','old_caps.cpp')
with open('old_caps.in','w') as f:
    run(py,'descend.py','--input',stdout=f)
filter_process(('./old_caps',),'old_caps.in','caps.out')
run(py,'descend.py')
run(py,'anchor.py')
run(py,'extend193.py','--baseline')
from anchor import domains,check_domains
assert all(E and 4 not in E for d in (0,9) for E,_ in domains(1,d))
assert check_domains()==1064
run(py,'orders.py')
with open('grids.in','w') as f:
    run(py,'support.py','--emit',stdout=f)
build('mu','mu.cpp')
filter_process(('./mu',),'grids.in','caps.out')
run(py,'grid.py')
run(py,'support.py')
run(py,'frontier.py')
run(py,'six_parent_rows.py')
print('PASS: inherited base, 1296 states, bridge and released frontier')
