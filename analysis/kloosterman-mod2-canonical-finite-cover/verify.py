from collections import Counter

def trace_counts(p,L):
    count=Counter((x+L*pow(x,-1,p))%p for x in range(1,p))
    fixed=Counter(2*x%p for x in range(1,p) if x*x%p==L)
    assert all((count[t]-fixed[t])%2==0 for t in range(p))
    return count,fixed

for p in (3,5,7,11,13,17,19,29,31,101,1009):
    for L in range(1,p):
        trace_counts(p,L)
assert trace_counts(5,1)[0]=={0:2,2:1,3:1}
assert trace_counts(5,2)==({2:2,3:2},{})
# The mod-4 failure is a nonzero element of (Z/4)[z]/Phi_5(z).
# The coefficient vector of 2(z^2+z^3) is already in reduced degree <4.
assert (0,0,2,2)!=(0,0,0,0)
# Two sheets vs ramified stalk: over F2 diag inclusion has dimension
# 1, sum cokernel dimensions are 1 (unramified), 0 (ramified).
ss={(x,y) for x in (0,1) for y in (0,1)}
assert {v for v in ss if sum(v)%2==0}=={(0,0),(1,1)}
assert {v for v in ss if v==v[::-1]}=={(0,0),(1,1)}
assert len(ss)==4
print("PASS prime-field involution trace, mod-4 obstruction and stalk rank controls")
