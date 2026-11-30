#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using u64=std::uint64_t; using u128=__uint128_t;
constexpr unsigned MAX=100000000;
u64 mul(u64 a,u64 b,u64 m){return u128(a)*b%m;}
u64 pw(u64 a,u64 b,u64 m){u64 r=1;for(;b;b>>=1,a=mul(a,a,m))if(b&1)r=mul(r,a,m);return r;}
struct V{u64 a,b;};
V mm(V a,V b,u64 m){return {(u128(a.a)*b.a+u128(10)*a.b*b.b)%m,(u128(a.a)*b.b+u128(a.b)*b.a)%m};}
V pp(V a,u64 n,u64 m){V b{1,0};for(;n;n>>=1,a=mm(a,a,m))if(n&1)b=mm(b,a,m);return b;}
u64 lucas(u64 n,u64 m){
  u64 a=0,b=1; for(u64 bit=1ull<<(63-__builtin_clzll(n));bit;bit>>=1){
    u64 c=mul(a,(2*b+m-mul(38,a,m))%m,m),d=(mul(b,b,m)+m-mul(a,a,m))%m;
    if(n&bit){a=d;b=(mul(38,d,m)+m-c)%m;}else{a=c;b=d;}
  }return a;
}
int main(){
  std::vector<bool> sieve(MAX/2+1);
  for(u64 p=3;p*p<=MAX;p+=2)if(!sieve[p/2])
    for(u64 i=p*p;i<=MAX;i+=2*p)sieve[i/2]=true;
  std::array<unsigned,10> interval{};std::vector<unsigned> hits;
  for(u64 p=7;p<=MAX;p+=4){
    if(sieve[p/2]||p==31||p==43||pw(31,(p-1)/2,p)!=1)continue;
    ++interval[(p-1)/10000000];
    u64 f=pw(10,(p-1)/2,p);assert(f==1||f==p-1);
    const u64 B=f==1?p-1:p+1,m=p*p;
    V x=pp({19,6},B,m);
    assert(x.a%p==1&&x.b%p==0);
    const auto z=lucas(B,m);
    assert(mul(6,z,m)==x.b);
    assert((x.a==1&&x.b==0)==(z==0));
    if(z==0)hits.push_back(p);
  }
  assert((interval==std::array<unsigned,10>{166256,151332,146726,143927,142004,140403,139064,137690,136904,136163}));
  assert(hits==std::vector<unsigned>{643});
  unsigned n=0;for(auto c:interval){n+=c;std::cout<<c<<" ";}std::cout<<"total "<<n<<" only "<<hits[0]<<"\n";
}
