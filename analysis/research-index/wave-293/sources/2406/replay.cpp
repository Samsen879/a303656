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
  const unsigned long g=600836544; const Z b=S/g,t1=4*Z(39480499)*39480499-2;
  const Z E2=E+8*(S/41);
  assert(gcd(E,S)==g&&gcd(E2,S)==g&&(E2-E)%(S/41)==0&&b%533==0);
  for(unsigned long m:{13UL,41UL}){
    const R T={0,1};
    const R fp=sub(D(m,T).first,{2,0}); const Z M=norm(fp);
    for(auto E0:{E,E2}){
      Z e=reduce(E0/g,Z(m)),c;const Z mm=m;
      assert(mpz_invert(c.get_mpz_t(),e.get_mpz_t(),mm.get_mpz_t()));
      R v=sub(D(c.get_ui(),T,M).first,{bigD(Z(g),t1,M),0});
      std::array<R,4> mat={fp,mul(T,fp),v,mul(T,v)};
      auto det=[](const R&a,const R&b){return Z(a[0]*b[1]-a[1]*b[0]);};
      Z index=0;for(unsigned k=0;k<4;++k)for(unsigned j=0;j<k;++j)index=gcd(index,det(mat[k],mat[j]));
      assert(index>0);
      for(auto r:mat)assert(det(r,{2000,0})%index==0);
      std::cout<<"scalar2000 "<<m<<" "<<(E0==E?"native":"other")<<" "<<index<<" PASS"<<std::endl;
    }
  }
  Z p=44773,m=533,T=25147;
  assert(reduce(F(T),p)==0 && bigD(m,T,p)==2 && bigD(m/13,T,p)!=2 && bigD(m/41,T,p)!=2);
  Z c,e=reduce(E2/g,m);
  assert(mpz_invert(c.get_mpz_t(),e.get_mpz_t(),m.get_mpz_t()));
  assert(bigD(c,T,p)==bigD(Z(g),t1,p));
  Z u=p*p;
  assert(reduce(F(bigD(E2,t1,u)),u)==reduce(10000*23391*p,u));
  assert(reduce(F(bigD(E,t1,p)),p)==3688);
  std::cout<<"PASS changed origin obstructs lcm 533 and full B"<<std::endl;
}
