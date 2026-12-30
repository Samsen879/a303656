// Here: TMPDIR="$PWD/.work" bash code/gramlift.sh
#include <cassert>
#include <vector>
#include <iostream>
#include <cstdint>
using namespace std;
using u64=uint64_t;
using u128=__uint128_t;
u64 power(u64 x,u64 e,u64 p) {
    u64 y=1;
    while(e){
        if(e&1)y=u128(y)*x%p;
        e/=2;
        if(e)x=u128(x)*x%p;
    }
    return y;
}
struct Search {
    int q,Q,a;
    vector<int> primes;
    u64 w,cap;
    int count=0,hits=0;
    void scan(u64 k,int top) {
        if (hits>=3)return;
        u64 d=k*w,p=2*d*Q+1;
        if(p>(u64(1)<<41)){
            ++count;
            bool pass=true;
            for(int l:primes)if(p%l==0){pass=false;break;}
            if(pass&&power(9,d,p)==1&&power(25,d,p)==1){
                cout<<q<<" "<<Q<<" "<<a<<" "<<k<<" "<<p<<"\n";
                ++hits;
            }
        }
        for(int i=0;i<=top;i++){
            u64 y=primes[i]*k;
            if(y>cap)break;
            scan(y,i);
        }
    }
    void run() {
        for(int p=3;p<q;p+=2) {
            bool yes=true;
            for(int s:primes)if(p%s==0){yes=false;break;}
            if(yes)primes.push_back(p);
        }
        w=3;
        for(int i=0;i<a;i++)w*=q;
        cap=((u64(1)<<63)-1)/Q/w;
        assert(2*u128(w)*cap*Q<(u128(1)<<64));
        scan(1,int(primes.size())-1);
        cout<<"group "<<q<<" "<<Q<<" "<<a<<" "<<count<<" "<<hits<<endl;
    }
};
int main() {
    for(int a:{3,4})for(int q:{97,101,103,107,109,113,127,131,137,149}){
        if(a==3&&q<137)continue;
        for(int Q:{251,257,263,269,271}) {
            Search s{};
            s.q=q;s.Q=Q;s.a=a;s.run();
        }
    }
}
