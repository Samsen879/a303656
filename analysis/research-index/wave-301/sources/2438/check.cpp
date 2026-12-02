#include <array>
#include <cassert>
#include <gmpxx.h>
#include <iostream>
using Z=mpz_class;
using R=std::array<Z,2>;

Z gcd(const Z& x,const Z& y) {
    Z d,r,t;
    mpz_gcdext(d.get_mpz_t(),r.get_mpz_t(),t.get_mpz_t(),
               x.get_mpz_t(),y.get_mpz_t());
    assert(r*x+t*y==d);
    return d;
}

int main(int argc,char** argv) {
    assert(argc==3);
    const Z E(argv[1]),S(argv[2]),g=gcd(E,S),B=S/g,C=B/657;
    assert(g==600836544 && B%657==0 && gcd(C,657)==1 && C%55367==0);
    const Z v=7518364,w("119702367086724"),X=39480499;
    auto mul=[&](R a,R b)->R {
        return {a[0]*b[0]-w*a[1]*b[1],
                a[0]*b[1]+a[1]*b[0]+v*a[1]*b[1]};
    };
    R x={2,0},y={0,1};
    for(int i=15;i>=0;--i) {
        R z=mul(x,y); --z[1];
        if ((55367>>i)&1) {x=z;y=mul(y,y);y[0]-=2;}
        else {x=mul(x,x);x[0]-=2;y=z;}
    }
    ++x[0];
    Z N=x[0]*x[0]+v*x[0]*x[1]+w*x[1]*x[1],j=3*g*55367;
    Z h=2,k=4*X*X-2,base=k;
    auto mod=[&](Z n)->Z {
        mpz_mod(n.get_mpz_t(),n.get_mpz_t(),N.get_mpz_t());return n;
    };
    for(auto i=mpz_sizeinbase(j.get_mpz_t(),2);i-->0;) {
        Z z=mod(h*k-base);
        if(mpz_tstbit(j.get_mpz_t(),i)){h=z;k=mod(k*k-2);}
        else{h=mod(h*h-2);k=z;}
    }
    assert(mpz_sizeinbase(N.get_mpz_t(),2)==2589318 && gcd(N,h+1)==1);
    std::cout << "2589318 1\n";
}
