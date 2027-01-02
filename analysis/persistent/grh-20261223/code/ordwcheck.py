"""Here after bash code/ordweighted.sh 4 test: python3 -I -B -S code/ordwcheck.py"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from coupverify import special
from ordverify import run
if __name__=='__main__':run(3,special,weighted=True)
