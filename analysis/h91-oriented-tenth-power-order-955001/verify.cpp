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

    const Pair W{3,1}, E{19,6};
    const Pair w10=power(W,10);
    assert(w10.x==B.x && w10.y==B.y);
    auto mod=[](const Z& x,const Z& N) {
        Z r;
        mpz_mod(r.get_mpz_t(),x.get_mpz_t(),N.get_mpz_t());
        return r;
    };
    auto inv=[](const Z& x,const Z& N) {
        Z r;
        assert(mpz_invert(r.get_mpz_t(),x.get_mpz_t(),N.get_mpz_t()));
        return r;
    };
    auto pw=[](const Z& x,const Z& e,const Z& N) {
        Z r;
        mpz_powm(r.get_mpz_t(),x.get_mpz_t(),e.get_mpz_t(),N.get_mpz_t());
        return r;
    };
    auto gcd=[](const Z& x,const Z& y) {
        Z r;
        mpz_gcd(r.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t());
        return r;
    };
    auto one=[](const Pair& a) { return a.x==1 && a.y==0; };

    auto cell=[&](U m,U a,U b,U d) -> std::pair<Z,Z> {
        Z top=power(W,m).x*power(W,d).x;
        Z bot=power(W,a).x*power(W,b).x;
        assert(top%bot==0);
        const Z N=top/bot;
        assert(gcd(N,Z(2*5*31)*m)==1);
        auto diff=[&](U k) {
            const Pair z=power(W,k,N);
            return Pair{mod(z.x-1,N),z.y};
        };
        const Pair v=mul(diff(a),diff(b),N);
        const Z q=inv(v.x*v.x-10*v.y*v.y,N);
        const Pair g=mul(mul(diff(m),diff(d),N),
                         {mod(q*v.x,N),mod(-q*v.y,N)},N);
        assert(mod(g.x*g.x-10*g.y*g.y,N)==0);
        const Z s=mod(-g.x*inv(g.y,N),N);
        assert(mod(s*s-10,N)==0 && pw(3+s,m,N)==1);
        return {N,s};
    };
    auto value=[&](const Z& s,const Z& N,const Z& index) {
        const Z a=mod((7969+2520*s)*inv(31,N),N);
        const Z b=mod(B.x+B.y*s,N);
        const Z w=mod(pw(a,j,N)*pw(b,index,N),N);
        const Z z=mod(w*w,N);
        Z f=1;
        for (U c:{356UL,49286UL,356UL,1UL}) f=mod(f*z+c,N);
        return f;
    };

    const auto [N,s]=cell(955001,199,4799,1);
    const auto [C,t]=cell(99,33,9,3);
    const Z Q=N*C,H("94545099"),p=199;
    assert(M%H==0 && gcd(N,C)==1);
    assert(mpz_sizeinbase(N.get_mpz_t(),2)==2492301);
    assert(mpz_sizeinbase(Q.get_mpz_t(),2)==2492459);
    const Z u=s+N*mod((t-s)*inv(N,C),C), g=gcd(Q,value(u,Q,n%H));
    assert(g==199 && gcd(N,g)==1 && gcd(C,g)==199 && t%199==127);

    const Z p3=p*p*p;
    Z lift=127;
    for (int i=0;i<2;++i)
        lift=mod(lift-(lift*lift-10)*inv(2*lift,p3),p3);
    assert(mod(lift*lift-10,p3)==0 && gcd(p3,value(lift,p3,n))==p*p);
    assert(one(power(B,99,p)) && !one(power(B,99,p*p)));
    assert(!one(power(B,33,p)) && !one(power(B,9,p)));

    assert(pw(697,495,991)==1 && value(694,991,n)==282);
    for (U q:{3UL,5UL,11UL}) assert(pw(697,495/q,991)!=1);
    assert(one(power(B,99,991)) && !one(power(B,33,991)) &&
           !one(power(B,9,991)));
    assert(one(power(E,20,59)) && !one(power(E,4,59)) &&
           !one(power(E,10,59)));
    assert(one(power(B,4,59)) && !one(power(B,2,59)));
    std::cout << "PASS oriented tenth-power descent and native controls\n";
}
