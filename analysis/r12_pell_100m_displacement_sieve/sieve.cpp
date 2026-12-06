#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
int main(){
 constexpr int N=100000000;
 constexpr uint64_t R=256670809,M=1370627844;
 constexpr int expected[28]={15789475,8658740,4605681,2400011,1243752,639910,326945,164504,82688,42154,21108,10689,5355,2651,1333,670,355,195,96,49,19,11,5,3,1,1,1,0};
 std::vector<unsigned> wheel{0},cand;
 unsigned mod=1;
 for(int i=0;i<31;i++){
    int p,t; assert(std::scanf("%d%d",&p,&t)==2);
    std::vector<bool> sq(p,false),ok(p,false);
    for(int x=0;x<p;x++)sq[x*x%p]=true;
    for(int j=0;j<p;j++){
        int E=(R+M*j)%p, a=(1-5*E)%p;
        int f=((4ll*E*(t+4)-1ll*a*a)%p+p)%p;
        ok[j]=sq[f]&&(p==5||E!=0);
        if(i==30&&j==79060463%p){assert(f==1386);assert(!ok[j]);}
    }
    if(i<4){
       std::vector<unsigned> next;
       for(unsigned a:wheel)for(int k=0;k<p;k++)
          if(ok[(a+k*mod)%p]) next.push_back(a+k*mod);
       mod*=p; wheel.swap(next);
       if(i==3){
          assert(mod==7315&&wheel.size()==1155);
          for(unsigned a:wheel)for(unsigned j=a;j<N;j+=mod)cand.push_back(j);
       }
    }else{
       if(i==30)assert(cand.size()==1&&cand[0]==79060463);
       cand.erase(std::remove_if(cand.begin(),cand.end(),[&](unsigned j){return !ok[j%p];}),cand.end());
    }
    if(i>=3){assert(cand.size()==(unsigned)expected[i-3]);std::printf("%d %zu\n",p,cand.size());}
 }
 assert(cand.empty());
 static_assert(R+N*M==137062784656670809ull);
 std::puts("Verified E >= 137062784656670809");
}
