from math import gcd
from hashlib import sha256
from catalog import sift,factor

def generate(Y=5_000_000):
    s=sift(Y)
    for p in range(5,Y+1,2):
        if s[p]:continue
        D=factor(p-1,s)
        m=p if p%4==3 else p*p
        def order(z):
            n=p-1
            for q in D:
                while n%q==0 and pow(z,n//q,p)==1:n//=q
            if m!=p and pow(z,n,m)!=1:n*=p
            assert pow(z,n,m)==1
            return n
        a=order(9)
        b=1 if p==5 else order(5**18)
        q=max((f for f in (*D,p) if a%f==0 or b%f==0), default=1)
        e=0
        if q>1:
            n=a
            while n%q==0:e+=1;n//=q
            n=b;j=0
            while n%q==0:j+=1;n//=q
            e=max(e,j)
        yield (p,m,a,b,q,e)

if __name__=='__main__':
    with open('catalogue.tsv','w') as f:
        for row in generate():
            f.write('\t'.join(map(str,row))+'\n')
