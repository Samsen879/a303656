#include <gmpxx.h>
#include <cstdio>
#include <cassert>
#include <vector>
using Z=mpz_class;
Z gcd(Z a,Z b){ Z r; mpz_gcd(r.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t()); return r; }
Z powm(Z a,Z b,Z m){Z r;mpz_powm(r.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t(),m.get_mpz_t());return r;}
Z power(unsigned long a,unsigned long b){Z r;mpz_ui_pow_ui(r.get_mpz_t(),a,b);return r;}
Z normmod(Z x,Z m){Z r;mpz_mod(r.get_mpz_t(),x.get_mpz_t(),m.get_mpz_t());return r;}
int main(){
  Z Q=103*131*151, P=127*Q, G=72*P*P,D=16*Q*Q;
  Z C("20186395111860173428050"), U=696150, W("156026934144900");
  Z s=(P+1)/2,K=C-U*s,e=C/U,j=K/U,w=W/U,L=1;
  for(int v:{64,27,103,127,131,151})L=L*v/gcd(L,v);
  assert(e==1+s*w && j==1+s*(w-1));
  assert(s==Z(3)*19*239*9497 && w-1==Z(25)*8965133);
  auto prime=[](int n){for(int q=2;q*q<=n;++q)if(n%q==0)return false;return n>1;};
  for(int p:{3,5,19,239,9497,8965133,751}) assert(prime(p));
  Z x=power(3,696150),y=power(5,696150);
  auto clock=[](Z a,Z z,Z n)->Z{return gcd(a,Z(powm(z,n,a)-1));};
  Z a=clock(x-1,y,w), b=clock(y-x,x,w-1), c=clock(x+y-1,x,j-1);
  assert(c==1 && powm(x,5,b)==1 && powm(y,25854,a)==1);
  auto bits=[](Z n){return mpz_sizeinbase(n.get_mpz_t(),2);};
  assert(bits(a)==942 && bits(b)==699 && bits(x+y-1)==1616411);
  auto F=[&](Z k){Z z=2+L*k;return Z(G*D*(z*z+179*179));};
  assert(F(power(2,100))<power(2,512) && C>512);
  auto raw=[&](Z t,Z k)->Z{return gcd(t,F(k)+powm(x,e,t)+powm(y,e,t)-powm(x,j+1,t)-normmod(y,t));};
  assert(raw(a,0)==104*P && raw(b,0)==8*P);
  assert(raw(a,2741)==104*P && raw(b,2741)==8*P*751);
  auto actual=[&](Z k,Z m){
    Z z=G*m,H=powm(3,C,z)+powm(5,C,z), u=normmod(F(k)+H-powm(3,K+U,z)-powm(5,U,z),z), v=normmod(F(k)+H-powm(3,K,z)-powm(5,U+W,z),z);
    assert(u%G==0 && v%G==0);return std::vector<Z>{u/G,v/G};
  };
  assert((actual(0,751)==std::vector<Z>{334,334}));
  assert((actual(2741,751*751)==std::vector<Z>{685*751,384*751}));
  assert(normmod(x,751)==80 && normmod(y,751)==80 && powm(80,5,751)==1);
  gmp_printf("%Zd %Zd %Zd %Zd %Zd\n",raw(a,0).get_mpz_t(),raw(b,0).get_mpz_t(),c.get_mpz_t(),raw(a,2741).get_mpz_t(),raw(b,2741).get_mpz_t());
}
