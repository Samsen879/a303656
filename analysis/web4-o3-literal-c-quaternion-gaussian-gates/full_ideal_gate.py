"""Stdlib-only exact left-R-ideal gate and Gaussian decoder, D=4881.

H is a 4x4 integer matrix whose columns use basis (1,i,e,ie), e=(1+j)/2.
decode(N,H) verifies ALL hypotheses; on success it returns actual x,y with
x*x+y*y=N. No factorization, primality oracle, floating point or local-point
inference is used. With no arguments, run genuine positive/negative controls.
The optional JSON-certificate CLI is strictly bound to the literal original C;
only the reusable decode(N,H) function is generic in N.
"""
from math import gcd
import json, sys

D = 4881

def li(v):
    a,b,c,d=v
    return (-b,a,-d,c)

def le(v):
    a,b,c,d=v
    return (1220*c,b-1220*d,a+c,-b)

def ri(v):
    a,b,c,d=v
    return (-b-d,a+c,d,-c)

def columns(H): return list(zip(*H))
def matrix(cols): return [list(x) for x in zip(*cols)]
def principal(v): return matrix((v,li(v),le(v),li(le(v))))

def det3(A):
    return (A[0][0]*(A[1][1]*A[2][2]-A[1][2]*A[2][1])
            -A[0][1]*(A[1][0]*A[2][2]-A[1][2]*A[2][0])
            +A[0][2]*(A[1][0]*A[2][1]-A[1][1]*A[2][0]))

def det_adj(H):
    cof=[[(-1)**(i+j)*det3([[H[k][l] for l in range(4) if l!=j]
                           for k in range(4) if k!=i])
          for j in range(4)] for i in range(4)]
    return sum(H[0][j]*cof[0][j] for j in range(4)),matrix(cof)

def gaussian_gcd(z,w):
    while w!=(0,0):
        x,y=z; a,b=w; n=a*a+b*b
        q=((2*(x*a+y*b)+n)//(2*n),(2*(y*a-x*b)+n)//(2*n))
        z,w=w,(x-q[0]*a+q[1]*b,y-q[0]*b-q[1]*a)
    return z

def decode(N,H):
    assert isinstance(N,int) and N>0 and gcd(N,2*D)==1, 'N coprime 2D'
    assert len(H)==4 and all(len(row)==4 and all(type(x)==int for x in row)
                            for row in H), 'integer 4x4 basis'
    det,adj=det_adj(H)
    assert abs(det)==N*N, 'index must be exactly N^2'
    def inside(v): return all(sum(row[k]*v[k] for k in range(4))%det==0
                             for row in adj)
    for name,action in [('left i',li),('left e',le),('right i',ri)]:
        assert all(inside(action(v)) for v in columns(H)), name+' stability'
    g=(0,0)
    for a,b,c,d in columns(H):
        g=gaussian_gcd(g,(2*a+c,2*b+d))
    assert g[0]*g[0]+g[1]*g[1]==N, 'Gaussian output norm'
    return tuple(abs(x) for x in g)

def reject(N,H,reason):
    try:
        decode(N,H)
    except AssertionError as exc:
        assert str(exc)==reason, (str(exc),reason)
    else:
        raise AssertionError('invalid candidate unexpectedly accepted')

if __name__=='__main__':
    if len(sys.argv)>1:
        data=json.load(open(sys.argv[1]))
        literal_C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
        assert rem==0 and data['N']==literal_C, 'certificate target must be literal C'
        x,y=decode(literal_C,data['H'])
        print(json.dumps({'target':'literal C','x':x,'y':y}))
    else:
        for N,x,y in [(41,5,4),(245,7,14)]:
            out=decode(N,principal((x,y,0,0)))
            assert out[0]**2+out[1]**2==N
            print('accepted actual Gaussian ideal',N,out)
        # 245 has inert square content 7^2: no primitive assumption is hidden.
        reject(133,principal((8,105,3,0)),'right i stability')
        C,r=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
        assert r==0
        a=68248115439546959849817435571092475379441525015751864585003434745847789594235503208832147887304406718898971078813839167419831
        b=142991727069295733093077558431480169822414060291263111500248325524833351284140893769883117806547903152781318606457660987374980
        assert a*a+b*b-32*D==C
        I=principal((a-4,b-4,8,8))
        reject(C,I,'right i stability')
        reject(C,matrix([ri(v) for v in columns(I)]),'right i stability')
        R=[[int(i==j) for j in range(4)] for i in range(4)]
        reject(C,R,'index must be exactly N^2')
        reject(C,[[C*x for x in row] for row in R],'index must be exactly N^2')
        print('rejected N=133 and all four original-C closure candidates')
        print('Original C remains UNKNOWN: no accepted ideal of index C^2.')
