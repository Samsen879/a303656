#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <unordered_map>
#include <vector>
using namespace std;
using ll=long long;
int mul(int a,int b,int m){return (ll)a*b%m;}
int power(int a,int e,int m){
 int r=1;
 for(;e;e>>=1){if(e&1)r=mul(r,a,m);a=mul(a,a,m);}
 return r;
}
int main(){
 vector<int> count(5000001), used;
 int q,p,a,b;
 while(cin>>q>>p>>a>>b){
  int L=lcm(a/gcd(a,9),b),u=power(9,a/q,p);
  assert(u!=1 && power(u,q,p)==1);
  vector<int> diff, inverse;
  for(int x=u;x!=1;x=mul(x,u,p)){
    diff.push_back(x-1);
    inverse.push_back(power(x-1,p-2,p));
  }
  assert((int)diff.size()==q-1);
  used.clear();
  for(int z:diff)for(int y:inverse){
    int s=mul(p-z,y,p);
    if(s==p-1)continue;
    if(!count[s]++) used.push_back(s);
  }
  unordered_map<int,int> maxcap;
  for(int s:used){
    int z=power(s,p-1-L,p);
    maxcap[z]=max(maxcap[z],1+count[s]);
    count[s]=0;
  }
  cout<<q<<' '<<p;
  int AA=power(3,L,p), BB=power(power(5,p-2,p),L,p);
  for(int c=0;c<2;c++)for(int d=0;d<18;d++){
    int t=mul(power(AA,c,p),power(BB,d,p),p);
    int step=mul(AA,AA,p);
    for(int r=0;r<9;r++, t=mul(t,step,p)){
      auto it=maxcap.find(t);
      cout<<' '<<(it==maxcap.end()?1:it->second);
    }
  }
  cout<<'\n';
 }
}
