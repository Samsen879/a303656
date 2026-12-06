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
#include <vector>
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
std::set<unsigned long> small,pp,old,orders;
void putdiv(std::set<unsigned long>&v,unsigned long n){for(unsigned long j=1;j*j<=n;++j)if(n%j==0){v.insert(j);v.insert(n/j);}}
int main(){
  const unsigned long g=600836544; const Z b=S/g,t1=4*Z(39480499)*39480499-2;
  assert(gcd(E,S)==g && S%g==0 && gcd(E/g,b)==1);
  Z rem=b, product=1; std::vector<unsigned long> pf;
  for(unsigned long p=2;rem>1;++p){
    if(rem%p!=0)continue;
    for(unsigned long j=2;j*j<=p;++j)assert(p%j!=0);
    pf.push_back(p);
    unsigned e=0;unsigned long pe=1;
    while(rem%p==0){rem/=p;++e;pe*=p;product*=p;pp.insert(pe);}
    assert(e==((p==3||p==5)?2:1));
  }
  assert(product==b && pf.size()==93 && pp.size()==95 && pf.back()==17923);
  for(unsigned long d=2;d<=10000;++d)if(b%d==0)small.insert(d);
  assert(small.size()==1321);
  putdiv(old,44359425);putdiv(old,5824975);assert(old.size()==42);
  orders=old;
  orders.insert(small.begin(),small.end());
  orders.insert(pp.begin(),pp.end());
  assert(orders.size()==1343);
  std::set<unsigned long> fresh=small; fresh.insert(pp.begin(),pp.end());
  unsigned ps0=0,ps1=0,ss0=0,ss1=0;
  for(unsigned long d:fresh){
    auto [x,y]=D((d-1)/2,R{0,1});
    Z N=norm(sub(y,x));assert(N>0);
    while(N%2==0)N/=2;while(N%5==0)N/=5;
    Z a=gcd(N,bigD(Z(d)*g,t1,N)-2), ax=a;
    assert(gcd(a,F(bigD(E,t1,a)))==1);
    for(auto p:pf)if(d%p==0 && ax>1){
      Z earlier=bigD(Z(d/p)*g,t1,a)-2;
      for(Z q=gcd(ax,earlier);q>1;q=gcd(ax,earlier))ax/=q;
    }
    if(pp.count(d)){ps0+=(a>1);ps1+=(ax>1);}
    if(small.count(d)){ss0+=(a>1);ss1+=(ax>1);}
    if(d==533){
      assert(a==Z(181)*44773 && ax==44773);
      assert(reduce(F(bigD(E,t1,44773)),44773)==3688);
    }
    if(d==61)assert(ax%487==0);
    std::cout<<d<<" "<<a<<" "<<ax<<" PASS"<<std::endl;
  }
  assert(ps0==27 && ps1==22 && ss0==1029 && ss1==116);
  auto counter=[&](unsigned long d,unsigned long shift,const Z&p,unsigned long w){
    Z ep=E+shift*(S/d), m=p*p;
    assert(gcd(ep,S)==g && (E-ep)%g==0);
    assert(reduce(F(bigD(ep,t1,m)),m)==reduce(10000*w*p,m));
    assert(w%p!=0 && reduce(F(bigD(E,t1,p)),p)!=0);
  };
  counter(533,104,44773,23391);counter(61,28,487,113);
  std::cout<<"PASS 93 prime factors, 95 prime powers, 1321 nontrivial short divisors, 1343 union"<<std::endl;
}
