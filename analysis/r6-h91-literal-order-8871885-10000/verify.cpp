#include <algorithm>
#include <array>
#include <cassert>
#include <gmpxx.h>
#include <utility>

using Z=mpz_class;
using R=std::array<Z,2>;
constexpr std::array<unsigned long,4> primes={17923,11,5,3};

R sub(const R& a,const R& b) { return {a[0]-b[0],a[1]-b[1]}; }
R mul(const R& a,const R& b,const Z& M=0) {
    Z p=a[0]*b[0], q=a[1]*b[1];
    R z={p-49284*q,(a[0]+a[1])*(b[0]+b[1])-p-357*q};
    if (M!=0)
        for (Z& v:z) mpz_mod(v.get_mpz_t(),v.get_mpz_t(),M.get_mpz_t());
    return z;
}
std::pair<R,R> D(unsigned long n,const R& t,const Z& M=0) {
    if (!n) return {{2,0},t};
    auto [a,b]=D(n/2,t,M);
    R y=sub(mul(a,b,M),t);
    if (n%2) return {y,sub(mul(b,b,M),{2,0})};
    return {sub(mul(a,a,M),{2,0}),y};
}
Z norm(const R& a) { return a[0]*a[0]-356*a[0]*a[1]+49284*a[1]*a[1]; }
Z gcd(const Z& a,const Z& b) {
    Z d,u,v;
    mpz_gcdext(d.get_mpz_t(),u.get_mpz_t(),v.get_mpz_t(),
               a.get_mpz_t(),b.get_mpz_t());
    assert(u*a+v*b==d);
    return d;
}
R divide(const R& a,const R& b) {
    Z N=norm(b); assert(N>0);
    R z=mul(a,{b[0]-356*b[1],-b[1]});
    for (Z& x:z) { assert(x%N==0); x/=N; }
    return z;
}
R psi(unsigned long d,const R& t) {
    for (unsigned long p:primes) if (d%p==0) {
        if (d==p) {
            auto [a,b]=D((p-1)/2,t);
            return divide(sub(b,a),sub(t,{2,0}));
        }
        return divide(psi(d/p,D(p,t).first),psi(d/p,t));
    }
    assert(false);
    return {0,0};
}
void check(bool next) {
    const Z E("41727590255994152395974896627574877627334902128267611928100312006972419171644145624342111054124697470840560847081467102869533985119617563953294681093048555220373247636426289208091293312252469726466717984530135124420184919406786112");
    const Z S("13557249243835102654962881365632741397328975010041762070714200611984906169383349094956902657776044416463154170255389980017340162916018631246658692694005310771719697159385652706447427305437608487430478111241299753405663208700172108483460174400");
    const unsigned long m=next?8871885:2957295,c=800287,g=600836544;
    assert(gcd(E,S)==g && (S/g)%m==0 && ((E/g)*c)%m==1);
    const Z x=39480499;
    const R t={0,1},t1={4*x*x-2,0},t3=D(3,t).first,Dc=D(c,t).first;
    auto F=[&](unsigned long r,const Z& N) {
        return sub(D(r,t,N).first,D(g,t1,N).first);
    };
    Z product=1;
    size_t peak=0;
    for (unsigned k=next?0:1;k<(next?8U:16U);++k) {
        unsigned long d=next?9:1;
        for (unsigned j=0;j<(next?3U:4U);++j)
            if ((k>>j)&1U) d*=primes[j];
        R a=next?psi(d/3,t3):psi(d,t);
        Z N=norm(a);
        peak=std::max(peak,mpz_sizeinbase(N.get_mpz_t(),2));
        unsigned long r=std::min(c%d,d-c%d);
        if (r!=c) {
            R delta=sub(Dc,D(r,t).first);
            assert(mul(a,divide(delta,a))==delta);
        }
        R f=F(r,N);
        Z nd=gcd(N,norm(f));
        Z h=gcd(nd,a[1]*f[0]-a[0]*f[1]);
        assert(h==(!next && d==5?5:1));
        if (d==11) assert(nd==23);
        if (d==m) assert(nd==1);
        product*=h;
    }
    assert(peak==(next?33525930:11175310) && product==(next?1:5));
    Z M=1250000;
    assert(norm(F(c,M))%M==390000);
    assert(5*M-16*Z(390000)==10000);
}
int main(int argc,char**) {
    check(false);
    if (argc>1) check(true);
}