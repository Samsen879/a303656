"""Replay the original two-reservoir scalar path using the audited modulus bound."""
import sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def pin(pr,name,digest):
    data=(ROOT/f"sources/{pr}/{name}").read_bytes()
    assert sha256(data).hexdigest()==digest
    return data.decode()


two=pin(2606,"replay_L20_two_reservoirs.py","e16c5285fb68f79d4f0ad2c9f7fa7a024298bc8e4d73c93109cf3a5dad2d8063")
source=pin(2591,"replay_L20_exact_full_q.py","071d66cde05af6deec21885a75012347fc687df397c8d1b285750700fdc05b60")
sys.argv=[__file__,str(ROOT),"full","hex"]
start=two.index("s = source[source.index(")
namespace={"source":source,"extra":70862336433948874,"sys":sys}
exec(compile(two[start:],"<pinned #2606 scalar path>","exec"),namespace)
