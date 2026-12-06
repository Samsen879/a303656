from decimal import Decimal as D, localcontext
with localcontext() as ctx:
    ctx.prec=64
    rho=D(47)/50
    s=(D(18)*D(3).ln()*D(9)*D(5).ln())**(-D(1)/2)
    mu=(215*rho+59*s)/312
    theta=mu+D(3)/1000
    assert 0 < s < D('0.06') and mu < theta < D(2)/3
    assert (1-theta)-theta/2 > D('0.0071')
    print(f'negative modulus exponent {theta}; gap {(1-theta)-theta/2}')
C4=sum((-1)**(x+y) for x in range(4) for y in range(4) if (x*x+y*y)%4==1)
assert C4==-8
print('PASS: exact mod-4 coefficient -8')
