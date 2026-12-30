// Here: TMPDIR="$PWD/.work" bash code/gramdrop.sh
#include <cstdint>
#include <vector>
#include <iostream>
#include <cassert>
using namespace std;
using u64=uint64_t;
using u128=__uint128_t;
constexpr u64 first=u64(1)<<40;
u64 power(u64 x,u64 e,u64 p) {
    u64 y=1;
    while (e) {
        if(e&1)y=u128(y)*x%p;
        e/=2;
        if(e)x=u128(x)*x%p;
    }
    return y;
}
vector<int> primes;
int Q;
u64 tested=0,match=0,cap;
void scan(u64 x,int k) {
    if(x>=first/Q+1) {
        u64 p=2*x*Q+1;
        ++tested;
        bool ok=true;
        for (int r:primes) {
            if(r>79)break;
            if(p%r==0){ok=false;break;}
        }
        if(ok&&power(9,x,p)==1&&power(25,x,p)==1){
            cout<<Q<<" "<<x<<" "<<p<<"\n";
            ++match;
        }
    }
    for(int i=0;i<=k;i++){
        u64 y=x*primes[i];
        if(y>cap)break;
        scan(y,i);
    }
}
int main(){
    for(int i=3;i<=311;i+=2){
        bool ok=true;
        for(int p:primes)if(i%p==0){ok=false;break;}
        if(!ok)continue;
        if(i>241){
            Q=i;
            cap=2*first/Q;
            tested=match=0;
            scan(3,int(primes.size())-1);
            cout<<"group "<<Q<<" "<<tested<<" "<<match<<"\n";
        }
        primes.push_back(i);
    }
}
