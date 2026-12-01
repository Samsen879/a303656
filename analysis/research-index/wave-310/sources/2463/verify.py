from math import gcd, isqrt

K = 22610
B,C = 3**92378,3**K
A,S = (B-C)//2,(B+C)//2
Q = 169*A*S
V = isqrt(2*B*B+25)
H = isqrt(169*(V*V-B*B))

def ceil(a,b):
    return -(-a//b)

# Preceding coverage replay.
N = 3**23579
M = N//13
assert B==N*N*C*C and 13*C*C<2*B and 12*B<H<=13*B
assert 1600<169*B and 13*M<=N<=14*M
assert 78*(2*(4*M).bit_length()+6)<=M
assert 12*M*M*(4*(C+1)**2+169*C*C)<13*B
assert 13*B>6*M*C and 39*B+4*C<4*H
lo,hi = ceil(65*B-112*C*C,8),(65*B+112*C*C)//8
assert 0<lo<=hi<H and hi-lo+1==28*C*C and isqrt(89)**2!=89
old = 5*H//8+173
assert lo<=old<=old+262144*2*3**(K+1)-1<=hi

x,y,w = 39*A//2,26*S//3,3**46189//2
assert x*y==Q and abs(12*abs(x-y)-65*B)<=12*w
assert 6*(4*(w+1)**2+169*C*C)<13*B
assert x%169==0 and x%2197 and y%13==0 and y%169
assert x%16==8 and y%4==2
assert x%3**(K+1)==0 and x%3**(K+2) and y%3**(K-1)==0 and y%3**K

def approx(num,den,limit):
    p0,p,q0,q = 0,1,1,0
    while den:
        a,r = divmod(num,den)
        if a*q+q0>limit:
            break
        p0,p,q0,q = p,a*p+p0,q,a*q+q0
        num,den = den,r
    return p,q

# Exact signed lattice certificate.
assert A%32==16 and S%2==1 and A%13==0 and A%169 and S%13
assert Q%2197==0 and Q%28561
checked = []
wider = 3**45660//2
left, right = ceil(65*B-8*wider, 8),(65*B+8*wider)//8
assert 0<left<lo<=hi<right<H
assert right-left+1==3**45660-1
assert right-left+1>10**208*(hi-lo+1)
lo,hi=left,right
for d0,d1 in ((lo,hi),(-hi,-lo)):
    x0 = (d0+isqrt(d0*d0+4*Q))//2
    x0 += x0*(x0-d0)<Q
    x1 = (d1+isqrt(d1*d1+4*Q))//2
    assert x0>2*B and Q<43*B*B
    assert (x0-1)*(x0-1-d0)<Q<=x0*(x0-d0)
    assert x1*(x1-d1)<=Q<(x1+1)*(x1+1-d1)
    M = (x0+x1)//2
    delta = max(M-x0,x1-M)
    assert delta<=hi-lo
    count = 0
    for first,last in ((1,K-1),(K+1,2*K-1)):
        for a in range(first,last+1,600):
            b = min(last,a+599)
            Tx,Ty = 4394*3**a,2*3**(2*K-b)
            assert Q%(Tx*Ty)==0
            i0,i1 = ceil(x0,Tx),x1//Tx
            assert i0<i1
            cap = (i1-i0+1)*3**16
            den,num = M*M*Ty,Q*Tx
            p,q = approx(num,den,cap)
            err = p*den-q*num
            assert 1<=q<=cap and gcd(p,q)==1 and abs(err)*(cap+1)<=den
            z0,z1 = sorted((err*i0,err*i1))
            base = 2*Q*M*q
            extra = q*Q*delta*delta
            assert (z1-z0)*x0+extra < den*x0
            assert ceil(base+z0,den) > ((base+z1)*x0+extra)//(den*x0)
            count += 1
    checked.append(count)
assert checked==[76,76]

print("Larger signed tangent intervals have empty lines in bands:",checked)
assert Q>30*B*B and Q<43*B*B
for width_exp, band, h, output in ((50000,1700,2,112),(55000,1200,8,608),(57000,600,64,9728)):
    k,m=h*(h+1)//2,h*(2*h+1)
    exponent_slack=92378*(m-2*k)+(2*K-(band-1))*k-width_exp*m
    assert exponent_slack>0 and 8788>43
    assert 2*ceil(K-1,band)*(2*h)==output
    print("Degree, maximum difference width exponent, count per sign:",h,width_exp,output)


