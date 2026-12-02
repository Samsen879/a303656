from pathlib import Path
from hashlib import sha256
import re
import sys

root=Path(__file__).resolve().parent
prior=root/"sources/prior/1293-motion.py"
data=prior.read_bytes()
assert sha256(data).hexdigest()=="e3a07d3ee1603576a7196caacc02d42c21417307793031026e575545aa7598e0"
s=data.decode()
packet=root/"sources/1324"
new_bundle=packet/"a303656-second-ordinary/frozen-1257"
center=(2417842081807,41258171,7671102,1491850,529727313)
fp="188cc9d9d9ebe5914968ccee5ed25711aa604321b49095474631ff806267c4d0"
def patch(old,new):
    global s
    assert s.count(old)==1,old
    s=s.replace(old,new)

patch('bundle=here.parent/"a303656-second-ordinary/frozen-1257"',f"bundle=Path({str(new_bundle)!r})")
patch('anchors=literal_eval(here.joinpath("verify.py").read_text().split("anchors=",1)[1].split("seen=set()",1)[0])',
      "anchors="+repr({5:center}))
s,n=re.subn(r"charts=\[\[.*\]\]", "charts="+repr([[fp,[6,5],[9,5]]]),s)
assert n==1
patch("            active=u[1]\n            wanted=tuple(o)", "            active=u[1]\n            print('FROZEN-CHART-FOUND',fp,origin,flush=True)\n            wanted=tuple(o)")
patch('W=((8,7,6,6,6,1,0,0,0,0,0),(0,5,1,0,0,0,1,0,0,0,0))',
      'W=((8,7,1,6,6,1,0,0,0,0,0),(0,5,6,0,0,0,1,0,0,0,0))')
patch('(8,10,3,0,5)","(7,0,7,3,5)','(8,10,3,0,5)","(9,9,10,8,5)')
patch('(41,32,3,0,5)","(194,110,18,3,5)','(41,32,3,0,5)","(449,240,43,8,5)')
patch(r'base=(194,110,18,3,5)\n',r'base=(449,240,43,8,5)\n')
line=r'    print(\"MOTION\",active,q[:3],ij,\"PHYSICAL\",len(keys),\"AT18\",live,flush=True)\n'
patch(line, r'    assert q==(21,1,0,9)+(0,)*7 and ab==(9,5)\n    assert ij==[(41,9),(88,0),(73,3),(114,0),(63,5)] and len(keys)==p**3\n    print(\"NATIVE-MOTION\",q,ab,ij,(i0,j0),len(keys),flush=True)\n')
patch('    done.append(active)\n    print("FINISH",active,r.digest(top16),flush=True)',
      '    assert top16[0][-1]==p**17\n    print("NATIVE-ROOT-COUNT",top16[0][-1]*p**23,r.digest(top16),flush=True)\n    done.append(active)')
patch('z=env["z"]','s=s.replace("needle=\'    ctl",\'s=s.replace(\\\'def fourteenth(Q, X, V, B, D, H, U, shift, q0, N, chi, raw, F, a, ctl, ev):\\\',"def fourteenth(Q, X, V, B, D, H, U, shift, q0, N, chi, raw, F, a, ctl, ev):\\\\n    if q0!=(6,5)+(0,)*7:return\\\\n    print(\\\'PARENT-Q0\\\',q0,flush=True)")\\nneedle=\\\'    ctl\')\nz=env["z"]')
sys.argv=[str(prior),"5"]
exec(compile(s,str(prior),"exec"),{"__file__":str(prior),"__name__":"__main__"})
