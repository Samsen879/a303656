// From here: bash code/pairprojection.sh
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
static set<U> forbidden,primes;
static void table(int q,int r,int l,int j){
    bool second=q==41;
    int T=second?3*17*19*q:3*q, D=T*r*l;
    const U X=1ull<<j;
    const int need=second?8*9*40:(q-1)/2;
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
            if(member(3,M,p)!=2)continue;
            int i=0,k=0;
            if(second){
                i=member(17,M,p);if(i<=8)continue;
                k=member(19,M,p);if(k<=9)continue;
            }
            int u=member(q,M,p);
            if(!u||(!second&&u>(q-1)/2))continue;
            const int id=second?((i-9)*9+(k-10))*40+(u-1):u-1;
            assert(0<=id&&id<need);
            if(values[id])continue;
            int b=member(r,M,p);
            int c=member(l,M,p);
            if(!b||!c)continue;
            if(power(9,D,p)==1||power(25,D,p)==1)continue;
            if(forbidden.count(C)||primes.count(p))continue;
            mpz_class v=p;
            if(!mpz_probab_prime_p(v.get_mpz_t(),20))continue;
            assert((p&3)==3&&p>X&&p<2*X&&gcd(U(D),C)==1);
            values[id]=1;primes.insert(p);
            forbidden.insert(C);
            cout<<j<<','<<p<<','<<D<<','<<C<<','<<q<<','<<r<<','<<l<<','<<i<<','<<k<<','<<u<<','<<b<<','<<c<<'\n';
            seen++;
            left--;
            if(!left)cerr<<"scanned "<<C-lo<<'\n';
        }
    }
    cerr<<"q "<<q<<" r "<<r<<" count "<<seen<<" incomplete "<<left<<" cpu "<<clock()/1e6<<endl;
    assert(!left&&seen==need);
}
int main(){
    cout<<"j,p,D,C,q,r,l,i,k,u,b,c\n";
    for(int q:{17,19})for(int r:{11,13})for(int l:{5,7})table(q,r,l,34);
    for(int r:{31,37})for(int l:{23,29})table(41,r,l,52);
}
