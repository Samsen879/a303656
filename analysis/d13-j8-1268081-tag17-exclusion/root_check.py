"""Check the complete partition, gcds and the last omitted tile independently."""
from hashlib import sha256
from json import loads
from math import gcd
from pathlib import Path
import sys
raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=='4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa'
stock={int(i):int(h,16) for i,h in loads(raw)}
r=loads(Path('receipt.json').read_bytes())
lanes=r['plan']['lanes']
assert (r['key'],r['phase'],r['tag'])==([1268081,17],8,1694572635)
assert len(lanes)==5
end=[0]*5
for row in r['tiles']:
    j=row['lane']
    a,b=row['span']
    lane=lanes[j]
    assert a==end[j] and a<b<=lane['terms']
    assert row['first']==lane['first']+a*lane['step']
    assert row['last']==lane['first']+(b-1)*lane['step']
    assert gcd(int(row['product'],16),stock[lane['owner']])==int(row['gcd'],16)==1
    end[j]=b
assert end==[l['terms'] for l in lanes] and sum(end)==633639
last=r['tiles'][-1]
M=stock[lanes[-1]['owner']]
direct=1
for n in range(last['first'],last['last']+1,lanes[-1]['step']):
    direct=direct*n%M
assert direct==int(last['product'],16)
assert last['span']==[65536,126728]
assert r['omission']['gaps']==[[4,*last['span']]] and r['omission']['excluded'] is None
assert r['duplicate_rejected'] and r['ledger']['all_j1_through_j8']=={'covered':116,'empty':40,'open':436}
print('PASS: all ten stock gcds, 633639 terms, independent final tile product and ledger 116/40/436')
