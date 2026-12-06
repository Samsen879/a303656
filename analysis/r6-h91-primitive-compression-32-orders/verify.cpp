#include <algorithm>
#include <iostream>
#include <array>
#include <cassert>
#include <gmpxx.h>
#include <utility>

using Z = mpz_class;
using R = std::array<Z,2>;
#include "frozen.inc"

R sub(const R& a,const R& b) { return {a[0]-b[0],a[1]-b[1]}; }
R mul(const R& a,const R& b,const Z& M=0) {
    Z p=a[0]*b[0], q=a[1]*b[1];
    R r={p-49284*q,(a[0]+a[1])*(b[0]+b[1])-p-357*q};
    if (M!=0)
        for (Z& x:r) mpz_mod(x.get_mpz_t(),x.get_mpz_t(),M.get_mpz_t());
    return r;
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
    Z d; mpz_gcd(d.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t()); return d;
}
R divide(const R& a,const R& b) {
    Z N=norm(b); assert(N>0);
    R z=mul(a,{b[0]-356*b[1],-b[1]});
    for (Z& x:z) { assert(x%N==0); x/=N; }
    return z;
}
R half(unsigned long m,const R& t) {
    auto [a,b]=D((m-1)/2,t);
    return divide(sub(b,a),sub(t,{2,0}));
}
R small(unsigned long q,const R& t) {
    if (q==5 || q==11) return half(q,t);
    if (q==25) return half(5,D(5,t).first);
    assert(q==55 || q==275);
    unsigned long j=q/11;
    return divide(half(11,D(j,t).first),half(11,D(j/5,t).first));
}
int main(int argc,char**) {
    const unsigned long c=800287,g=600836544,p=17923;
    const Z G=gcd(E,S),B=S/G,k=E/G;
    assert(G==g && B%4032675==0 && B%4928825==0 && k*c%4032675==1 && k*c%4928825==1);
    assert(B%2475==0 && B%1774377==0 && k*862%2475==1 && k*c%1774377==1);
    const Z x=39480499;
    const R t={0,1}, t1={4*x*x-2,0};
    auto F=[&](unsigned long r,const Z& N) {
        return sub(D(r,t,N).first,D(g,t1,N).first);
    };
    auto det=[](const R& a,const R& b)->Z {
        return a[1]*b[0]-a[0]*b[1];
    };
    if (argc==1) {
        R l=half(4032675,t);
        Z N=norm(l);
        assert(mpz_sizeinbase(N.get_mpz_t(),2)==31432305);
        R f=F(c,N);
        Z d=gcd(N,norm(f));
        assert(d==625 && gcd(d,det(l,f))==25);
    } else if (argc==2) {
        R tp=D(p,t).first;
        Z product=1; size_t peak=0;
        for (unsigned long d:{5UL,11UL,25UL,55UL,275UL,p,5*p,11*p,25*p,55*p,275*p}) {
            R a=d==p ? half(p,t) : d%p ? small(d,t) :
                divide(small(d/p,tp),small(d/p,t));
            Z N=norm(a);
            peak=std::max(peak,mpz_sizeinbase(N.get_mpz_t(),2));
            unsigned long r=c%d;
            if (r>d-r) r=d-r;
            R f=F(r,N);
            Z h=gcd(gcd(N,norm(f)),det(a,f));
            assert(h==((d==5 || d==25) ? 5 : 1));
            product*=h;
        }
        assert(peak==27938275 && product==25);
    } else {
        for (auto [m,r,want] : {std::array<unsigned long,3>{2475,862,10000}, {1774377,800287,2000}}) {
            R l=half(m,t);
            Z N=norm(l);
            R f=F(r,N);
            Z h=gcd(gcd(N,norm(f)),det(l,f));
            Z v=50000*h*h;
            Z z=gcd(v,norm(F(r,v)));
            if (z!=want) {
                std::cout << "norm-only lift " << z << ", recomputing true lattice" << std::endl;
                R f1=mul({-2,1},mul(l,l));
                R f2=F(r,norm(f1));
                std::array<R,4> cols={f1,mul(t,f1),f2,mul(t,f2)};
                Z idx=0, proj=0;
                for (size_t i=0;i<cols.size();++i) {
                    proj=gcd(proj,cols[i][1]);
                    for (size_t j=0;j<i;++j) idx=gcd(idx,det(cols[i],cols[j]));
                }
                assert(proj>0&&idx%proj==0);
                z=idx/proj;
                assert(z==want);
            }
            std::cout << m << " scalar " << z << std::endl;
        }
        return 0;
    }
    Z M=31250000;
    assert(norm(F(c,M))%M==19140000);
    assert(-373*M+609*Z(19140000)==10000);
    std::cout << "PASS primitive scalar multiplication and final witness 10000" << std::endl;
}
