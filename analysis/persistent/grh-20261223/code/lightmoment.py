"""Here: python3 -I -B -S code/lightmoment.py"""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,ceil
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pairmoment import root,S,read
def selector(i,j):
    # Work uniformly with Y^3 as a rational, including ties with integer caps.
    result=[0]*9
    for row in csv.reader((root/'sel.csv').open()):
        p,q,h,g=map(int,row)
        if not (i<<31)<p<=(j<<31):continue
        M=p//2;A=M//h;B=M//g
        u=min(A,B);c=gcd(A,B)
        result[0]+=1
        if u==1:continue
        result[4]+=c*c
        w=max(c**3,min(u**3,F((A*B)**2,M)))
        if w**25<=2**(3*(p.bit_length()-1)):continue
        z=S**3*w**2
        a=0;b=S*u*u+1
        while b-a>1:
            t=(a+b)//2
            if t**3>z:b=t
            else:a=t
        b=a+(a**3!=z)
        if w==c**3:result[1]+=1
        else:
            result[2 if w==u**3 else 3]+=1
            result[7]+=a;result[8]+=b
        result[5]+=a;result[6]+=b
    return result
def calc(i,j):
    f=(root/f'light_{i}_{j}.csv').read_text().splitlines()
    old,n=read(i,j)
    assert f[0]=='counts,'+','.join(map(str,n))
    s={int(k):list(map(int,row)) for k,*row in csv.reader(f[1:])}
    assert len(s)==len(f)-1 and s.pop(0)==selector(i,j)
    assert list(old)==list(s)
    for k in s:
        assert s[k][0]==old[k][0]
        n,c,u,v,b,l,h,a,d=s[k]
        assert c+u+v<=n and c<=b and 0<=a<=d<=h and 0<=l-a==h-d and h-l<=v
        assert b<=old[k][8]**2*n
    return s
def main():
    s=calc(0,32)
    s.update(calc(32,256))
    assert sum(v[0] for v in s.values())==10575634156
    print('all counts and selector PASS')
    print('j n C cap real low e6 high e6 other up e6')
    for j,(n,c,u,v,b,l,h,a,d) in s.items():
        print(j,n,c,u,v,l*10**6//(S<<j),ceil(F(h*10**6,S<<j)),ceil(F(d*10**6,S<<j)))
if __name__=='__main__':main()
