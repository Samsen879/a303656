#!/usr/bin/env python3
"""Exact gcd and native return certificates for unpaid quotient 99."""
from math import gcd, isqrt, lcm
from sys import argv

T = (4,1)
I = (1,0)
PAID = 470235
P = 1187
H = 297
LOCK = ((56,106),(0,211),(48645,48921),(0,97843))


def check(ok, label):
    if not ok:
        raise ValueError(label)


def mul(A,B,m):
    x,y=A
    u,v=B
    return (x*u+15*y*v)%m,(x*v+y*u)%m


def square(A,m):
    x,y=A
    return (x*x+15*y*y)%m,2*x*y%m


def power(j,m):
    A,B=I,T
    while j:
        if j%2:
            A=mul(A,B,m)
        B=square(B,m)
        j//=2
    return A


def exact_order(m,o,fs):
    check(power(o,m)==I and all(power(o//q,m)!=I for q in fs), ("exact order",m))


def residual(j,s,m):
    x,y=power(j,m)
    return (70*(x+3*y)**2+4-s)%m


def crt(pairs):
    j,L=0,1
    for a,m in pairs:
        g=gcd(L,m)
        check((a-j)%g==0, ("CRT",a,m))
        j+=L*((a-j)//g*pow(L//g,-1,m//g)%(m//g))
        L=lcm(L,m)
    return j,L


def trace(n,t,d):
    a,b=2,t
    for _ in range(n):
        a,b=b,t*b-d*a
    return a


def K(m):
    return 7**m*trace(m,8,1)-trace(m,-8,49)


def strip(n,d):
    while (g:=gcd(n,d))!=1:
        n//=g
    return n


def order_gcd(n,L):
    if n==1:
        return 1
    x,y=power(L,n)
    return gcd(n,x-1,y)


def quotient_filter(m,fs):
    n=strip(K(m),30)
    L=(PAID*m)<<((n+1).bit_length()-1)
    head=order_gcd(n,L)
    carrier=head
    for q in fs:
        carrier=strip(carrier,order_gcd(carrier,L//q))
    return head,carrier


def arithmetic_controls():
    for m,fs,expected in (
        (29,(29,),(13747,1)), (47,(47,),(283,1)), (1363,(29,47),(3890401,1)),
        (9,(3,),(521,1)), (11,(11,),(1,1)), (99,(3,11),(162646301,1187)),
    ):
        got=quotient_filter(m,fs)
        check(got==expected, ("order gcd and exact carrier",m))
        print(f"m={m}: order-gcd={got[0]}, exact carrier={got[1]}")

    check(P%4==3 and all(P%d for d in range(2,isqrt(P)+1)), "1187 inert prime")
    check(H==27*11 and H//gcd(H,PAID)==99, "unpaid quotient 99")
    exact_order(P,H,(3,11))
    check(residual(21,10,P)==residual(275,10,P)==0, "both shift-10 roots")
    check(21+275==H-1 and H//gcd(H,21)==99 and H//gcd(H,275)==27, "branch orders")
    check(gcd(K(27),K(99))%P==0 and K(9)%P!=0, "native strong-gcd countercontrol")
    check(power(2*lcm(27,99),P)==I, "order localization of the defect")
    check(327612%H==21 and 327612%P==0 and residual(327612,10,P*P)==236*P,
          "exact depth-one digit")
    check(power(H*P,P*P)==I, "prime-square holding period")
    print("Raw trace strong-gcd failure: 1187 divides K_27 and K_99 but misses K_9.")

    exact_order(29**2,870,(2,3,5,29))
    exact_order(47**2,2256,(2,3,47))
    check(power(870,29**3)!=I and power(2256,47**3)!=I, "29 and 47 exact first lifts")
    check(power(4,16)==I and power(4,32)!=I and power(16,64)==I, "dyadic phase")
    check(power(106*211,211**2)==(211**2-1,0), "211 holding period")
    check(power(48921*97843,97843**2)==I, "97843 holding period")


def fixture(a,b,c):
    check(a>=0 and b>=2 and c>=2, "use a >= 0, b and c >= 2")
    M=2**a*29**b*47**c
    k=2**max(4,a-2)*3*5*29**(b-1)*47**(c-1)
    exact_order(M,k,(2,3,5,29,47))
    J,L=crt(((0,k),)+LOCK+((21,H),(0,P)))
    check(power(J,M)==power(L,M)==I, "literal full returns")
    for s,p,unit in ((2,211,92),(6,97843,47538),(10,P,236)):
        check(power(L,p*p)==I and residual(J,s,p*p)==unit*p, ("same-index stable depth",s))
    check(residual(J,10,256)==64, "second inert prime by parity")
    print(f"M={M}, exact order={k}, J={J}, L={L}")
    print("Depth one at 211, 97843, 1187 on shifts 2, 6, 10 with even inert parity in shift 10.")
    return M,k


def main():
    arithmetic_controls()
    if len(argv)==1:
        M,k=fixture(11,2,2)
        fixture(37,3,4)
        M,k=M*27,k*3
        exact_order(M,k,(2,3,5,29,47))
        J,L=crt(((0,k),)+LOCK)
        check((M,k,J)==(102727194624,31403520,463401537074153372160), "9-clock control")
        check(power(J,M)==power(L,M)==I, "adverse full return")
        check(residual(J,2,211**2)==92*211 and residual(J,6,97843**2)==47538*97843,
              "other two witnesses retained")
        check(k%9==0 and 21%9!=0 and 275%9!=0 and residual(J,10,P)==214,
              "1187 blocked by 9 across all full returns")
        print(f"Adverse M={M}, k={k}; both 1187 roots blocked by 9.")
    else:
        check(len(argv)==4, "use replay.py or replay.py a b c")
        fixture(*(int(a) for a in argv[1:]))
    print("PASS")


if __name__=="__main__":
    main()

