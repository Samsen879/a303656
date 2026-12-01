#include <algorithm>
#include <array>
#include <cassert>
#include <gmpxx.h>
#include <utility>

using Z=mpz_class;
using R=std::array<Z,2>;
#include "frozen.inc"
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

#include <iostream>
std::pair<Z,Z> dscalar(unsigned long n,const Z &T,const Z &M) {
    if(!n) return {2,T};
    auto [a,b]=dscalar(n/2,T,M);
    Z x=a*b-T,Y;
    mpz_mod(x.get_mpz_t(),x.get_mpz_t(),M.get_mpz_t());
    Y=n%2?b*b-2:a*a-2;
    mpz_mod(Y.get_mpz_t(),Y.get_mpz_t(),M.get_mpz_t());
    return n%2?std::pair<Z,Z>{x,Y}:std::pair<Z,Z>{Y,x};
}
int main(){
 const Z G=gcd(E,S), B=S/G, k=E/G;
 const unsigned long old=2957295,m=14786475,c=800287,g=600836544;
 assert(G==g&&B%m==0&&k*c%m==1&&m==5*old&&k*c%old==1);
 const Z X=39480499,T1=4*X*X-2;
 const R t={0,1},t5=D(5,t).first;
 size_t maxbits=0,cyclic=0;
 Z product=1;
 for(unsigned mask=0;mask<8;++mask){
   unsigned long d=25;
   for(unsigned i=0;i<3;++i) if((mask>>i)&1) d*=std::array<unsigned long,3>{3,11,17923}[i];
   R a=psi(d/5,t5);
   Z N=norm(a);
   auto bits=mpz_sizeinbase(N.get_mpz_t(),2);
   maxbits=std::max(maxbits,bits);
   unsigned long r=std::min(c%d,d-c%d);
   Z h;
   if(gcd(a[0],a[1])==1){
     Z u,base=-a[0];assert(mpz_invert(u.get_mpz_t(),a[1].get_mpz_t(),N.get_mpz_t())>0);
     base*=u;mpz_mod(base.get_mpz_t(),base.get_mpz_t(),N.get_mpz_t());
     assert((base*base+356*base+49284)%N==0);
     Z f=dscalar(r,base,N).first-dscalar(g,T1,N).first;
     h=gcd(N,f); ++cyclic;
   }else {
     R f=sub(D(r,t,N).first,D(g,R{T1,0},N).first);
     h=gcd(gcd(N,norm(f)),a[1]*f[0]-a[0]*f[1]);
   }
   assert(h==(d==25?5:1));
   product*=h;
   std::cout<<d<<" "<<bits<<" "<<h<<std::endl;
 }
 assert(maxbits==55876549&&product==5&&cyclic>=1);
 Z M=31250000,r=norm(sub(D(c,t,M).first,D(g,R{T1,0},M).first));
 mpz_mod(r.get_mpz_t(),r.get_mpz_t(),M.get_mpz_t());
 assert(r==19140000&&-373*M+609*r==10000);
 std::cout<<"PASS 8 exact sectors and complete scalar via known smaller ideal; cyclic sectors="<<cyclic<<std::endl;
}
