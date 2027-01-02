// From here: bash code/pi4.sh
// Count primes in both odd classes, without enumerating their orders.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using U=uint64_t;
struct Pair {U a=0,b=0;}; // 1 and 3 modulo 4, excluding 1
void verify(bool ok){if(!ok)throw logic_error("count error");}
Pair initial(U v){return {(v-1)/4,(v+1)/4};}
Pair count_odd(U N){
    verify(N>=1&&N<=(U(1)<<44));
    U r=1;
    while((r+1)*(r+1)<=N)++r;
    const U n=N/(r+1);
    vector<Pair> small(r+1),large(n+1);
    for(U v=1;v<=r;v++)small[v]=initial(v);
    for(U i=1;i<=n;i++)large[i]=initial(N/i);
    for(U p=3;p<=r;p+=2){
        Pair a=small[p-1],b=small[p];
        if(a.a==b.a&&a.b==b.b)continue;
        verify(b.a-a.a==(p%4==1)&&b.b-a.b==(p%4==3));
        auto apply=[&](Pair& v,Pair sub){
            verify(sub.a>=a.a&&sub.b>=a.b);
            sub.a-=a.a;sub.b-=a.b;
            if(p%4==3)swap(sub.a,sub.b);
            verify(v.a>=sub.a&&v.b>=sub.b);
            v.a-=sub.a;v.b-=sub.b;
        };
        U m=min(n,N/(p*p));
        for(U i=1;i<=m;i++){
            U t=i*p;
            apply(large[i],t<=n?large[t]:small[N/t]);
        }
        for(U v=r;v>=p*p;v--)apply(small[v],small[v/p]);
    }
    return n?large[1]:small[N];
}
int main(){
    U x;
    while(cin>>x){
        Pair c=count_odd(x);
        cout<<x<<','<<c.a<<','<<c.b<<endl;
    }
    verify(cin.eof());
}
