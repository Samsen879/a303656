// Here: bash code/orbitfilter.sh
#include <cstdint>
#include <iostream>
#include <vector>
#include <map>
#include <numeric>
#include <cassert>
#include <algorithm>
#include <cstdio>
#include <ctime>
using namespace std;
using I=uint64_t;
struct Row{I p,h,g,r;};
int main(){
    map<int,vector<Row>> tab;
    unsigned long p,h,g;
    int q;
    while(scanf("%lu,%d,%lu,%lu",&p,&q,&h,&g)==4){
        if(p<=1UL<<41||q>31)continue;
        I D=lcm(h,g);
        assert(D>300001 && D<(1UL<<42)&&D%q==0&&p/2%D==0);
        while(D%q==0)D/=q;
        tab[q].push_back({p,h,g,D});
    }
    I total=0,lines=0,hits=0,root=0;
    for(auto &it:tab){
        auto &A=it.second;
        sort(A.begin(),A.end(),[](Row x,Row y){return x.p<y.p;});
        I n=A.size(),both=0,cand=0;
        lines+=n;
        total+=n*(n-1)/2;
        for(I i=0;i<n;i++){
            Row x=A[i];
            for(I j=0;j<i;j++){
                Row y=A[j];
                assert(x.p>y.p);
                I e=gcd(x.r,y.r);
                if(e==1)continue;
                int b=64-__builtin_clzll(e-1);
                if((e<<(1+(b+3)/4))<=min(max(x.h,x.g),max(y.h,y.g)))continue;
                ++cand;
                both+=(x.h==x.g&&y.h==y.g);
                printf("%lu %lu %lu\n",y.p,x.p,e);
            }
        }
        hits+=cand;root+=both;
        fprintf(stderr,"%d %lu %lu %lu %lu\n",it.first,n,n*(n-1)/2,cand,both);
    }
    assert(total==89258161 && lines==24601);
    fprintf(stderr,"all %lu %lu %lu %lu\n",lines,total,hits,root);
}
