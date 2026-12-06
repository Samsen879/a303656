# raw53.py
from pathlib import Path
from hashlib import sha256
import sys

source, stack = sys.argv[1:]
b = Path(source).read_bytes()
assert sha256(b).hexdigest()=="16c33012c0756236231357730ef28d523c554a356379e37cf6dbd5e7c0ac6c05"
s = b.decode()
lo = s.index("for v,bad in [")
hi = s.index("]:\n    _,x=raw", lo)
fixtures = [
 ((13570074752,568256517,105878356,20897331,809671),((14,10),(15,5),(28,9))),
 ((4236399042912,6733549794,1254682848,247566026,9525059),()),
 ((19063968047,123170139,22883576,4515328,304254),((14,2),(15,9),(28,5))),
 ((1461970322552,3921735723,728670526,143713486,9642550),()),
]
sys.argv = [source, stack]
exec(compile(s[:lo]+"for v,bad in "+repr(fixtures)[:-1]+s[hi:],source,"exec"),{})
