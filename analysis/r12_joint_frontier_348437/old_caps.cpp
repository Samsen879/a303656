#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using i64=long long;
int mul(int a,int b,int p){return i64(a)*b%p;}
int powm(int a,int b,int p){int v=1;for(;b;b>>=1,a=mul(a,a,p))if(b&1)v=mul(v,a,p);return v;}
int root(int n){if(n<0)return 0;int h=sqrt(n);while((h+1)*(h+1)<=n)h++;while(h*h>n)h--;return h;}
int cap(int k){return (1+root(1+4*k))/2;}
int main(){
 int p,q,a,b;
 vector<int> K(5000001),active;
 while(cin>>p>>q>>a>>b){
  int g=powm(9,a/q,p), L=lcm(a,b);
  vector<int>D;
  for(int x=g;x!=1;x=mul(x,g,p))D.push_back(powm(x-1,q,p));
  assert(D.size()==q-1);sort(D.begin(),D.end());
  vector<pair<int,int>>d;
  for(auto z:D){if(d.empty()||d.back().first!=z)d.push_back({z,0});++d.back().second;}
  active.clear();
  for(auto [z,h]:d){
   int iz=powm(z,p-2,p);
   for(auto [w,k]:d){int r=mul(w,iz,p);if(!K[r])active.push_back(r);K[r]+=h*k;}
  }
  vector<pair<int,int>>m;
  int maxd=0;for(auto [z,h]:d)maxd=max(maxd,h);
  int O=1+root(K[1]-q+1), E=1+root(K[1]-q+2);
  if(O%2==0)--O;if(E%2)--E;
  int S=max({1,O,E});
  for(int r:active)if(r!=1&&r!=p-1)m.push_back({cap(K[r]),powm(r,L/q,p)});
  sort(m.begin(),m.end(),greater<pair<int,int>>());
  int np=powm(p-1,L/q,p), A=powm(3,L,p), B=powm(powm(5,p-2,p),L,p);
  cout<<p<<' '<<q;
  for(auto x:{1,A})for(int y=1,j=0;j<18;j++,y=mul(y,B,p)){
   int z=mul(x,y,p), v=1;
   if(z==1)v=max(v,S);
   if(z==np)v=max(v,maxd);
   for(auto [h,u]:m){if(h<=v)break;if(u==z){v=h;break;}}
   cout<<' '<<v;
  }
  cout<<'\n';
  for(int r:active)K[r]=0;
 }
}
