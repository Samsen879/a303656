// g++ -O3 replay.cpp -lgmpxx -lgmp -o replay
// ./replay       checks C=576
// ./replay 1     checks the smaller control
#include <gmpxx.h>
#include <cassert>
#include <iostream>

using Z = mpz_class;
struct U { Z x, y; };

Z mod(const Z& x, const Z& m) {
    Z z;
    mpz_mod(z.get_mpz_t(), x.get_mpz_t(), m.get_mpz_t());
    return z;
}
Z gcd(const Z& x, const Z& y) {
    Z z;
    mpz_gcd(z.get_mpz_t(), x.get_mpz_t(), y.get_mpz_t());
    return z;
}
Z inv(const Z& x, const Z& m) {
    Z y;
    bool ok = mpz_invert(y.get_mpz_t(), x.get_mpz_t(), m.get_mpz_t());
    assert(ok);
    return y;
}
U mul(const U& a, const U& b, const Z& m) {
    Z xx = a.x*b.x, yy = a.y*b.y;
    U c{xx+10*yy, (a.x+a.y)*(b.x+b.y)-xx-yy};
    if (m != 0) c = {mod(c.x,m), mod(c.y,m)};
    return c;
}
U pw(U a, Z k, const Z& m) {
    U w{1,0};
    while (k > 0) {
        if (mpz_odd_p(k.get_mpz_t())) w = mul(w,a,m);
        k >>= 1;
        if (k > 0) a = mul(a,a,m);
    }
    return w;
}
int main(int argc, char** argv) {
    Z C(argc>1 ? argv[1] : "576");
    const Z p=199, q=6367, h=761;
    const Z S("157081129293072600000"), J=13*S;
    Z D=p*p*q*q*S;
    Z j=Z("136817663614266234600099")+p*J*3976;
    Z n=Z("10995679050515117110960")+150*p*S*3976+D*336788;
    assert((C==1 || C==576) && D%C==0 && gcd(h,D)==1);

    U B{39480499,12484830};
    U W=pw(B,2*C,0);
    Z numerator=pw(W,380,0).y+pw(W,381,0).y;
    assert(numerator%W.y==0);
    Z P=numerator/W.y;
    assert(gcd(P,310)==1);

    Z a31=inv(31,P), a5=inv(5,P);
    U A{mod(7969*a31,P),mod(2520*a31,P)};
    n %= 2*C*h;
    Z y=mod(mul(pw(A,j,P),pw(B,n,P),P).y*a5,P);
    Z z=mod(y*y,P);
    Z g=gcd(mod(100*z*z+36*z+5,P),P);
    Z strict=gcd(g,P/g);
    assert(g==1523 && strict==1);
    std::cout << mpz_sizeinbase(P.get_mpz_t(),2)
              << ' ' << g << ' ' << strict << '\n';
}
