// Here: g++ -std=c++17 -O3 code/linemass.cpp -o .work/linemass && .work/linemass
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <numeric>
using U=std::uint64_t;
using W=__uint128_t;
using namespace std;
constexpr int P=255255,N=8192,K=64;
constexpr int primes[]={3,5,7,11,13,17};
constexpr U Q=1000000000;
struct Counts{int high=0;U sum=0,sq=0;
   void add(int t){high=max(high,t);sum+=t;sq+=U(t)*t;}
};
Counts cnt[3][K][N+1];
U outer[3][K],nt[K];
int flags[P][3];
U up(W a,W b){W t=(a+b-1)/b;assert(t<=Q);return t;}
int main(){
  for(int i=0;i<P;++i){
    int p=2*i+1;if(gcd(p,P)>1)continue;
    int a=p%3==1,b=p%5==2||p%5==3;
    flags[i][0]=a;flags[i][1]=b;flags[i][2]=a^b;
  }
  for(int d=0;d<P;++d){
    int mask=0,s=1,h=1,w=1,v=1;
    for(int k=0;k<6;k++){
      int l=primes[k];
      if(d%l==0)mask|=1<<k;
      else if(l<7)s*=l;
      else{h*=l-1;w*=l;v*=2;}
    }
    nt[mask]++;
    int a[3]={};
    for(int n=1;n<=s;n++){
      int p=2*(2*n-1)*d+1;
      if(gcd(p,15)>1)continue;
      int i=p%3==1,j=p%5==2||p%5==3;
      a[0]+=i;a[1]+=j;a[2]+=i^j;
    }
    for(int z=0;z<3;++z){
      W num=W(a[z])*(N*h+v*w*s);
      W den=N*w*s;
      outer[z][mask]=max(outer[z][mask],up(Q*min(num,den),den));
    }
    int i=d,m=2*d%P; int b[3]={};
    for(int n=1;n<=N;n++){
      for(int z=0;z<3;z++){
        b[z]+=flags[i][z];
        cnt[z][mask][n].add(b[z]);
      }
      i+=m;if(i>=P)i-=P;
    }
  }
  printf("mask mass parity tail y high mean square (ceil x1e9)\n");
  for(int m=0;m<K;m++)for(int z=0;z<3;z++){
    int sig=1;
    for(int k=0;k<6;k++)if(!(m>>k&1))sig*=primes[k]-1;
    assert(nt[m]==U(sig));
    for(int y=4;y<=14;y++){
      U h=outer[z][m],s=h,t=up(W(h)*h,Q);
      for(int n=1;n<=N;n++){
        auto r=cnt[z][m][n];
        W q=max((1<<y)+1,2*n);
        h=max(h,up(2*Q*r.high,q));
        s=max(s,up(2*Q*r.sum,q*sig));
        t=max(t,up(W(4)*Q*r.sq,q*q*sig));
      }
      assert(s<=h&&t<=up(W(h)*h,Q));
      printf("%d %d %d %lu %d %lu %lu %lu\n",m,sig,z,outer[z][m],y,h,s,t);
    }
  }
}
