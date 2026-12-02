"""Transport the asserted coefficient-one minor for the same fixed s=63 ledger."""
from hashlib import sha256
from pathlib import Path
p=Path(__file__).resolve().parent/"window.py"
raw=p.read_bytes()
assert sha256(raw).hexdigest()=="751e4d6d3ce15c50ea6130bd817b0d1d2fd694ec388924d9ae9c3031b541eb22"
text=raw.decode()
assert text.count("((F(4741069701,10**24),1453255891),(F(4739400856,10**24),1453057498),(F(243749979,10**24),904194963),(F(243749980,10**24),904194964))")==1
text=text.replace("((F(4741069701,10**24),1453255891),(F(4739400856,10**24),1453057498),(F(243749979,10**24),904194963),(F(243749980,10**24),904194964))","((F(954032410,10**24),995720005),)")
env={"__name__":"audit","__file__":str(p)}
exec(compile(text,str(p),"exec"),env)
env["gates"]()
