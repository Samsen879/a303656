#include <algorithm>
#include <array>
#include <cassert>
#include <gmpxx.h>
#include <utility>

using Z=mpz_class;
using R=std::array<Z,2>;
#include "frozen.inc"
constexpr std::array<unsigned long,5> primes={17923,13,11,5,3};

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
        if ((d/p)%p==0) return psi(d/p,D(p,t).first);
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

#include <set>
Z reduce(Z v,const Z &m) { Z w; mpz_mod(w.get_mpz_t(),v.get_mpz_t(),m.get_mpz_t()); return w; }
Z F(const Z&t){ return t*t+356*t+49284; }
Z bigD(const Z& e,const Z& t,const Z& n){
    Z v=0, u=2, z=reduce(t,n);
    for(size_t j=mpz_sizeinbase(e.get_mpz_t(),2);j-->0;) {
        v=reduce(u*z-t,n);
        if(mpz_tstbit(e.get_mpz_t(),j)){u=v;z=reduce(z*z-2,n);}
        else {u=reduce(u*u-2,n); z=v;}
    }
    return u;
}
int main(){
  const unsigned long g=600836544,m=5824975,m0=44359425;
  const Z b=S/g,t1=4*Z(39480499)*39480499-2;
  assert(gcd(E,S)==g && S%g==0 && b%m==0 && b%m0==0);
  assert((E/g)%13==12 && (b/13)%13==1);
  Z e2=E+6*(S/13);
  assert(gcd(e2,S)==g && (e2/g)%13==5);
  const Z p=181,p2=p*p;
  assert(bigD(Z(g),t1,p)==117 && bigD(Z(13*g),t1,p)==2);
  assert(bigD(E,t1,p)==117 && reduce(F(bigD(E,t1,p)),p)==7);
  assert(reduce(F(bigD(e2,t1,p2)),p2)==reduce(10000*176*p,p2));
  int bit[]={94,375,1871,1676297,6705186,33525930}; unsigned i=0;
  for(const unsigned long d:{13UL,65UL,325UL,232999UL,1164995UL,5824975UL}){
    Z N=norm(psi(d,R{0,1})); assert(N>0);
    while(N%2==0)N/=2; while(N%5==0)N/=5;
    assert(mpz_sizeinbase(N.get_mpz_t(),2)==static_cast<unsigned>(bit[i++]));
    Z A=gcd(N,bigD(Z(d)*g,t1,N)-2);
    Z c=gcd(A,F(bigD(E,t1,A)));
    assert(A==(d==13?181:1) && c==1);
    std::cout<<d<<" "<<mpz_sizeinbase(N.get_mpz_t(),2)<<" "<<A<<" "<<c<<std::endl;
  }
  std::set<unsigned long> orders;
  for(auto u:{m,m0})for(unsigned long j=1;j*j<=u;++j)if(u%j==0){orders.insert(j);orders.insert(u/j);}
  assert(orders.size()==42);
  std::cout<<"PASS 42 union labels, original and changed-origin controls"<<std::endl;
}
