from hashlib import sha256
from math import gcd,isqrt,lcm,prod
from pathlib import Path
import json,sys
def pin(path, digest):
    data=Path(path).read_bytes()
    assert sha256(data).hexdigest()==digest
    return json.loads(data)
stock={b:int(m,16) for b,m in pin(sys.argv[1],"4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa")}
order={29:2448,30:2736,31:5168,32:7344,33:8208,35:46512}
u=prod(stock.values())
for d in [*order.values(),lcm(*order.values())]:
    assert gcd(u,pow(3,d//2,u)+1)==prod(v for b,v in stock.items() if d%order[b]==0)
assert gcd(stock[30]*stock[33],3**1368+1)==stock[30]
recipe=pin(sys.argv[2],"ae3ea0c907d697d39cb731cfcfa0e4a9db849687ea1193c86b031d6777b7b805")
p,q=296728803361,2076089823361
assert all(a%16416==1 and a%2!=0 and all(a%d for d in range(3,isqrt(a)+1,2)) for a in (p,q))
u=p*q
assert u==616035648955859393116321 and u%8208==1
i=recipe["phase_inventory"][0]
r=[aa for aa in i["singletons"] if aa[:2]==[20,33]]
assert i["j"]==1 and i["pair_lanes"]==1 and len(r)==1
lo,hi=r[0][2:]
assert lo<=u<=hi and (u-lo)%279072==0 and recipe["E"]*u%32==1
assert pow(3,4104,p)==191472550323!=p-1
print("PASS: mixed-stock extraction and a native projected shallow pair that fails ownership")
