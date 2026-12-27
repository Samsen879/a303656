// Here: bash code/tilt.sh 10000    (diagnostic only, all output is HEURISTIC)
// Nested valuation model. Importance sample with squared unrestricted divisor count.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdint>
#include <random>
#include <numeric>
#include <cassert>
#include <vector>
#include <array>
#include <cstdlib>
using namespace std;
using ll=unsigned long long;
constexpr int limit=400000;
constexpr ll B=3ull*5*7*11*13*17*19*23*29*31*37*41*43*47;
static_assert(B*2<18446744073709551615ull);
mt19937_64 gen(20261227);
double rand01(){return (gen()>>11)*0x1p-53;}
struct Prime {
    int p;
    double cdf[51],f,hit,nprob,lg;
    ll pw[51];
    Prime(int p,double I):p(p){
        double w=1-I/p,t=I*(1-1./p);
        pw[0]=1;lg=log2(p);
        for(int i=1;i<=50;i++){
            t/=p;w+=t*(i+1)*(i+1);
            cdf[i]=w;pw[i]=(__uint128_t(pw[i-1])*p)%B;
        }
        f=w;
        assert(abs(f-(1+I*(3.*p-1)/((p-1.)*(p-1))))<1e-12);
        hit=1-(1-I/p)/f;
        nprob=-log1p(-hit);
        for(int i=1;i<=50;i++)cdf[i]=(cdf[i]/f+hit-1)/hit;
        cdf[50]=1;
    }
    int sample() const{
        double x=rand01();int k=1;while(cdf[k]<x)k++;return k;
    }
};
struct Result{
    double fee[12]={};
    void add(double t,int j){fee[j]+=t;}
    void print(int n,int q,int cut){
        printf("%d %d",q,cut);
        for(double x:fee)printf(" %.8g",x/n);
        printf("\n");fflush(stdout);
    }
};
void run(int n,const vector<int>&ps,int q,int cut){
    vector<Prime>P;
    vector<double>cdf;
    double s=0,norm=1;
    for(int p:ps){
        if(p>=q)break;
        P.emplace_back(p,p>cut?1:p<=31?4./3:2.);
        const auto&t=P.back();
        s+=t.nprob;norm*=t.f;cdf.push_back(s);
    }
    Result z;z.add(norm*n/(q*1.*q),0);
    for(int r=0;r<n;r++){
        ll tau=1;double a=-log(1-rand01());
        vector<pair<int,int>> v;
        while(a<s){
            int i=upper_bound(cdf.begin(),cdf.end(),a)-cdf.begin();
            int k=P[i].sample();
            tau*=k+1;v.emplace_back(i,k);
            a=cdf[i]-log(1-rand01());
        }
        if(!v.size()||v.front().first!=0)continue;
        int samples=96;
        int full=0,mask=0,sifted=0,m40=0,m50=0;
        for(int j=0;j<samples;j++){
            ll d=q;double b=log2(q);
            for(auto [i,k]:v){
                int e=gen()%(k+1);
                if(e){d=(__uint128_t(d)*P[i].pw[e])%B;b+=e*P[i].lg;}
            }
            if(b<38||d%3)continue;
            full++;
            if(gcd(2*d+1,15015ull)!=1)continue;
            mask++;if(b>=40)m40++;
            if(b>=50)m50++;
            if(gcd(2*d+1,B)==1)sifted++;
        }
        double tot=tau/double(q);
        // Estimate a conditional second moment with two distinct draws.
        auto sq=[&](int k){return k*(k-1.)/(samples*(samples-1.));};
        auto cap=[&](int k,double t){
            double x=k*(tot/samples)*t;
            return x<=1?sq(k)*t*t:(2*x-1)/(tot*tot);
        };
        z.add(sq(full),1);z.add(sq(mask),2);z.add(cap(mask,1),3);
        z.add(sq(sifted),4);z.add(cap(sifted,1),5);
        z.add(sq(m40),6);z.add(sq(m50),7);
        if(tot>1)z.add(sq(mask),8);
        if(tot>10)z.add(sq(mask),9);
        if(tot>100)z.add(sq(mask),10);
        if(tot>1000)z.add(sq(mask),11);
    }
    z.print(n,q,cut);
}
int main(int argc,char**argv){
    int n=argc>1?atoi(argv[1]):10000;assert(n>0&&n<=1000000);
    vector<int>ps;vector<bool>com(limit);
    for(int p=3;p<limit;p+=2)if(!com[p]){
        ps.push_back(p);for(int i=2*p;i<limit;i+=p)com[i]=1;
    }
    printf("top cut norm active mask cap sieve47 cap47 mask40 mask50 over1 over10 over100 over1k\n");
    for(int q:{251,499,997,1999,4999,9973,19997,49999,99991,262139}){
        assert(binary_search(ps.begin(),ps.end(),q));
        for(int c:{limit,199,31,1})run(n,ps,q,c);
    }
}
