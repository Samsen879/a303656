// g++ -O3 -std=c++17 verify.cpp -lgmpxx -lgmp -o verify && ./verify
#include <cassert>
#include <iostream>
#include <vector>
#include <gmpxx.h>

using Z = mpz_class;
using U = unsigned long;
struct Pair { Z x, y; };

Pair mul(const Pair& a, const Pair& b, const Z& mod) {
    Pair c{a.x*b.x+10*a.y*b.y, a.x*b.y+a.y*b.x};
    if (mod != 0) {
        c.x %= mod;
        c.y %= mod;
    }
    return c;
}

Pair power(Pair a, Z n, const Z& mod=0) {
    Pair z{1,0};
    while (n != 0) {
        if (mpz_odd_p(n.get_mpz_t())) z = mul(z,a,mod);
        n /= 2;
        if (n != 0) a = mul(a,a,mod);
    }
    return z;
}

const Pair W{4443,1405}, B{39480499,12484830};
const Z M("398053948983179311191600000");
const Z j("136817663614266234600099");
const Z n("14859089425478202632110960");

Z limb(U h, U floor) {
    U a = 0;
    for (U u=h; u%2==0; u/=2) ++a;
    if (floor == 0) {
        assert(a == 0);
        return power(W,h).x;
    }
    assert(2 <= floor && floor <= a);
    Z z = 1;
    for (U s=floor; s<=a; ++s)
        z *= power(B,h>>(a-s+2)).x;
    return z;
}

Z quotient(U h, U floor, const std::vector<U>& axes) {
    Z top=1, bottom=1;
    for (U mask=0; mask<(1UL<<axes.size()); ++mask) {
        U k=h, parity=0;
        for (U i=0; i<axes.size(); ++i) {
            if ((mask>>i)&1) {
                assert(k%axes[i]==0 && axes[i]%2==1);
                k /= axes[i];
                parity ^= 1;
            }
        }
        (parity ? bottom : top) *= limb(k,floor);
    }
    assert(top%bottom == 0);
    return top/bottom;
}

Pair phase(const Z& N, const Z& index) {
    Z inv, q=31;
    assert(mpz_invert(inv.get_mpz_t(),q.get_mpz_t(),N.get_mpz_t()));
    return mul(power({7969*inv,2520*inv},j,N),power(B,index,N),N);
}

Z root_gcd(const Z& N, const Z& index) {
    const Pair z=phase(N,index);
    const Z y2=z.y*z.y%N;
    const Z F=(4*y2+36)*y2+125;
    Z g;
    mpz_gcd(g.get_mpz_t(),N.get_mpz_t(),F.get_mpz_t());
    return g;
}

Z stripped(Z N) {
    for (Z p : {2,3,5,7,11,23,31,37,41})
        mpz_remove(N.get_mpz_t(),N.get_mpz_t(),p.get_mpz_t());
    return N;
}

int main() {
    const Pair b=mul(W,W,0);
    assert(W.x*W.x-10*W.y*W.y==-1 && b.x==B.x && b.y==B.y);
    for (U r : {7UL,37UL,41UL}) assert(root_gcd(Z(r),n)==1);

    struct Row { U h,floor,bits; std::vector<U> axes; };
    for (const Row& row : std::vector<Row>{
        {142065,0,1652783,{11,41}},
        {233100,2,1428004,{25,37}},
        {149184,5,1428004,{37}}
    }) {
        assert(M%row.h==0);
        const Z Q=quotient(row.h,row.floor,row.axes);
        const Z N=stripped(Q);
        assert(mpz_sizeinbase(Q.get_mpz_t(),2)==row.bits && N==Q);
        assert(root_gcd(N,n%row.h)==1);
        std::cout << row.h << ' ' << row.bits << " gcd 1\n";
    }

    const Z r=199;
    const Z P=stripped(quotient(99,0,{3,11}));
    const Z N=stripped(quotient(4059,0,{11,41}));
    assert(root_gcd(P,n%99)==r && N%r==194);
    assert(root_gcd(r*r*r,n)==r*r);
    const Pair w=phase(r,n), label=mul(w,w,r);
    assert(label.x==44 && label.y==33);
    const Pair c=power(B,99,r*r);
    assert(c.x%r==1 && c.y%r==0 && (c.x!=1 || c.y!=0));
    for (U d : {3UL,11UL}) {
        const Pair v=power(B,99/d,r);
        assert(v.x!=1 || v.y!=0);
    }
    std::cout << "PASS actual 199 controls, depths 1 and 2\n";
}
