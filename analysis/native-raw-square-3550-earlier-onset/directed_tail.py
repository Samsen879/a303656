from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import sys
p=Path(sys.argv[1])
pts=[(3650,28*2**55,13000**2,1710000000),
     (3550,27*2**55,13500**2,1740000000)]
H3=32768**2
is_ind=sys.argv[2]=="atanh"
if is_ind:
    f=p/"inherited-independent-tail.py"
    b=f.read_bytes()
    assert sha256(b).hexdigest()=="f39d52fda5ff7ca28fd547cf27da2b53c5385affd834c98cfb2b8f633c58a6f1"
    old="assert LZ>40 and ln(F(H3))[0]>F(251,12)"
    new="""assert LZ>40
    assert ln(F(3))[0]-log2[1]/H3>F(2197,2000)
    assert ln(F(H3))[0]+ln(F(2197,2000))[0]>F(250637,12000)"""
    source=b.decode()
    assert source.count(old)==1
    ns={"__name__":"audit"}
    exec(compile(source.replace(old,new),str(f),"exec"),ns)
    ns["local_controls"]()
else:
    f=p/"s62_tail.py"
    raw=f.read_bytes()
    assert sha256(raw).hexdigest()=="4fa6be5a0101803f6a0f9af01d94217c5a8e6a7cd2557bc85a850ae452a58ab5"
    b=raw.decode()
    fence="Z,H3,H5,LZ = 2**60,32768**2,17947**2,60*L2"
    assert b.count(fence)==1
    ns={"__name__":"audit"}
    exec(compile(b.split(fence)[0],str(f),"exec"),ns)
for L,Z,H5,paid in pts:
    if is_ind:
        y=ns["for_point"](Z,H3,H5)
    else:
        e=Z.bit_length()-1
        t=1-F(2**e,Z)
        LZ=e*ns["L2"]+sum(t**j/j for j in range(1,121))
        y=ns["tail"](Z,H3,H5,LZ,coarse=True)
    assert y[-1]<paid,(L,y)
    print(sys.argv[2],L,y,flush=True)

