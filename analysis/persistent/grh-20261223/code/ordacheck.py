"""Here after bash code/ordangle.sh 4 test and bash code/ordsmall.sh 4 test: python3 -I -B -S code/ordacheck.py"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordverify import run
from coupverify import special
if __name__=='__main__':
    run(4,weighted=True)
    run(5,lambda mode,p:special(3,p),weighted=True)
