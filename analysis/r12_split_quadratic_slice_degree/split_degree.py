
from math import factorial,prod
def vp(n,p):
    j=0
    while n%p==0: n//=p;j+=1
    return j
for p,k in ((3,6),(3,10),(5,5)):
    q=p**k
    d=max(j for j in range(k) if j+vp(factorial(j),p)<k)
    b=[(-p)**j*pow(prod(1+p*i for i in range(j+1)),-1,q)%q
       for j in range(d+1)]
    for z in range(q):
        num,v=1,0
        for j,c in enumerate(b):
            v=(v+c*num)%q
            num=num*(z-j)%q
        assert (1+p*z)*v%q==1
    assert [(p,k,d+1)] in [[(3,6,5)],[(3,10,8)],[(5,5,5)]]
    print('physical, coefficient degrees',p,k,d+1,k)
