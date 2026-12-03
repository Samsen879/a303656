from hashlib import sha256
from json import loads
from math import gcd
from pathlib import Path
import sys
source=Path(sys.argv[1]).read_bytes()
assert sha256(source).hexdigest()=='4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa'
stock=int(dict(loads(source))[31],16)
r=loads(Path('receipt.json').read_bytes())
assert r['excluded_phases']==list(range(1,8))
for j,row in enumerate(r['summary'],1):
    assert row['j']==j and row['transfer_terms']+row['terms_new']==row['terms']
    assert (row['terms_new'],row['transfer_terms'])==((126727,506911) if j==1 else (0,633639))
tiles=r['new_products']['tiles']
assert [t['span'] for t in tiles]==[[0,65536],[65536,126727]]
for t in tiles:
    a,b=t['span']
    c,last=t['first'],t['last']
    assert c%279072==217057 and last-c==279072*(b-a-1)
    v=1
    for x in range(c,last+1,279072): v=v*x%stock
    assert v==int(t['product_hex'],16) and gcd(v,stock)==1
assert r['omission']['gaps']==[[0,65536,126727]] and r['omission']['excluded'] is None
d=r['shallow_allocation_control']
assert d['key']==[193,1] and [32,33] in [x[0] for x in d['j1']['archived_allocations']]
assert [32,33] not in [x[0] for x in d['j2']['archived_allocations']]
assert r['duplicate_rejected']
assert (r['original_j1_through_j8']['covered'],r['original_j1_through_j8']['empty'],r['original_j1_through_j8']['open'])==(123,40,429)
print('PASS: exact new shallow product, six complete deep transfers and the last-tile adverse control')
