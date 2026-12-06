I, T = (1,0,0,1), (4,3,5,4)
def mul(a,b,m):
    return tuple(sum(a[2*i+h]*b[2*h+j] for h in (0,1))%m
                 for i in (0,1) for j in (0,1))
def power(j,m):
    a,b = I,T
    while j:
        if j&1:
            a = mul(a,b,m)
        b,j = mul(b,b,m),j//2
    return a
def f(j,s,m):
    a,b,_,_ = power(j,m)
    return (70*(a+b)**2+4-s)%m

assert power(29,59**2) == (3480,1416,2360,3480)
assert power(3422,59**2) == I
assert [pow(33,2*a+1,59) for a in (11,17)] == [18,23]
for a,A,B,h in ((11,44,15,40),(17,29,44,18)):
    assert f(a,10,59**2) == 59*A
    assert f(a+29,10,59**2) == 59*((A+B)%59)
    assert (a-29*A*pow(B,-1,59))%59 == h
rows = ((2,211),(6,479),(10,59),(34,83))
j,K = 30507901143968320,76360564727705580
assert power(j,20) == power(K,20) == I
assert [power(K,p*p) for _,p in rows] == [I]*4
assert [f(j,s,p*p)//p for s,p in rows] == [92,333,44,52]
assert all(f(j,s,p*p)%p == 0 for s,p in rows)
for j,a,r in ((94111329273420,17,59*11),
              (143963914709040,11,59**2*50)):
    assert j%4532053221420 == 3470264845020
    assert (j%29,j%59,j%6868860,j%22366) == (a,40,2400,10550)
    assert f(j,10,59**(2 if a==17 else 3)) == r
assert {j for j in range(29) if f(j,10,59)==0} == {11,17}
assert {j for j in range(29*59) if f(j,10,59**2)==0} == {
    a+29*((-A*pow(B,-1,59))%59) for a,A,B in ((11,44,15),(17,29,44))}
assert [next(j for j in range(1,20) if power(j,q)==I) for q in (2,3,5)] == [2,3,10]
print("PASS: shift 10 exact lift, complete return, joint four-shift and adverse controls")
