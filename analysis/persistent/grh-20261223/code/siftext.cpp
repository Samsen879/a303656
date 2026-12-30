// Replay from the current project directory: TMPDIR="$PWD/.work" bash code/siftext.sh
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using namespace std;
using U=uint64_t;
using B=__uint128_t;
using J=__int128_t;
using V=vector<U>;
const int N=160,T=888,S=42,P=4093,Q=(1<<22)-1;
const U sc=U(1)<<S, wc=U(1)<<60;
void ck(bool b){if(!b)throw logic_error("siftext");}
U fit(B a){ck(a==U(a));return U(a);}
U more(U a,U b){return fit(B(a)+b);}
U up(B a,U b){ck(b>0);return fit(a/b+(a%b!=0));}
U prod(U a,U b){return fit(B(a)*b>>S);}
U prodUp(U a,U b){return fit((B(a)*b+sc-1)>>S);}
U rootceil(B n){
    if(!n)return 0;
    int k=(n>>64)?128-__builtin_clzll(U(n>>64)):64-__builtin_clzll(U(n));
    ck(k<=126);
    U a=U(1)<<((k+1)/2);
    for(;;){
        U b=fit((B(a)+n/a)/2);
        if(b>=a)return a+bool(B(a)*a<n);
        a=b;
    }
}
int bits(int p){
    B x=B(p)*p*p*p;
    return x>>64?127-__builtin_clzll(U(x>>64)):63-__builtin_clzll(U(x));
}
struct Prime{
    int p,b,K;
    U w,df;
    array<U,13> c{};
    Prime(int x):p(x),b(bits(x)),K(p==3?12:p<=7?7:p<=31?4:p<=241?2:1),w(wc/(U(p)*p)){
        U f=p<=31?4:2,j=p<=31?3:1,r=p==3?66:32+b/4;
        r=max(r,up(32*j*p,j*p-f));
        ck(r*(j*p-f)>=32*j*p);
        U v=p;
        df=more(sc,up(B(sc)*r*r*f*(j*p+j-f),fit(B(1024)*j*j*p*p)));
        for(int k=1;k<=K;k++){
            v=fit(B(v)*p);
            c[k]=fit(B(sc)*f*(32*j*p+r*(k*j*p-f-(k-1)*j))/(32*j*j*v));
        }
    }
};
using Co=array<U,13>;
struct Group{
    int b,K;
    vector<int> ps;
    Co cl{},cu{};
    U weight=0,denom=0,tail=0,err=0;
};
struct Cell{U a=0,b=0,s=0;};
vector<Group> groups;
int idx;
vector<int> primes(int cap){
    vector<unsigned char> comp(cap+1);
    vector<int> ans;
    for(int p=3;p<=cap;p+=2)if(!comp[p]){
        ans.push_back(p);
        for(int j=3*p;j<=cap;j+=2*p)comp[j]=1;
    }
    return ans;
}
void setup(int p0,int cap){
    groups.clear();
    U D=sc;
    for(int p:primes(cap)){
        Prime v(p);
        if(p<=p0||groups.empty()||groups.back().ps[0]<=p0||groups.back().b!=v.b){
            groups.emplace_back();
            Group &g=groups.back();
            g.denom=D;g.b=v.b;
            if(p<=p0){g.K=v.K;g.cl=g.cu=v.c;}
            else{g.K=5;g.cl[0]=g.cu[0]=sc;}
        }
        Group &g=groups.back();
        g.ps.push_back(p);g.weight=more(g.weight,v.w);
        D=prodUp(D,v.df);
        if(p>p0)for(int k=g.K;k>=1;k--){
            g.cl[k]=more(g.cl[k],prod(g.cl[k-1],v.c[1]));
            g.cu[k]=more(g.cu[k],prodUp(g.cu[k-1],v.c[1]));
        }
    }
    V A(T+1);A[0]=sc;
    U err=0;
    idx=0;
    for(auto &g:groups){
        g.tail=A[T-g.b];g.err=err;
        U e=more(err,g.K);
        for(int k=1;k<=g.K;k++)e=more(e,prodUp(err,g.cu[k]));
        err=e;
        if(g.ps[0]<=p0)idx++;
        for(int i=T;i>=0;i--){
            U y=g.ps[0]==3?0:A[i];
            for(int k=1;k<=g.K;k++)y=more(y,prodUp(g.cu[k],A[max(0,i-g.b*k)]));
            A[i]=y;
        }
    }
    ck(A[0]<sc*100000);
}
using Row=vector<Cell>;
Row calculate(int h){
    int filter=35;
    int H=filter*h;
    ck(H>0&&H<=180000);
    vector<int> units;
    V X((N+1)*H);
    for(int a=0;a<H;a++){
        if(gcd(H,a)==1)units.push_back(a);
        if(gcd(filter,2*a+1)==1&&(2*a+1)%h==0)X[a]=sc;
    }
    U phi=units.size();
    Row ans(groups.size());
    for(int t=0;t<idx;t++){
        auto &g=groups[t];int p=g.ps[0];
        U y=X[(N-g.b)*H+p%H];
        ans[t]={y,more(y,g.err),g.err};
        vector<int> m((g.K+1)*H);
        for(int a=0;a<H;a++)m[a]=a;
        for(int k=1;k<=g.K;k++)for(int a=0;a<H;a++)m[k*H+a]=U(m[(k-1)*H+a])*p%H;
        V init(X.begin(),X.begin()+H);
        for(int i=N;i>=0;i--){
            U*target=&X[i*H];
            if(p==3)fill(target,target+H,0);
            for(int k=1;k<=g.K;k++){
                U c=g.cl[k];
                int r=i-g.b*k;
                const U*src=r>0?&X[r*H]:init.data();
                const int*index=&m[k*H];
                // Entries are bounded by the scalar sum in setup(), < 100000*sc.
                for(int a=0;a<H;a++)target[a]+=U(B(c)*src[index[a]]>>S);
            }
        }
    }
    if(size_t(idx)==groups.size())return ans;
    Row state(N+1);
    U err=groups[idx].err;
    for(int i=0;i<=N;i++){
        B x=0,y=0;
        for(int a:units){U z=X[i*H+a];x+=z;ck(!__builtin_add_overflow(y,B(z)*z,&y));}
        U l=fit(x/phi),u=more(up(x,phi),err);
        U s=more(rootceil(y/phi+1-B(l)*l),err);
        state[i]={l,u,s};
    }
    for(int t=idx;t<int(groups.size());t++){
        auto &g=groups[t];
        V w(H);
        for(int p:g.ps){ck(gcd(H,p)==1);w[p%H]=more(w[p%H],wc/(U(p)*p));}
        B sq=0;for(int a:units)sq+=B(w[a])*w[a];
        ck(sq<=~B(0)/phi&&phi*sq>=B(g.weight)*g.weight);
        U Vq=rootceil(phi*sq-B(g.weight)*g.weight);
        Cell z=state[N-g.b]; U e=up(B(Vq)*z.s,g.weight);
        ans[t]={z.a>e?z.a-e:0,more(z.b,e),e};
        for(int i=N;i>=0;i--){
            Cell a=state[i];
            for(int k=1;k<=g.K;k++){
                Cell x=state[max(0,i-k*g.b)];
                a.a=more(a.a,prod(g.cl[k],x.a));
                a.b=more(a.b,prodUp(g.cu[k],x.b));
                a.s=more(a.s,prodUp(g.cu[k],x.s));
            }
            state[i]=a;
        }
    }
    return ans;
}
U printprice(int p,vector<J>& y){
    array<U,24> s{};
    for(size_t t=0;t<groups.size();t++){
        auto &g=groups[t];
        if(g.ps[0]<=241||y[t]<=J(g.tail))continue;
        U u=fit(B(y[t]-g.tail));
        mpz_class a=mpz_class(1000000000000000000UL)*u*u*g.weight/(mpz_class(sc)*g.denom*wc);
        ck(a.fits_ulong_p());
        s[g.b/4]=more(s[g.b/4],a.get_ui());
    }
    U tot=0;for(U a:s)tot=more(tot,a);
    printf("%d %lu",p,tot);
    for(int i=7;i<22;i++)printf(" %lu",s[i]);
    puts("");fflush(stdout);return tot;
}

