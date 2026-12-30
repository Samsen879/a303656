// Here: bash code/qbench.sh 1024 1056 3001 3200
// Enumerate M=q*y in a band of primes q=P+(M).  An accepted p=2M+1
// comes with a joint order D>sqrt(p) certified by modular powers.
#pragma once
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <ctime>
#include <chrono>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
#include <sys/resource.h>
namespace direct {
using namespace std;
using U=uint64_t;
using I=uint32_t;
using T=__uint128_t;
#define must(test) do{if(!(test))throw logic_error(string(__FILE__)+":"+to_string(__LINE__)+" " #test);}while(false)
static string digits(T n){
   if(n<10)return to_string((unsigned)n);
   return digits(n/10)+char('0'+n%10);
}
struct Ring {
    U p,neg,r,nine,twenty;
    explicit Ring(U m):p(m) {
        U x=p; // p*p=1 mod 8
        for(int j=0;j<5;j++)x*=2-x*p;
        neg=-x;
        r=(-p)%p;
        nine=9*r%p;twenty=25*r%p;
        must(p<(1ull<<45) && p>25 && p*neg==~U(0) && r>0);
    }
    inline U mul(U a,U b)const{
        T c=T(a)*b;
        return (c+T(U(c)*neg)*p)>>64; // representative <2p
    }
    inline U power(U x,U e)const{
        U a=x;
        for(int b=62-__builtin_clzll(e);b>=0;b--){
            a=mul(a,a);
            if((e>>b)&1)a=mul(a,x);
        }
        return a>=p?a-p:a;
    }
    inline U diff(U a)const{return a>=r?a-r:a+p-r;}
};
constexpr int maxfac=30;
struct Factor{I prime;U power;};
struct Packet {
    U nY=0,trials=0,screened=0,fermat=0,cert=0,omitted=0,atq=0;
    U xs=0;
    void stats()const{
        cout<<"stats "<<nY<<' '<<trials<<' '<<screened<<' '<<fermat<<' '
            <<cert<<' '<<omitted<<' '<<atq<<' '<<xs<<'\n';
    }
};
static I primes[150000];
static int npr;
static void build(){
    npr=0;
    for(I i=3;i<=2000001;i+=2){
        bool ok=true;
        for(int j=0;j<npr&&primes[j]*primes[j]<=i;++j)
            if(i%primes[j]==0){ok=false;break;}
        if(ok){must(npr<150000);primes[npr++]=i;}
    }
}
static void resources(chrono::steady_clock::time_point beg){
    struct rusage s{};getrusage(RUSAGE_SELF,&s);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-beg).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" KiB "<<s.ru_maxrss<<endl;
}
struct Search:Packet {
    static constexpr int nfilter=36;
    U A,B,lo,hi;
    I qlo,qhi,*qq;
    int nq;
    Factor factors[maxfac],joint[maxfac];
    U good[nfilter][256];
    U inv[nfilter];
    Search(int start,int stop,I first,I last):A(U(start)<<30),B(U(stop)<<30),
            qlo(first),qhi(last){
        must(start>=1&&start<stop&&stop<=8192&&first>=251&&first<last&&last<=2000001);
        qq=lower_bound(primes,primes+npr,qlo);
        nq=lower_bound(qq,primes+npr,qhi)-qq;
        must(0<nq&&nq<=64);
        lo=A/qq[nq-1]+1;
        hi=(B-1)/qq[0];
        must(hi<=(1ull<<36));
        for(int j=0;j<nfilter;j++) {
            I l=primes[j];must(l<256);
            inv[j]=~U(0)/l;
            for(I a=0;a<l;a++){
                U b=0;
                for(int k=0;k<nq;k++)if((U(2)*a*qq[k]+1)%l)b|=U(1)<<k;
                good[j][a]=b;
            }
        }
    }
    // A simple non-primality filter, then exact common order and prime proof.
    template<class Out> inline void test(U y,I q,int n,Out& emit){
        U M=y*q,p=M*2+1;
        must(A<M&&M<B&&n>=1&&factors[0].prime<=q);
        Ring R(p);
        if(R.power(R.nine,M)!=R.r)return;
        fermat++;
        // y divisible by q cannot give qe > M/q. Still count it here.
        bool eq=(factors[0].prime==q);
        U proof=1, C=1;
        bool used25=false;
        int k=0;
        for(int i=eq?0:-1;i<n;i++){
            I f=i<0?q:factors[i].prime;
            U v=i<0?q:(i==0&&eq?U(factors[i].power)*q:factors[i].power);
            U o=v,w=1;
            while(o>1){
                w*=f;
                U a=R.diff(R.power(R.nine,M/w));
                if(!a){used25=true;a=R.diff(R.power(R.twenty,M/w));}
                if(a){proof=R.mul(proof,a);break;}
                o/=f;C*=f;
            }
            if(o>1){must(o<=M);joint[k++]={f,o};}
        }
        if(used25&&R.power(R.twenty,M)!=R.r)return;
        if(gcd(proof,p)!=1)return;
        U D=M/C;
        if(T(D)*D<=p){omitted++;return;}
        // Each prime factor of p has order of its pair divisible by D.
        cert++;
        if(!k||joint[0].prime!=q)return;
        ++atq;
        xs+=p^(D*0x9e3779b97f4a7c15ull);
        emit(p,q,C,D,k,joint);
    }
    template<class Out> inline void put(U y,int n,Out& emit){
        if(y<lo)return;
        ++nY;
        I u=max<U>(factors[0].prime,A/y+1),v=(B-1)/y;
        if(u>qq[nq-1]||v<qq[0])return;
        int a=u<=qq[0]?0:lower_bound(qq,qq+nq,u)-qq;
        int b=v>=qq[nq-1]?nq:upper_bound(qq+a,qq+nq,v)-qq;
        if(a>=b)return;
        U mask=(~U(0)<<a)&(~U(0)>>(64-b));
        trials+=b-a;
        for(int j=0;j<nfilter&&mask;++j){
            I l=primes[j];
            U d=(T(y)*inv[j])>>64;
            I t=y-l*d;
            mask&=good[j][t>=l?t-l:t];
        }
        while(mask){
            I idx=__builtin_ctzll(mask);
            ++screened;
            test(y,qq[idx],n,emit);
            mask&=mask-1;
        }
    }
    template<class Out> void visit(U y,int n,int end,Out& emit){
        if(n)put(y,n,emit);
        if(y>hi/3)return;
        U top=hi/y;
        for(int j=0;j<end&&primes[j]<=top;j++){
            I f=primes[j];
            U t=f;
            while(t<=top){
                must(t<=hi&&n<maxfac);
                factors[n]={f,t};
                visit(y*t,n+1,j,emit);
                t*=f;
            }
        }
    }
    template<class Out> void run(Out& emit){
        must(lo>1);visit(1,0,qq-primes+nq,emit);
    }
};
}
