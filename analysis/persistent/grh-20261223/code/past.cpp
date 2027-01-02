// From here: g++ -Wall -Wextra -O3 -std=c++17 code/past.cpp -o .work/past && .work/past
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
using namespace std;
using U=uint64_t;
using I=uint32_t;
using B=__uint128_t;
constexpr I Y=10000000;
constexpr U unit=1ull<<60;
struct Tag{I p,h,g,H,r,m,n,L,slow,fast;};
static vector<I> spf(Y+1);
static U pw(U a,I k,I p){
    U x=1;
    while(k){if(k&1)x=x*a%p;a=a*a%p;k>>=1;}
    return x;
}
static I order(I p,I a){
    I z=p/2;assert(pw(a,z,p)==1);
    for(I n=z;n>1;){
        I l=spf[n];
        do{n/=l;}while(n%l==0);
        while(z%l==0&&pw(a,z/l,p)==1)z/=l;
    }
    return z;
}
static Tag make(I p){
    I h=order(p,9),g=order(p,25),D=lcm(h,g),q=0;
    assert((p/2)%D==0);
    for(I n=D;n>1;n/=spf[n])q=spf[n];
    assert(q>2);
    I r=D;
    do{r/=q;}while(r%q==0);
    I s=0,t=0;
    for(I n=r;n>1;){
        I l=spf[n];
        if(l<=31)s|=I(1)<<l;
        else ++t;
        do{n/=l;}while(n%l==0);
    }
    return Tag{p,h,g,max(h,g),r,gcd(h,r),gcd(g,r),D/r,s,t};
}
static U price(const Tag& x,const Tag& y){
    // Exact (9). Inflate by the union of primes in r, not their total multiplicity.
    I u=gcd(x.m,y.m),v=gcd(x.n,y.n),w=gcd(x.r,y.r);
    U den=max(U(x.H)*max(y.h/u,y.g/v),U(y.H)*max(x.h/u,x.g/v));
    if(x.p==y.p)assert(den==U(x.H)*x.L);
    else assert(U(x.H)*y.H<=B(den)*u*v);
    int s=__builtin_popcount(x.slow|y.slow),t=x.fast+y.fast;
    while(w>1){
        I l=spf[w];
        t-=l>31;
        do{w/=l;}while(w%l==0);
    }
    assert(s<=10&&t>=0&&t<=8);
    for(int i=0;i<s;i++){
        assert(den<=UINT64_MAX/3);
        den*=3;
    }
    B z=1+(((B(unit)<<(2*s+t))-1)/den);
    assert(z<=unit);return U(z);
}
int main(int argc,char**argv){
    bool audit=argc==2;assert(!audit||string(argv[1])=="check");
    for(I p=2;p<=Y;p++)if(!spf[p]){
        spf[p]=p;
        if(p<=Y/p)for(I v=p*p;v<=Y;v+=p)if(!spf[v])spf[v]=p;
    }
    map<I,vector<Tag>> z;
    I n=0;
    for(I p=7;p<=Y;p+=4)if(spf[p]==p){
        ++n;auto a=make(p);
        I q=spf[a.L];if(q<=31)continue;
        z[q].push_back(a);
    }
    if(!audit)cout<<"q,labels,ordered,cap60,square60\n";
    for(auto&[q,v]:z){
        U a=0,y=0;
        for(auto&x:v){
            if(audit)cout<<x.p<<','<<q<<','<<x.h<<','<<x.g<<'\n';
            a=min(unit,a+1+(unit-1)/x.L);
            for(auto&t:v){
                U c=price(x,t);
                assert(!__builtin_add_overflow(y,c,&y));
            }
        }
        y=min(y,U(1+(B(a)*a-1)/unit));
        if(!audit)cout<<q<<','<<v.size()<<','<<v.size()*v.size()<<','<<a<<','<<y<<'\n';
    }
    cerr<<"inert "<<n<<" groups "<<z.size()<<"\n";
}
