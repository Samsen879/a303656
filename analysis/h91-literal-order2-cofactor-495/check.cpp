#include <gmpxx.h>
#include <iostream>
using Z = mpz_class;
struct Pair { Z x, y; };

Pair mul(const Pair& a, const Pair& b, const Z& m) {
    Pair v{a.x*b.x + 10*a.y*b.y, a.x*b.y + a.y*b.x};
    if (m != 0) { v.x %= m; v.y %= m; }
    return v;
}

Pair power(Pair a, Z e, const Z& m = 0) {
    Pair b{1, 0};
    while (e != 0) {
        if (mpz_odd_p(e.get_mpz_t())) b = mul(b, a, m);
        e >>= 1;
        if (e != 0) a = mul(a, a, m);
    }
    return b;
}

Z gcd(const Z& a, const Z& b) {
    Z g;
    mpz_gcd(g.get_mpz_t(), a.get_mpz_t(), b.get_mpz_t());
    return g;
}

int main() {
    Z S("157081129293072600000");
    Z D = Z(199)*199*6367*6367*S, H = D*761*1523*1523;
    Z j = Z("136817663614266234600099") + Z(13)*199*3976*S;
    Z n = Z("10995679050515117110960") + Z(150)*199*3976*S + D*336788;
    Z C = gcd(H/64, j*n), E = 2*n, L = 128*C;
    Pair B{39480499,12484830}, G{7969,2520};
    Z X = power(B,64*C).x;

    // Clear the trace denominator with G=31*A.
    // B^L is -1 modulo X, so keep the quotient parity.
    Z d = power({31,0},2*j,X).x;
    Z t = 2*mul(power(G,2*j,X),power(B,E%L,X),X).x;
    if ((E/L)%2 != 0) t = -t;
    t %= X;
    Z u = (t*t + 49284*d*d)%X, v = 356*t*d%X;
    std::cout << gcd(H,n) << ' ' << gcd(H,j) << ' ' << C << ' '
              << mpz_sizeinbase(X.get_mpz_t(),2) << ' '
              << E%L << ' ' << (E/L)%2 << ' ' << gcd(X,31) << ' '
              << gcd(X,u+v) << ' ' << gcd(X,u-v) << '\n';
}
