// Here: bash code/cellfar.sh 30
#include <cstdint>
#include <iostream>
#include <algorithm>
#include <vector>
#include <gmpxx.h>
#include <ctime>
#include <stdexcept>
using namespace std;
using V=__uint128_t;
using I=uint64_t;
static constexpr V S=V(1)<<88;
static mpz_class out(V x){return (mpz_class(I(x>>64))<<64)+I(x);}
static void guard(bool b){if(!b)throw logic_error("range");}
static V up(V x,I m){return x/m+bool(x%m);}
int main(int argc,char**argv){
  guard(argc==2);
  int k=stoi(argv[1]);guard(20<=k&&k<=32);
  // Exact sieve in pieces of size 2^19. Products carry across pieces.
  constexpr I B=1<<19;
  vector<I> primes;
  vector<bool> is(65536,true);
  for(I i=3;i<is.size();i+=2)if(is[i]){
    primes.push_back(i);
    for(I v=i*i;v<is.size();v+=2*i)is[v]=false;
  }
  guard(primes.size()==6541);
  V h=S,l=S;
  for(int j=16;j<k;j++){
    V x=0,y=0,x0=0,y0=0;I count=0;
    for(I b=I(1)<<j;b<(I(2)<<j);b+=B){
      I n=min(b+B,I(2)<<j);
      vector<unsigned char> sieve((n-b)/2,1);
      for(I p:primes){
        if(p*p>=n)break;
        I w=max(p*p,((b+p-1)/p)*p);
        if(!(w&1))w+=p;
        for(I v=w;v<n;v+=2*p)sieve[(v-b)>>1]=0;
      }
      for(I p=b+1;p<n;p+=2)if(sieve[(p-b)>>1]){
        guard(S<=l&&l<=h&&h<32*S);
        I r=p*p;
        count++;
        x+=up(S,r);y+=up(h-S,r);
        x0+=S/r;y0+=(l-S)/r;
        h+=up(h*(2*p-2),r);l+=l*(2*p-2)/r;
      }
    }
    guard(h<32*S&&y0<=y&&x0<=x&&x<S&&y<S);
    cout<<j<<" "<<count<<" "<<out(x0)<<" "<<out(x)<<" "<<out(y0)<<" "<<out(y)<<" "<<out(l)<<" "<<out(h)<<"\n";
  }
  cerr<<"CPU "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
