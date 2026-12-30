// Replay from here: TMPDIR="$PWD/.work" bash code/bridgesift.sh 427 9973
// See BRIDGESIFT.md. Code zero = TT up, +/- prime = DD up / TD down,
// product of two primes = TC up, using 3 only in the C table.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
using B=__uint128_t;
using V=vector<U>;
using Z=mpz_class;
constexpr int K=50;
constexpr U S=U(1)<<K;
constexpr int C=241;
constexpr int R=105;
constexpr int bands[]={251,313,397,503,631,797,997,1259,1583,1999,2503,3163,4001,4999,6311,7919,9973,12553,15859,19997,25097,31627,40009,50021,63097,79399,99991};
constexpr int nb=sizeof(bands)/sizeof(int);
void check(bool yes){if(!yes)throw logic_error("bridgesift");}
U add(U a,U b){U c;check(!__builtin_add_overflow(a,b,&c));return c;}
U fit(B x){U y=x;check(B(y)==x);return y;}
Z wide(B x){return (Z(U(x>>64))<<64)+U(x);}
int length(int p,int u){
    Z z;mpz_ui_pow_ui(z.get_mpz_t(),p,u);return (mpz_sizeinbase(z.get_mpz_t(),2)+39)/40;
}
// For 0<=x<2^64, flooring x times the lower reciprocal misses at most
// one unit below floor(x/p). Correction is exact and its product fits.
template<bool up> struct Divider {
    U p,c;
    explicit Divider(U P):p(P),c((B(1)<<64)/P){}
    U operator()(U x)const{
        U q=B(x)*c>>64,r=x-q*p;
        if constexpr(up)return q+bool(r)+(r>p);
        return q+(r>=p);
    }
};
template<bool up> U divround(B n,U d){return fit(n/d+(up&&n%d!=0));}
template<bool up> struct Table{
    int R0,h,H,N;
    V W,T,G;
    vector<int> next,inv;
    U *ptr(V& x,int i){return x.data()+H*i;}
    Table(int r,int h_,int n):R0(r),h(h_),H(r*h_),N(n),
      W(H*(N+1)),T(W.size()),G(W.size()),next(H),inv(H){
        W[1]=S;
        for(int a=0;a<H;a++)if(a%3==0&&gcd(2*a+1,R0)==1&&(2*a+1)%h==0)T[a]=S;
    }
    // Through C: E histograms, last cell saturated. The two geometric
    // series in the terminal cells are bracketed by directed iteration.
    void small(int p,int b){
        Divider<up> quo(p);
        for(int a=0;a<H;a++)next[a]=a*p%H;
        V z(H),v(H);
        if constexpr(up)fill(z.begin(),z.end(),divround<up>(*max_element(T.begin(),T.begin()+H),p-1));
        for(int k=0;k<56;k++){
            for(int a=0;a<H;a++){int t=next[a];v[a]=quo(add(z[t],T[t]));}
            z.swap(v);
        }
        copy(z.begin(),z.end(),G.begin());
        for(int i=1;i<=N;i++){
            int j=max(i-b,0);U *t=ptr(T,j),*g=ptr(G,j),*out=ptr(G,i);
            for(int a=0;a<H;a++){int k=next[a];out[a]=quo(add(t[k],g[k]));}
        }
        U m=p<=31?4:2,n=p<=31?3:1;
        for(int i=0;i<=N;i++){
            U *t=ptr(T,i),*g=ptr(G,i);
            for(int a=0;a<H;a++)t[a]=add(t[a],R0%p==0&&a%p==0?g[a]:divround<up>(B(m)*g[a],n));
        }
        U total=0;for(U x:W)total=add(total,x);
        fill(G.begin(),G.end(),0);
        for(int i=0;i<N;i++){
            U *w=ptr(W,i),*out=ptr(G,min(N,i+b)),*g=ptr(G,i);
            for(int a=0;a<H;a++){
                g[a]=quo(g[a]);int t=next[a];out[t]=add(out[t],add(g[a],w[a]));
            }
        }
        U *w=ptr(W,N),*g=ptr(G,N);
        fill(z.begin(),z.end(),up?divround<up>(total,p-1):0);
        for(int k=0;k<56;k++){
            copy(g,g+H,v.begin());
            for(int a=0;a<H;a++){int t=next[a];v[t]=add(v[t],add(z[a],w[a]));}
            for(int a=0;a<H;a++)z[a]=quo(v[a]);
        }
        copy(z.begin(),z.end(),g);
        U d=n*n*p*p,l=m*(p*n-m),r=m*n*(p-1);
        copy(w,w+H,v.begin());
        for(int i=N;i>=0;i--){
            U *x=i==N?v.data():ptr(W,i),*out=ptr(W,min(N,i+b)),*y=ptr(G,i);
            for(int a=0;a<H;a++){int t=next[a];out[t]=add(out[t],divround<up>(B(l)*x[a]+B(r)*y[a],d));}
        }
    }
    void cumulative(){
        for(int i=N-1;i>=0;i--){
            U *x=ptr(W,i),*y=ptr(W,i+1);
            for(int a=0;a<H;a++)x[a]=add(x[a],y[a]);
        }
    }
    // After C every multiplier is a unit. W uses the enlarged weight
    // 2/p^k. Both tables then admit exactly the same threshold update.
    void advance(V &A,const vector<int>& perm,int p,int b){
        Divider<up> quo(p);
        V z(H),v(H);
        if constexpr(up)fill(z.begin(),z.end(),divround<up>(*max_element(A.begin(),A.begin()+H),p-1));
        // Reach the fixed point of the rounded recurrence so the result
        // preserves monotonicity in i for both rounding directions.
        for(int k=0;;k++){
            check(k<20000);
            for(int a=0;a<H;a++){
                int t=perm[a];v[a]=quo(add(z[t],A[t]));
            }
            if(v==z)break;
            z.swap(v);
        }
        for(int i=0;i<=min(N,b);i++){
            U *x=ptr(A,i),*g=ptr(G,i);
            for(int a=0;a<H;a++){g[a]=add(x[a],z[a]);x[a]=add(g[a],z[a]);}
        }
        for(int i=b+1;i<=N;i++){
            U *x=ptr(A,i),*g=ptr(G,i),*prev=ptr(G,i-b);
            for(int a=0;a<H;a++){
                U y=quo(prev[perm[a]]);g[a]=add(x[a],y);x[a]=add(g[a],y);
            }
        }
    }
    void big(int p,int b,int n,bool useW){
        check(n<=N&&n>=0&&gcd(p,H)==1);N=n;
        for(int a=0;a<H;a++){int t=int(U(a)*p%H);next[a]=t;inv[t]=a;}
        advance(T,next,p,b);
        if(useW)advance(W,inv,p,b);
    }
};
#ifndef BRIDGESIFT_LIBRARY
template<bool up> Z evaluate(int r,int code,int u,int B0,int P,const vector<int>& ps,bool audit){
    const int h=code?abs(code):1;
    const bool cross=h>100;
    check(r==(cross?3:R));
    check(up==(code>=0));
    const bool needT=cross||!up;
    const int cutoff=(B0*u+39)/40,last=cutoff-length(C,u);
    Table<up> X(r,h,last),A(R,1,last);
    array<Z,nb> totals{};
    Z full=0;
    for(int p:ps){
        if(p>P)break;
        int b=length(p,u);
        if(p<=C){
            X.small(p,b);if(needT)A.small(p,b);
            if(p==C)X.cumulative();
            continue;
        }
        int n=max(0,cutoff-b);
        X.big(p,b,n,true);if(needT)A.big(p,b,n,false);
        if(audit){
            for(int i=0;i<=n;i++)for(int a=0;a<X.H;a++)
                cout<<"grid,"<<code<<','<<p<<','<<i<<','<<a<<','<<X.W[i*X.H+a]<<','<<X.T[i*X.H+a]<<'\n';
        }
        B sum=0;
        V row(r);
        for(int i=0;i<=n;i++){
            int j=n-i;
            U *x=X.ptr(X.W,j),*y=i?X.ptr(X.W,j+1):nullptr,*d=X.ptr(X.T,i);
            if(needT){
                U *a=A.ptr(A.T,i);
                if(cross){
                    fill(row.begin(),row.end(),0);
                    for(int t=0;t<R;t++)row[t%3]=max(row[t%3],a[t]);
                }else copy(a,a+R,row.begin());
            }
            for(int a=0;a<X.H;a++){
                int t=X.next[a];U w=x[a];
                if(i){check(w>=y[a]);w-=y[a];}
                U f=d[t],g=needT?row[t%r]:f;
                B z=fit((B(f)*g+(up?S-1:0))>>K);
                check(!__builtin_add_overflow(sum,B(w)*z,&sum));
            }
        }
        int k=lower_bound(begin(bands),end(bands),p)-begin(bands);check(k<nb);
        Z den=Z(p)*p,num=wide(sum)<<32;
        Z paid=up?Z((num+den-1)/den):Z(num/den);
        totals[k]+=paid;full+=paid;
        if(audit)cout<<"pay,"<<code<<','<<p<<','<<paid<<'\n';
    }
    cout<<code;for(int k=0;k<nb&&bands[k]<=P;k++)cout<<','<<totals[k];
    cout<<','<<full<<endl;
    return full;
}
int main(int argc,char**argv){
    check(argc>=5);
    int u=stoi(argv[1]),P=stoi(argv[2]),B0=stoi(argv[3]);
    check(40<=u&&u<=640&&binary_search(begin(bands),end(bands),P)&&(B0==40||B0==12));
    vector<bool> composite(P+1);vector<int> ps;
    for(int p=3;p<=P;p+=2)if(!composite[p]){
        ps.push_back(p);for(int t=3*p;t<=P;t+=2*p)composite[t]=true;
    }
    cout<<"bits,"<<2*K+32<<",ticks,"<<u<<",start,"<<B0<<",cut,"<<C;
    for(int t:bands)if(t<=P)cout<<','<<t;
    cout<<",sum"<<endl;
    for(int i=4;i<argc;i++){
        int j=stoi(argv[i]),h=abs(j);
        bool ok=!j;
        for(int a:{11,13,17,19,23,29,31,37,41,43}){
            ok|=h==a;
            for(int b:{11,13,17,19,23,29,31,37,41,43})ok|=j==a*b&&a<b;
        }
        check(ok);
        if(j>=0)evaluate<true>(h>100?3:R,j,u,B0,P,ps,B0==12);
        else evaluate<false>(R,j,u,B0,P,ps,B0==12);
        cerr<<"code "<<j<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
}
#endif
