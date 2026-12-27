// From here: bash code/selector.sh 3 13
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <sys/resource.h>
#include <vector>
using namespace std;
using U=uint64_t;
using T=__uint128_t;
using I=__int128_t;
constexpr U S=1ull<<61,W=1ull<<38; // S^2/W = 2^84
constexpr int L[]={3,5,7,11,13,17,19,23,29};
void test(bool x,int l){if(!x)throw logic_error("selector check "+to_string(l));}
#define check(x) test((x),__LINE__)
T plusT(T x,T y){T z;check(!__builtin_add_overflow(x,y,&z));return z;}
T mul(T x,T y){T z;check(!__builtin_mul_overflow(x,y,&z));return z;}
U small(T x){check(x<=UINT64_MAX);return U(x);}
T up(T x,T d){return x?1+(x-1)/d:0;}
U root(T x){
    // Floating point only supplies a hint; certify on integers.
    check(x<(T(1)<<126));
    U a=sqrtl((long double)x);
    while(a&&T(a-1)*(a-1)>=x)--a;
    while(T(a)*a<x)++a;
    check(T(a)*a>=x&&(!a||T(a-1)*(a-1)<x));
    return a;
}
U powm(U x,U y,U p){
    U z=1;
    while(y){if(y%2)z=T(z)*x%p;x=T(x)*x%p;y/=2;}
    return z;
}
string dec(I x){
    if(x<0)return "-"+dec(-x);
    string s;do{s.push_back(char('0'+x%10));x/=10;}while(x);
    reverse(s.begin(),s.end());return s;
}
struct Dir{U top; unsigned cap,a,b;};
struct Row{
    U p,q,h,g,n,D,m,l,r,mask=0;
    array<Dir,9> theta{};
#ifdef REDUCE_ZERO_TOP
    Dir topdir{};
#endif
    U Z,B,C,Fh,Fg,Fn;
    T diag,lin;
    bool on[4]{};
    Row(U p,U q,U h,U g):p(p),q(q),h(h),g(g){
        check(7<=p&&p<(1ull<<42)&&q<=31&&h&&g&&p%4==3);
        U P=p-1;check(!(P/2%h)&&!(P/2%g));
        n=gcd(h,g);D=h/n*g;
        m=h;l=g;while(m%q==0)m/=q;while(l%q==0)l/=q;
        r=lcm(m,l);check(D%q==0&&r<D);
        U a=P/h,b=P/g,c=P/D;
        T N=T(a)*b,e=a+b+c-3;check(N>e);
        U rt=root(T(p)<<20);check((T(rt)*rt)>(T(p)<<20));
        U E=min<T>(min(h,g),((T(p-2)+e)*1024+(N-1-e)*rt)/(1024*N));
        T J=T(D)*n;
        Z=small(up(S,D));
        B=small(up(T(S)*E,J));
        C=small(up(T(S)*rt,1024*J));
        T low=T(S)*(rt-1025)/(1024*J);
        Fh=small(low*h/P);Fg=small(low*g/P);Fn=small(low*n/P);
        diag=mul(T(Z)*Z,D/n);lin=up(mul(T(Z)*Z,E),T(n)*n);
        for(int o=0;o<4;o++)on[o]=T(powm(3,D*(o/2),p))*powm(5,D*(o%2),p)%p==P;
        U rest=r;
        for(int k=0;k<9;k++)if(rest%L[k]==0){
            mask|=1<<k;
            U power=1,v=1;
            do{power*=L[k];rest/=L[k];if(power<=4096)v=power;}while(rest%L[k]==0);
            U A=powm(9,D/v,p),B0=powm(25,D/v,p);
            bool flip=(D/g)%L[k]==0;
            U x=flip?A:B0,y=flip?B0:A;
            U i=0,z=1;
            for(;i<v&&z!=y;i++)z=T(z)*x%p;
            check(i<v&&z==y);
            theta[k]={power,unsigned(v),unsigned(flip?i:1),unsigned(flip?1:i)};
        }
        check(rest==1);
#ifdef REDUCE_ZERO_TOP
        U Q=D/r,v=q;
        while(v*q<=4096&&Q%(v*q)==0)v*=q;
        check(Q%v==0);
        U A=powm(9,D/v,p),B0=powm(25,D/v,p);
        bool flip=(D/g)%q==0;
        U x=flip?A:B0,y=flip?B0:A,i=0,z=1;
        for(;i<v&&z!=y;i++)z=T(z)*x%p;
        check(i<v&&z==y);
        topdir={Q,unsigned(v),unsigned(flip?i:1),unsigned(flip?1:i)};
#endif
    }
    T second(T uv)const{return plusT(diag,mul(lin,uv));}
};
struct Edge{
    I a,b,c,d; // 00,01,10,11
};
T scale[10];
struct Counts{U pairs=0,uncertain=0,dshort=0,flat=0;};
Edge pairfee(const Row& x,const Row& y,Counts &t){
    t.pairs++;
    U u=gcd(x.m,y.m),v=gcd(x.l,y.l),d=gcd(x.r,y.r);
    U w1=gcd(u*(x.D/x.h),v*(x.D/x.g));
    U w2=gcd(u*(y.D/y.h),v*(y.D/y.g));
    // w_i divides d because u | h_i, v | g_i and the two coindices are coprime.
    check(d%w1==0&&d%w2==0);
    U lo=1,hi=1;
    if(x.p==y.p)lo=hi=d;
    else{
        unsigned mask=x.mask&y.mask;
        while(mask){
            int j=__builtin_ctz(mask);mask&=mask-1;
            auto a=x.theta[j],b=y.theta[j];
            U den=min(a.cap,b.cap);
            U z=gcd(den,U(abs(int(a.a*b.b)-int(a.b*b.a))));
            lo*=z;
            hi*=z==den?min(a.top,b.top):z;
        }
    }
    hi=gcd(hi,gcd(w1,w2));
    check(lo&&hi%lo==0&&d%hi==0);
    t.uncertain+=hi>lo;
    t.dshort+=lcm(u,v)<d;
    t.flat+=d==1;
    T uv=T(u)*v;
    auto mixed=[&](const Row& a,const Row& b,U w){
        T v0=plusT(b.B,T(w-1)*b.C);
        T loss=plusT(T(gcd(v,a.D/a.h)-1)*b.Fh,T(gcd(u,a.D/a.g)-1)*b.Fg);
        loss=plusT(loss,T(lo-1)*b.Fn);
        check(v0>=loss);
        return mul(a.Z,v0-loss);
    };
    T a=mul(T(x.Z)*y.Z,hi),b=mixed(x,y,w1),c=mixed(y,x,w2);
#ifdef REDUCE_ZERO_TOP
    if(x.p!=y.p){
        // Distinct zero witnesses. Keep diagonal, discount both overlaps.
        Dir l=x.topdir,r=y.topdir;
        U den=min(l.cap,r.cap);
        U low=gcd(den,U(abs(int(l.a*r.b)-int(l.b*r.a))));
        check(x.q==y.q&&low&&l.top%low==0&&r.top%low==0);
        a-=a/(l.top/low);
        a-=a/(r.top/low);
    }
#endif
    T f=plusT(T(x.B)*y.B,mul(T(x.C)*y.C,uv-1));
    T g=T(root(x.second(uv)))*root(y.second(uv));
    T l=min(f,g);
    T m=scale[__builtin_popcount(x.mask|y.mask)];
    auto lift=[&](T z){
        T val=up(z,W);check(val<(T(1)<<(x.p<10000000?87:70)));
        return I(val*m);
    };
    return {lift(a),lift(b),lift(c),lift(l)};
}
struct Price{
    I ref=0,all=0,edge=0;
    vector<I> star0,star1,change,pos;
    Price(int n):star0(n),star1(n),change(n),pos(n){}
    void one(bool on,int i,Edge e){
        I a=on?e.a:e.d,b=e.d;
        ref+=a;edge+=max(a,b);all+=b;
        star0[i]+=a;star1[i]+=b;change[i]+=b-a;
    }
    void two(bool xi,bool yj,int i,int j,Edge e){
        // Inactive zero has zero profit. Duplicate strategy 1 for it.
        I a=xi?(yj?e.a:e.b):(yj?e.c:e.d),b=xi?e.b:e.d,c=yj?e.c:e.d,d=e.d;
        ref+=2*a;all+=2*d;edge+=2*max(max(a,b),max(c,d));
        star0[i]+=max(a,b);star1[i]+=max(c,d);
        star0[j]+=max(a,c);star1[j]+=max(b,d);
        change[i]+=2*(c-a);change[j]+=2*(b-a);
        I residual=max(I(0),a+d-b-c);
        pos[i]+=residual;pos[j]+=residual;
    }
    void output()const{
        I star=0,dual=ref;int posnum=0;
        for(size_t i=0;i<change.size();i++){
            star+=max(star0[i],star1[i]);I d=change[i]+pos[i];
            if(d>0){dual+=d;posnum++;}
        }
        check(max(ref,all)<=min(edge,min(star,dual))&&star<=edge);
        cout<<','<<dec(all)<<','<<dec(ref)<<','<<dec(edge)<<','<<dec(star)<<','<<dec(dual)<<','<<posnum;
    }
};
void block(const vector<Row>& v,bool detail){
    check(!v.empty()&&v.size()<=65536);int n=v.size();check(v[0].p>=10000000||n<=100);
    vector<Price> z(4,Price(n));Counts t;
    for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
        Edge e=pairfee(v[i],v[j],t);
        if(detail)cout<<"edge,"<<v[i].p<<','<<v[j].p<<','<<dec(e.a)<<','<<dec(e.b)<<','<<dec(e.c)<<','<<dec(e.d)<<'\n';
        for(int a=0;a<4;a++){
            if(i==j)z[a].one(v[i].on[a],i,e);
            else z[a].two(v[i].on[a],v[j].on[a],i,j,e);
        }
    }
    cout<<"row,"<<v[0].q<<','<<n<<','<<t.pairs<<','<<t.uncertain<<','<<t.dshort<<','<<t.flat;
    for(auto &s:z)s.output();
    cout<<endl;
}
#ifndef SELECTOR_LIBRARY
int main(int argc,char**argv){
    check(argc==3||argc==4);
    rlimit lim{768ull<<20,768ull<<20};check(!setrlimit(RLIMIT_AS,&lim));
    int lo=atoi(argv[1]),hi=atoi(argv[2]);
    for(int i=0;i<=9;i++){
        scale[i]=1;
        for(int j=0;j<10;j++)scale[i]*=(j<=i?4:3);
    }
    unsigned long long p,q,h,g;
    vector<Row> v;
    U last=0;
    while(scanf("%llu,%llu,%llu,%llu",&p,&q,&h,&g)==4){
        if(q<U(lo)||q>U(hi))continue;
        if(!v.empty()&&q!=v.back().q){block(v,argc==4);v.clear();}
        check(q>=last&&(v.empty()||p>v.back().p));
        v.emplace_back(p,q,h,g);
        last=q;
    }
    check(!v.empty()&&feof(stdin));
    block(v,argc==4);
}
#endif
