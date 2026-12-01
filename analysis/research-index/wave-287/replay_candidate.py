"""Run the immutable supplied mesh with the authenticated frozen bounds."""
from hashlib import sha256
from pathlib import Path

root = Path(__file__).resolve().parent
path = root/"sources/clock_candidate.py"
raw = path.read_bytes()
assert sha256(raw).hexdigest()=="05b60ad5316666b8bf0410dbc1dd84c3812d802e3c7a8834129c06aa0ebcf3d4"
p1 = root/"verify/root_s66_tail_certificate.py"
assert sha256(p1.read_bytes()).hexdigest()=="432d435bf03d914c4c8a7346925f9a0719e7f5fbf9ee7df4b7d931c7321e9df3"
source = raw.decode().replace('Path("verify/root_s66_tail_certificate.py")','(root/"verify/root_s66_tail_certificate.py")')
source = source.split("assert bound(small")[0]
ns = {"root":root, "__name__":"audit"}
exec(compile(source,str(path),"exec"),ns)
for args,expected in (
    ((ns["small"],336,2048,28,108,96,True),1635120103),
    ((ns["large"],5040,4096,24,112,128,False),1577360025),
):
    ret = ns["bound"](*args)
    assert ret==expected
    print("supplied directed mesh",len(args[0]),ret,flush=True)
ret = ns["bound"]([],1,2048,28,108,96,True)
assert ret<1886000000
print("supplied mesh without marks",ret,flush=True)