using Z=mpz_class;
void audit_short(){
    setup(11,31);
    auto a=calculate(1),b=calculate(11);
    vector<Z> A(groups.size()),B(groups.size()),den(groups.size());
    size_t probes=0,support=0,terms=0;
    auto small=primes(31);
    // The direct enumeration keeps the full integer product v. Its
    // largest possible value is bounded by 3^12 5^7 7^7 11^4 31^7.
    auto walk=[&](auto& self,int t,int k,int chosen,__uint128_t v,const Z& num,const Z& denom)->void{
        if(t==int(groups.size()))return;
        auto &g=groups[t];
        if(k==0){
            den[t]=denom;
            for(int q:g.ps){
                probes++;
                int length=bits(q);
                auto y=v;
                for(int p:small)while(y%p==0){y/=p;length+=bits(p);}
                ck(y==1);
                if(length<N)continue;
                __uint128_t n=2*v*q+1;
                if(n%5==0||n%7==0)continue;
                Z z=num*(wc/(U(q)*q));
                A[t]+=z;support++;
                if(n%11==0){B[t]+=z;terms++;}
            }
        }
        if(k==int(g.ps.size())){self(self,t+1,0,0,v,num,denom);return;}
        Prime p(g.ps[k]);
        if(p.p!=3)self(self,t,k+1,chosen,v,num*sc,denom*sc);
        if(chosen<5){
            int m=p.p<=11?p.K:1;
            for(int j=1;j<=m;j++){
                v*=p.p;
                self(self,t,k+1,chosen+1,v,num*p.c[j],denom*sc);
            }
        }
    };
    walk(walk,0,0,0,1,Z(1),Z(1));
    for(size_t t=0;t<groups.size();t++){
        Z v=den[t]*groups[t].weight;
        ck(v*a[t].a<=sc*A[t]&&sc*A[t]<=v*a[t].b);
        ck(v*b[t].a<=sc*B[t]&&sc*B[t]<=v*b[t].b);
    }
    ck(terms>0);
    printf("short probes=%zu base=%zu reject11=%zu intervals=%zu\n",probes,support,terms,2*groups.size());
}
#ifndef SIFTEXT_LIBRARY
int main(){
    audit_short();
    const int z=163;
    setup(P,Q);
    printf("P=%d Q=%d low=%d total=%zu\n",P,Q,idx,groups.size());
    puts("z total dyadic_7_through_21; units 1e-18, downward");
    vector<J> y(groups.size());
    Row a=calculate(1);
    for(size_t t=0;t<groups.size();t++)y[t]=a[t].a;
    printprice(7,y);
    for(int p:primes(z))if(p>7){
        a=calculate(p);
        for(size_t t=0;t<groups.size();t++)y[t]-=a[t].b;
        U value=printprice(p,y);
        if(p==29)ck(value>44766000000000000UL);
        if(p==z)ck(value>10326000000000000UL);
    }
}
#endif
