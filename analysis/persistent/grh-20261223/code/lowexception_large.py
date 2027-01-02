# Replay here: python3 -I -B -S code/lowexception_large.py
# Test the top 37 in the last computed window, including D >= 2^52.
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path("code").resolve()))
from lowexception_near import P,fact,parse,gamma16,price,one_axis,R
def main():
    prime=[t for t in P if t<=37]
    wheel=prod(t for t in P if t<=97)
    a=[1]+[0]*9
    large=0
    L=1<<55;H=1<<56
    def check(m):
        nonlocal large
        p=2*m+1
        a[1]+=1
        if gcd(p,wheel)>1:return
        a[2]+=1
        if pow(2,m,p)!=(p-1 if p%8==3 else 1):return
        a[3]+=1
        f=fact(m)
        a[9]+=price(f,16,m)
        h=one_axis(9,m,p,f);g=one_axis(25,m,p,f)
        D=lcm(h,g)
        if D%37:return
        a[4]+=1
        if D<m:a[6]+=1
        gam=gamma16(h,g)
        a[7]+=gam>16
        a[8]+=price(fact(D),gam,D)
        if gam>16 and D>=1<<52:large+=1
    def search(n,i):
        if n>L:check(n)
        for j in range(i,len(prime)):
            m=n*prime[j]
            if m>=H:break
            search(m,j)
    search(37,0)
    assert parse(R/"lowexception_near_testlarge.txt")=={(37,56):a}
    print("checked",37,56,large,*a)
if __name__=="__main__":
    assert __debug__
    main()
