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

#include <sys/resource.h>

int main() {
    const rlim_t cap=64ULL*1024*1024;
    const struct rlimit lim{cap,cap};
    if (setrlimit(RLIMIT_AS,&lim)!=0) return 2;

    const Pair E{19,6};
    const Pair b=power(E,5);
    assert(b.x==B.x && b.y==B.y && E.x*E.x-10*E.y*E.y==1);
    auto gcd=[](const Z& a,const Z& b) {
        Z g;
        mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
        return g;
    };
    auto one=[](const Pair& z) { return z.x==1 && z.y==0; };

    const Z top=power(E,471158).x*power(E,2).x;
    const Z bot=power(E,12734).x*power(E,74).x;
    const Z top0=power(E,1592).x, bot0=power(E,8).x;
    assert(top%bot==0 && top0%bot0==0);
    assert(mpz_sizeinbase(top.get_mpz_t(),2)<=3000000);
    const Z A=top/bot, C=top0/bot0, Q=A*C;
    assert(gcd(A,C)==1);
    assert(mpz_sizeinbase(A.get_mpz_t(),2)==2404940);
    assert(mpz_sizeinbase(Q.get_mpz_t(),2)==2413251);

    const Z H("1500167072"), p=6367;
    assert(M%H==0 && H%1884632==0 && H%6368==0);
    const Z g=root_gcd(Q,n%H);
    assert(gcd(A,g)==1 && gcd(C,g)==p);
    assert(one(power(E,6368,p)) && one(power(B,6368,p)));
    for (U q:{2UL,199UL}) assert(!one(power(B,6368/q,p)));
    assert(!one(power(B,6368,p*p)) && root_gcd(p*p*p,n)==p*p);
    const Pair w=phase(p,n), label=mul(w,w,p);
    assert(label.x==5735 && label.y==4991);

    assert(one(power(E,20,59)) && !one(power(E,4,59)) &&
           !one(power(E,10,59)));
    assert(one(power(B,4,59)) && !one(power(B,2,59)) && 38%59!=0);
    std::cout << "PASS fifth-power projection and both native controls\n";
}
