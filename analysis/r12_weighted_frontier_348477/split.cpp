#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
int mul(int a,int b,int m){return (long long)a*b%m;}
int pw(int b,int e,int m){
 int a=1;
 for(;e;e>>=1,b=mul(b,b,m))if(e&1)a=mul(a,b,m);
 return a;
}
int main(){
 int p,a,b;
 while(cin>>p>>a>>b){
  int m=p*p, u=a&-a,v=b&-b,A=a/u,B=b/v,g=gcd(A,9);
  int G=pw(5,18,m);
  vector<vector<int>> X(A,vector<int>(u)),Y(B,vector<int>(v));
  for(int x=0;x<A;x++)for(int k=0;k<u;k++)X[x][k]=pw(9,u*x+A*k,m);
  for(int y=0;y<B;y++)for(int k=0;k<v;k++)Y[y][k]=pw(G,v*y+B*k,m);
  for(int c=0;c<2;c++)for(int d=0;d<18;d++){
   vector<int> S(g*m),stamp(m,-1);
   int xfac=pw(3,c,m), yfac=pw(5,d,m),t=0;
   auto Z=Y;
   for(auto& vs:Z)for(int& w:vs)w=mul(w,yfac,m);
   for(int x=0;x<A;x++){
    int off=(u*x%g)*m;
    auto U=X[x];
    for(int& r:U)r=mul(r,xfac,m);
    for(int y=0;y<B;y++,t++)for(int r:U)for(int w:Z[y]){
       int j=r+w;if(j>=m)j-=m;
       if(stamp[j]!=t){stamp[j]=t;S[off+j]++;}
    }
   }
   cout<<p<<' '<<c<<' '<<d<<' '<<g;
   for(int k=0;k<g;k++)for(int i=0;i<m;i++)cout<<' '<<S[k*m+i];
   cout<<'\n';
  }
 }
}
