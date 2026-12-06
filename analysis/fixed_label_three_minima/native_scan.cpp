#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
using u64=std::uint64_t;
u64 pm(u64 a,u64 e,u64 m){
  if(m==1)return 0;
  u64 r=1;
  while(e){if(e&1)r=(__uint128_t)r*a%m;a=(__uint128_t)a*a%m;e>>=1;}
  return r;
}
u64 dm(u64 m){return (2*(__uint128_t)pm(3,108254,m)+4*(__uint128_t)pm(5,202023,m))%m;}
u64 root(u64 n){u64 r=std::sqrt((long double)n);while((__uint128_t)r*r>n)--r;while((__uint128_t)(r+1)*(r+1)<=n)++r;return r;}
int main(){
  const u64 M=9ULL<<43,a=(M-dm(M))%M;
  int fy=-1,fg=-1,fz=-1;
  for(int j=0;j<=8;++j){
    const u64 n=a+j*M;
    u64 u=1,v=root(n-1);if(!(v&1))--v;
    u64 uu=1,vv=v*v;
    std::set<u64> contents;
    bool ordinary=false,actual=false,primitive=false;
    while(u<=v){
      u64 sum=uu+vv;
      if(sum>n){vv-=4*v-4;v-=2;continue;}
      if(sum==n){
        u64 g=std::gcd(u,v);contents.insert(g);ordinary=true;
        if(dm(g)==0)actual=true;
        if(g==1)primitive=true;
      }
      uu+=4*u+4;u+=2;
    }
    if(ordinary&&fy<0)fy=j;
    if(actual&&fg<0)fg=j;
    if(primitive&&fz<0)fz=j;
    std::cout<<"j="<<j<<" n="<<n<<" contents=";
    for(auto g:contents)std::cout<<g<<",";
    std::cout<<" ordinary="<<ordinary<<" actual="<<actual<<" primitive="<<primitive<<"\n";
  }
  std::cout<<"first ranks="<<fy<<","<<fg<<","<<fz<<"\n";
  return (fy==6&&fg==7&&fz==8)?0:1;
}
