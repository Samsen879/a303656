from collections import Counter
from fractions import Fraction
from math import gcd,isqrt,lcm
from catalog import catalogue
from anchor import read_base, W

def order(z,p):
    assert all(p%d for d in range(2,isqrt(p)+1))
    m=p*p
    n=p*(p-1)
    for d in range(2,p+1):
        while n%d==0 and pow(z,n//d,m)==1:
            n//=d
    return n

def late_label(p,c,d,x,y,mod):
    return (pow(3,c+2*x,mod)+pow(5,d+18*y,mod))%mod

def baseline(H=None):
    if H is None:H,_=catalogue(5_000_000)
    C0=read_base()
    W13=set(W)|{5,13,17,29,73,97}
    R={p:r[:3] for p,r in H.items()}
    assert len(R)==53474 and not set(R)&W13
    for p in W13:
        if p%4==3:
            R[p]=p,*C0[p]
        else:
            R[p]=p*p,order(9,p),1 if p==5 else order(5**18,p)
    M,N=(lcm(*(r[j] for r in C0.values())) for j in (0,1))
    assert M%1015==N%203==0 and (M|N)&1 and M%2==N%2==1
    assert M%193 and N%193
    assert R[40531]==(40531,20265,1351) and 193 in (1351//7,20265//105)
    assert R[5]==(25,10,1) and R[29]==(841,406,203)
    a,b=2*M,N
    for p in (13,73,17,97):
        _,r,s=R[p];A,B=lcm(a,r),lcm(b,s)
        assert max(A//a,B//b)>=2
        j=0 if A>a else 1
        assert (pow(9,A//2,p*p) if j==0 else pow(5**18,B//2,p*p))==p*p-1
        a,b=A,B
    assert (a,b)==(8*M,16*N)
    gamma=Fraction(5990395697,2250000000000)
    assert (gamma-Fraction(1,1015))/32==Fraction(766050326491,14616000000000000)
    assert pow(81,5,25)==pow(81,203,841)==pow(5**18,203,841)==1
    assert pow(9,5,25)==24 and pow(9,203,841)==840
    # Direct fixed-fiber failure of a one-bit packet, even before 193.
    assert [(pow(9,x,25), (pow(9,x,841)+1)%841) for x in (0,1015)]==[(1,2),(24,0)]
    print('BASELINE PASS:',len(R),'rows, all 36 phases, arbitrary row targets')
    return R,M,N

def main(H=None):
    R,M,N=baseline(H)
    X,Y=(lcm(*(r[j] for r in R.values())) for j in (1,2))
    p=193;m=p*p
    assert p not in R
    assert (order(9,p),order(5**18,p))==(1544,6176)
    assert X%1544==0 and Y%6176==3088 and pow(5**18,3088,m)==m-1
    # All rows use zero as forbidden target except row 193, which uses 2.
    for p,(mod,a,b) in R.items():
        assert X%a==Y%b==0
        assert late_label(p,0,0,0,Y,mod)==late_label(p,0,0,0,2*Y,mod)==(1 if p==5 else 2)
    assert [late_label(193,0,0,0,y,m) for y in (Y,2*Y)]==[0,2]
    # The extra digit remains physical even though reducing mod p
    # would give a much smaller order for both bases.
    assert pow(5**18,Y,m)==m-1 and pow(9,X,m)==1
    # Freeze x mod 8 and y mod 32 before the simultaneous odd lift.
    # This literal q=193 grid reaches the upper bound 193 on one row.
    p=193
    m=p*p
    g,h=pow(9,8,m),pow(5**18,32,m)
    U={pow(g,u,m) for u in range(p)}
    V={pow(h,v,m) for v in range(p)}
    assert U==V and len(U)==p
    counts=Counter((u+v)%m for u in U for v in V)
    assert max(counts.values())==193 and counts[2]==193
    print('fixed new binary digit: 8079 - 193 = 7886 guaranteed q=193 survivors')
    print('joint extension:',len(R)+1,'rows; new row 193; exact periods 1544 6176')
    print('period residues:',X%1544,Y%6176,'; old rows unchanged; new outputs 0 2')
if __name__=='__main__':
    import sys
    if '--baseline' in sys.argv:
        baseline()
    else:
        main()

