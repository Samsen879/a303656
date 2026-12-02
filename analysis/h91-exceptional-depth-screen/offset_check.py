from pathlib import Path
pbase = Path(__file__).resolve().with_name("dual_check.py")
exec(compile(pbase.read_bytes(),"<replayed #2602>","exec"))
def norm_test(a,b,offset=w):
    d=a*a-250*b*b
    H=100*b*b+18*d
    V=100*b**4+36*d*b*b+5*d*d
    u=a*b+offset*d
    f=11*u*u+2*H*u-16*d*d
    assert (11*u+H)**2-11*f == 100*V
    return f,V,11*u+H
gamma, beta = (7969,2520), (39480499,5*2496966)
eta = power(eps,2,11)
assert power(eta,12,11) == (1,0)
assert all(power(eta,12//r,11) != (1,0) for r in (2,3))
assert tuple(x*pow(31,-1,11)%11 for x in gamma) == power(eta,7,11)
assert tuple(x%11 for x in beta) == power(eta,5,11)
assert [e for e in range(12) if power(eta,e,11)[0] == 0] == [3,9]
assert (100-35100037)%6 == 3 and L%6 == 0
a,b = original(T,121)
f,v,_ = norm_test(a,b)
assert a%11 == 0 and f%11 == 6 and v%121 == 55

def norm_pair_power(k,m):
    x,y = 1,0
    for _ in range(k):
        x,y = (10*x+33*y)%m,(3*x+10*y)%m
    return x,y

assert jac(11,31) == jac(11,3) == -1
assert 3**2-11 == -2
assert norm_pair_power(16,31) == (30,0)
assert norm_pair_power(32,31**2) == (1,217)
assert (11*8**2+200*8)%31 == 10 == 14**2%31

a,b = 7969,504
assert a*a-250*b*b == 31**2 and a%31 == 8*b%31
f,v,_ = norm_test(a,b,1995589395946)
assert f == 6360495053733130**2
assert v == 6461205380741 == 1765775**2+1828454**2
print("PASS exact mod-11 exclusion on the complete marked progression and actual integer-offset control")
