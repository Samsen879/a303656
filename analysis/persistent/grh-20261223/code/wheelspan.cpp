// Here: g++ -O3 -Wall -Wextra -std=c++17 code/wheelspan.cpp -o .work/wheelspan && .work/wheelspan | cmp - code/receipts/wheelspan.txt
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
int main() {
  using i64 = std::int64_t;
  constexpr i64 N = 1<<18;
  constexpr i64 primes[8] = {7,11,13,17,19,23,29,31};
  i64 m=1,f=1;
  std::array<unsigned char,N> skip;
  std::cout << "last period phi low high at_low at_high\n";
  std::cout << "5 1 1 0 0 0 0\n";
  for (int i=0;i<8;i++) {
    m*=primes[i];f*=primes[i]-1;
    assert(m<(1LL<<33));
    i64 s=0,h=0,l=0,a=0,b=0;
    for (i64 start=1;start<=m;start+=N) {
      i64 n=std::min(m-start+1,N);
      std::fill(skip.begin(),skip.begin()+n,0);
      for (int j=0;j<=i;j++) {
        i64 p=primes[j];
        for (i64 k=(p-start%p)%p;k<n;k+=p) skip[k]=1;
      }
      assert(s>-(1LL<<60) && s<(1LL<<60));
      for (i64 k=0;k<n;k++) {
        s+=(1-skip[k])*m-f;
        if(s>h) { h=s; b=start+k; }
        if(s<l) { l=s; a=start+k; }
      }
    }
    assert(!s && l<=0 && h>=0);
    std::cout << primes[i]<<' '<<m<<' '<<f<<' '<<l<<' '<<h<<' '<<a<<' '<<b<<std::endl;
  }
}
