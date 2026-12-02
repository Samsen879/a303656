// g++ -O3 -std=c++17 verify.cpp -lgmpxx -lgmp -o verify && ./verify
#include <cassert>
#include <iostream>
#include <gmpxx.h>
#include <sys/resource.h>

using Z=mpz_class;
struct Pair { Z a,b; };

Pair mul(const Pair& x,const Pair& y) {
    return {x.a*y.a+10*x.b*y.b,x.a*y.b+x.b*y.a};
}
Pair wpower(unsigned long k) {
    Pair a{3,1},w{1,0};
    while (k) {
        if (k&1) w=mul(w,a);
        k/=2;
        if (k) a=mul(a,a);
    }
    return w;
}
Z mod(const Z& a,const Z& N) {
    Z r;
    mpz_mod(r.get_mpz_t(),a.get_mpz_t(),N.get_mpz_t());
    return r;
}
Z power(const Z& a,const Z& e,const Z& N) {
    Z r;
    mpz_powm(r.get_mpz_t(),a.get_mpz_t(),e.get_mpz_t(),N.get_mpz_t());
    return r;
}
Z gcd(const Z& a,const Z& b) {
    Z r;
    mpz_gcd(r.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());
    return r;
}
Z inverse(const Z& a,const Z& N) {
    Z r;
    assert(mpz_invert(r.get_mpz_t(),a.get_mpz_t(),N.get_mpz_t()));
    return r;
}
int main() {
    const rlim_t bytes=64ULL*1024*1024;
    const struct rlimit limit{bytes,bytes};
    if (setrlimit(RLIMIT_AS,&limit)!=0) return 2;
    const Z j("136817663614266234600099"), n("14859089425478202632110960");
    const Z M("398053948983179311191600000"), m=955001;
    assert(M%m==0);
    auto value=[&](const Z& s,const Z& N,const Z& index) {
        const Z w=mod(power((7969+2520*s)*inverse(31,N),j,N)*
                      power(39480499+12484830*s,index,N),N);
        const Z z=mod(w*w,N);
        Z f=1;
        for (unsigned long a:{356UL,49286UL,356UL,1UL}) f=mod(f*z+a,N);
        return f;
    };

    const Pair w=wpower(955001);
    const Z c=2*w.a,c2=c*c,Q=c2*(c2+5)+5;
    assert(mpz_sizeinbase(Q.get_mpz_t(),2)==10021642 && gcd(Q,31)==1);
    const Z s=mod(-20*w.b*(c2+2),Q), t=mod(w.a+w.b*s,Q);
    assert(mod(s*s-10,Q)==0 && power(t,5,Q)==1 && gcd(t-1,Q)==1);
    assert(gcd(Q,value(s,Q,n%m))==1);

    const Pair u=wpower(99);
    const Z d=2*u.a,d2=d*d;
    assert(mod(d2*(d2+5)+5,991)==0 && mod(d2*(d2+5)+5,199)==5);
    assert(mod(-20*u.b*(d2+2),991)==694 && value(694,991,n)==282);
    assert(power(697,495,991)==1);
    for (unsigned long a:{3UL,5UL,11UL}) assert(power(697,495/a,991)!=1);

    const Z p=199,p3=p*p*p;
    Z x=127;
    for (int i=0;i<2;++i) x=mod(x-(x*x-10)*inverse(2*x,p3),p3);
    assert(mod(x*x-10,p3)==0 && gcd(p3,value(x,p3,n))==p*p);
    const Z b=39480499+12484830*x;
    assert(power(b,99,p)==1 && power(b,99,p*p)!=1);
    assert(power(b,33,p)!=1 && power(b,9,p)!=1);
    std::cout << "PASS complement gcd and literal controls\n";
}
