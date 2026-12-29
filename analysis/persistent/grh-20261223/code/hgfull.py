"""Here: python3 -I -B -S code/hgfull.py | cmp - code/receipts/hgfull.txt"""
import sys,csv
from collections import Counter
from math import isqrt
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hgverify import R,primitive,short

def test(k,j,end):
    last=1+isqrt((1<<k)-1)
    assert last//2==end//2
    t=Counter();bits=0
    if not j:active=short(k)
    for a in range(1,end,1000):
        b=min(end,a+1000)
        suff=f'{k}_{a}_{b}_{j}'
        rows=(R/('hgfull_'+suff+'.txt')).read_text().split()
        assert rows[:2]==[str(a),str(b)] and rows[2::2]==['rows','scans','terms','nonempty','changed','maxbits']
        x=dict(zip(rows[2::2],map(int,rows[3::2]),strict=True))
        rep=list(csv.reader((R/('hgfloor_'+suff+'.csv')).open()))
        assert rep[0][0]=='range' and rep[-1][0]=='totals'
        r=Counter()
        for u in range(a,b,2):
            vmax=((1<<k)-1)//u
            for base,offset in [(3,0),(5,2)]:
                if vmax<u+offset:continue
                for s in [1,-1]:
                    if not u%base and s==(1 if base==3 else -1):continue
                    r.update(rows=1)
                    if primitive(base,u,s)>(1<<j):
                        r.update(scans=1,terms=1+(vmax-u-offset)//2)
        values={}
        for tag,u,base,s,v in rep[1:-1]:
            key=int(u),int(base),int(s)
            assert tag=='hit' and key not in values and a<=key[0]<b
            values[key]=int(v)
            if not j:assert int(v)==active.pop(key)
        assert x['changed']==0
        bits=max(bits,x['maxbits'])
        assert x['maxbits']==max((v.bit_length()for v in values.values()),default=0)
        r.update(nonempty=len(values))
        for key in ['rows','scans','terms','nonempty']:assert x[key]==r[key]
        t.update(r)
    if not j:assert not active
    print(k,j,t['rows'],t['scans'],t['terms'],t['nonempty'],bits)
if __name__=='__main__':
    test(17,0,362)
    test(27,39,11586)
