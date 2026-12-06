from collections import Counter
from hashlib import sha256
from itertools import product
from json import loads
from pathlib import Path
from quotient import third_lift
from ramified import residual, k

def holdout(x,m):
    a,y,z,w=x
    b=(y+z)**2+3*w-9
    return ((a+y*z)%m,b%m,(b+z**3)%m)
assert third_lift(holdout,[0]*4,3)==(3,2,9,243)
def brute(m):
    return [x for x in product(range(0,m,3),repeat=4) if not any(holdout(x,m))]
boxes=[brute(m) for m in (9,27,81)]
assert [len(b) for b in boxes]==[27,243,729]
assert (0,3,0,0) in boxes[-1]
assert not any(tuple(y%9 for y in x)==(0,0,3,0) for x in boxes[-1])

def native():
    src=Path(__file__).with_name('final_cpp_canonical.json').read_bytes()
    assert sha256(src).hexdigest()=="9c630bd0d81a8ca9bcf25b1dc37384b2e4f58d2fcdf0056aee3e14ca3ed4c463"
    expected={6:Counter({(5,2):19,(6,5):5,(7,5):1,(7,3):1}),8:Counter({(3,2):12,(1,1):1,(0,0):2})}
    counts={6:Counter(),8:Counter()}
    failed=Counter()
    parents=children=0
    for rows,_ in loads(src):
        degree=max(j for row in rows for j,x in enumerate(row) if x)
        if degree not in counts:
            continue
        flat=[x for row in rows for x in row[1:]]
        z=next(i for i,x in enumerate(flat) if x)
        def F(t,m):
            a=[r[:] for r in rows]
            for i in range(4):
                a[i][0]=k[i]
                a[i][1:]=t[8*i:8*i+8]
            return residual(a,m,twist=1)+[(t[z]-flat[z])%m]
        answer=third_lift(F,flat,11)
        if answer is None:
            failed[degree,2]+=1
            continue
        d,w,n2,n3=answer
        counts[degree][d,w]+=1
        if not n2:
            failed[degree,3]+=1
        if degree==6:
            parents+=n2
            children+=n3
    assert counts==expected and failed=={(8,2):51,(8,3):15}
    assert (parents,children)==(2085556,35147568282046)
    print("PASS",counts,failed,parents,children)
if __name__=="__main__":
    native()
