// g++ -O3 replay.cpp -lgmpxx -lgmp -o replay && ./replay
#include <gmpxx.h>
#include <cassert>
#include <iostream>
using Z = mpz_class;
struct U { Z x,y; };

Z rem(const Z& a,const Z& m) {
    Z b;
    mpz_mod(b.get_mpz_t(),a.get_mpz_t(),m.get_mpz_t());
    return b;
}
Z gcd(const Z& a,const Z& b) {
    Z g;
    mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
    return g;
}
Z inv(const Z& a,const Z& m) {
    Z b;
    bool ok=mpz_invert(b.get_mpz_t(),a.get_mpz_t(),m.get_mpz_t());
    assert(ok);
    return b;
}
U mul(const U& a,const U& b,const Z& m) {
    Z x=a.x*b.x, y=a.y*b.y;
    U c{x+10*y,(a.x+a.y)*(b.x+b.y)-x-y};
    if(m!=0) c={rem(c.x,m),rem(c.y,m)};
    return c;
}
U pw(U a,Z n,const Z& m) {
    U w{1,0};
    while(n>0) {
        if(mpz_odd_p(n.get_mpz_t())) w=mul(w,a,m);
        n>>=1;
        if(n>0) a=mul(a,a,m);
    }
    return w;
}
int main() {
    const Z h=761,p=199,q=6367,C=80,S("157081129293072600000");
    Z D=p*p*q*q*S;
    Z j=Z("136817663614266234600099")+p*13*S*3976;
    Z n=Z("10995679050515117110960")+150*p*S*3976+D*336788;
    assert(gcd(h,D)==1 && gcd(n,h*D)==C && D%C==0);

    Z a=2,b=0,x=rem(-178,h),y=40;
    for(int k=2;k<=240;k++) {
        Z nx=rem(-178*x-440*y-a,h), ny=rem(40*x-178*y-b,h);
        a=x; b=y; x=nx; y=ny;
    }
    assert(x==224 && y==318);

    U B{39480499,12484830}, W=pw(B,2*C,0);
    Z z=pw(W,380,0).y+pw(W,381,0).y;
    assert(z%W.y==0);
    Z P=z/W.y;
    assert(gcd(P,310)==1);
    Z s=inv(31,P);
    U A{rem(7969*s,P),rem(2520*s,P)};
    Z y0=rem(mul(pw(A,j,P),pw(B,n%(2*C*h),P),P).y*inv(5,P),P);
    Z z0=rem(y0*y0,P);
    Z g=gcd(P,rem(100*z0*z0+36*z0+5,P)), strict=gcd(g,P/g);
    assert(mpz_sizeinbase(P.get_mpz_t(),2)==1595066 && g==1523 && strict==1);
    std::cout << "1595066 " << g << " " << strict << '\n';
}
