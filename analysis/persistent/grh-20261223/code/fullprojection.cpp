// From here: bash code/fullprojection.sh
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
#include <gmpxx.h>
using namespace std;
using U=uint64_t;
static U mul(U a,U b,U p){return __uint128_t(a)*b%p;}
static U power(U a,U n,U p){
    U b=1;
    for(;n;n>>=1,a=mul(a,a,p))if(n&1)b=mul(a,b,p);
    return b;
}
// Check membership of each of the lines 1,...,l-1 of the small test.
static int member(int l,U M,U p){
    U a=power(9,M/l,p),a0=a,b=power(25,M/l,p);
    if(a==1||b==1)return 0;
    for(int t=1;t<l;t++){
        if(a==b)return t;
        a=mul(a,a0,p);
    }
    return 0;
}
static set<U> forbidden;
static void table(int q,int r,int j){
    bool second=q==23;
    int T=second?15*11*13*q:15*q, D=T*r;
    const U X=1ull<<j;
    const int need=second?5*6*22:(q-1)/2;
    int left=need, seen=0;
    vector<unsigned> values(T);
    const U lo=(X/(2*D)+1)|1;
    const U ceiling=X/D;
    vector<pair<int,int>> sieve;
    for(int l=3;l<2500;l+=2){
        bool prime=true;
        for(int f=3;f*f<=l;f+=2)if(l%f==0)prime=false;
        if(!prime)continue;
        int a=0;
        if(D%l)while((2ull*D*a+1)%l)a++;
        // When l divides D, exclude C=0 mod l instead.
        sieve.emplace_back(l,a);
    }
    constexpr U N=1<<18;
    for(U base=lo;base<ceiling&&left;base+=2*N){
        vector<unsigned char> ok(N,1);
        for(auto [l,a]:sieve){
            U first=((a+l-base%l)*((l+1)/2))%l;
            for(U z=first;z<N;z+=l)ok[z]=0;
        }
        for(U z=0;z<N&&left;z++)if(ok[z]){
            U C=base+2*z;
            if(C>=ceiling)break;
            U M=C*D,p=2*M+1;
            if(power(9,2*(M/15),p)!=power(25,M/15,p))continue;
            if(power(9,M/3,p)==1||power(9,M/5,p)==1)continue;
            int i=0,k=0;
            if(second){
                i=member(11,M,p);if(i<=5)continue;
                k=member(13,M,p);if(k<=6)continue;
            }
            int u=member(q,M,p);
            if(!u||(!second&&u>(q-1)/2))continue;
            const int id=second?((i-6)*6+(k-7))*22+(u-1):u-1;
            assert(0<=id&&id<need);
            if(__builtin_popcount(values[id])>=3)continue;
            int b=member(r,M,p);
            if(!b||((values[id]>>b)&1))continue;
            if(power(9,D,p)==1||power(25,D,p)==1)continue;
            if(forbidden.count(C))continue;
            mpz_class v=p;
            if(!mpz_probab_prime_p(v.get_mpz_t(),20))continue;
            assert((p&3)==3&&p>X&&p<2*X&&gcd(U(D),C)==1);
            values[id]|=1u<<b;
            forbidden.insert(C);
            cout<<j<<','<<p<<','<<D<<','<<C<<','<<q<<','<<r<<','<<i<<','<<k<<','<<u<<','<<b<<'\n';
            seen++;
            if(__builtin_popcount(values[id])==3)left--;
            if(!left)cerr<<"scanned "<<C-lo<<'\n';
        }
    }
    cerr<<"q "<<q<<" r "<<r<<" count "<<seen<<" incomplete "<<left<<" cpu "<<clock()/1e6<<endl;
    assert(!left&&seen==3*need);
}
int main(){
    cout<<"j,p,D,C,q,r,i,k,u,b\n";
    for(int q:{11,13})table(q,7,30);
    for(int r:{17,19})table(23,r,49);
}
