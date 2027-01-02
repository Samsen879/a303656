// Here: bash code/splitvariance.sh 0 32
#include "packed.hpp"
#include <chrono>
#include <ctime>
#include <sys/resource.h>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using namespace packed;
using U=Word;
using B=__uint128_t;
static string wide(B x){
    string s;do{s+=char('0'+x%10);x/=10;}while(x);
    return string(s.rbegin(),s.rend());
}
#include "splitrows.hpp"
using Key=pair<U,U>;
static constexpr U unit=1<<18;
static U totient(U n){
    U f=n;
    for(U p=3;p*p<=n;p+=2)if(n%p==0){
        f-=f/p;do{n/=p;}while(n%p==0);
    }
    if(n>1)f-=f/n;
    return f;
}
[[maybe_unused]] static vector<U> factors(U m,U q){
    chk(m%q==0);
    // q is maximal in D. A factor of M/D may be larger than q.
    vector<U> primes{q};
    do{m/=q;}while(m%q==0);
    for(U d=3;d*d<=m;d+=2){
        if(m%d==0){
            primes.push_back(d);
            do{m/=d;}while(m%d==0);
        }
    }
    if(m>1)primes.push_back(m);
    return primes;
}
static constexpr U Z=59049;
[[maybe_unused]] static U infl(U n,const vector<U>& pp){
    U t=Z;
    for(U s:pp)if(n%s==0){
        if(s<=31){chk(t%3==0);t=t/3*4;}
        else t*=2;
    }
    return t;
}
struct Row{U n=0,w=0,ik=0;};
struct Summary{
    B loss=0,lo=0,hi=0,square=0,diag=0,best=0;
    U terms=0,rows=0,nonzero=0,u0=0,v0=0,n0=0;
    B wlo=0,whi=0,wb=0,wsq=0;
    U nu=0,nv=0,nw=0,wpos=0;
    void add(U u,U v,const Row& row,int j){
        U n=row.n;
        U m=u/gcd(u,v)*v,X=U(1)<<j;
        B P=B(u)*v;
        chk(m<X&&m%u==0&&m%v==0&&P<=B(m)*m&&n<=X/m);
        // g=unit*P*center. Evaluate P*(n-center)_+^2 without squaring P.
        B num=B(unit)*X,den;
        if(m<=(U(1)<<(2*j/5))){num*=4;den=5*j*totient(m);}
        else{num*=5;den=4*m;}
        B g=num/den,d=P*unit;
#ifdef CENSUS_VIEW
        chk(j>=38&&j<=43&&P<(B(1)<<56)&&n>0&&n<(1ull<<32));
        chk(g+1<(B(1)<<62)&&d<=(B(-1)/4)/n/n);
#endif
        auto value=[&](B a,bool up)->B{
            if(a>=d*n)return 0;
            B t=d*n*n+(a*a+(up?d-1:0))/d;
            chk(t>=2*n*a);
            return t-2*n*a;
        };
        B a=value(g+(num%den!=0),false),b=value(g,true);
        chk(b>=a&&b-a<=2*n+2&&b<=d*n*n&&hi+b>=hi);
        chk(square+P*n*n>=square&&diag+P*n>=diag);
        hi+=b;lo+=a;diag+=P*n;square+=P*n*n;
        if(b>best){best=b;u0=u;v0=v;n0=n;}
        rows++;terms+=n;nonzero+=g<d*n;
        loss+=b-a;
        // Same expansion at the exact integer scale Z for I. The center
        // multiplied by ZP is j X * (Z I(k))/(2m).
        B w=row.w;
        B top=B(j)*X*row.ik,denom=2*m;
        chk(row.ik>=Z&&B(row.ik)<=B(m)*Z&&w>=n*Z);
        B x=top/denom;
#ifdef CENSUS_VIEW
        chk(w<(B(1)<<63)&&x+1<(B(1)<<62)&&P<=(B(-1)/4)/w/w);
#endif
        chk(w*w<=B(-1)/P&&x+1<(B(1)<<64));
        auto weight=[&](B z,bool up)->B{
            if(z>=w*P)return 0;
            B t=P*w*w,y=(z*z+(up?P-1:0))/P;
            chk(t+y>=t&&t+y>=2*w*z);
            return t+y-2*w*z;
        };
        B l=weight(x+(top%denom!=0),false),h=weight(x,true);
        chk(h>=l&&h-l<=2*w+2&&h<=P*w*w&&whi+h>=whi);
        chk(wsq+P*w*w>=wsq);
        wlo+=l;whi+=h;wsq+=P*w*w;wpos+=x<P*w;
        if(h>wb){wb=h;nu=u;nv=v;nw=n;}
    }
    void save(int j,int i,U positions,U rare)const{
        cout<<j<<" "<<i<<" "<<positions<<" "<<rare<<" "<<terms<<" "<<rows<<" "<<nonzero
            <<" "<<wide(diag)<<" "<<wide(square)<<" "<<wide(lo)<<" "<<wide(hi)
            <<" "<<wide(best)<<" "<<u0<<" "<<v0<<" "<<n0
            <<" "<<wpos<<" "<<wide(wsq)<<" "<<wide(wlo)<<" "<<wide(whi)
            <<" "<<wide(wb)<<" "<<nu<<" "<<nv<<" "<<nw<<"\n";
        chk(hi-lo==loss&&loss<=2*(terms+rows));
    }
};
#ifdef ROWCLIP
#include "rowclip.hpp"
#endif
#ifndef CENSUS_VIEW
struct Counts{
    int j=0;
    U positions=0,rare=0,terms=0;
    map<Key,Row> cnt;
    void put(const Entry&e){
        chk(e.p>>j==1);
        positions++;
        U M=e.p>>1;
        if(!SplitRows::large_cube(B(e.a)*e.b,M))return;
        chk(M%e.a==0&&M%e.b==0);
        rare++;
        auto p=SplitRows::divs(e.a),t=SplitRows::divs(e.b);
        const auto pp=factors(M,e.q);
        for(U x:p)for(U y:t)if(SplitRows::large_cube(B(x)*y,M)){
            auto& row=cnt[{x,y}];
            U c=gcd(x,y),k=x/c*(y/c);
            U val=infl(M/c,pp),base=infl(k,pp);
            chk((!row.ik||row.ik==base)&&row.w+val>row.w);
            ++row.n;row.w+=val;row.ik=base;
            ++terms;
        }
    }
    void save()const{
        Summary all[3];
#ifdef ROWCLIP
        rc::Group extra[2];
#endif
        for(auto& a:cnt){
            auto [x,y]=a.first;
            U m=x/gcd(x,y)*y;
            int i=m<=(U(1)<<(2*j/5))?1:2;
            all[0].add(x,y,a.second,j);
#ifdef ROWCLIP
            extra[a.second.n>1].add(x,y,a.second.n,j);
#endif
            all[i].add(x,y,a.second,j);
        }
        chk(all[0].terms==terms);
        for(int i=0;i<3;i++)all[i].save(j,i,positions,rare);
        cout.flush();
#ifdef ROWCLIP
        for(int i=0;i<2;i++)extra[i].save(j,i);
        clips.flush();chk(bool(clips));
#endif
    }
};
int main(int argc,char**argv){
#ifdef ROWCLIP
    chk(argc==4);clips.open(argv[3]);chk(bool(clips));
#else
    chk(argc==3);
#endif
    int a=stoi(argv[1]),b=stoi(argv[2]);
    chk(0<=a&&a<b&&b<=256&&!(a&(a-1))&&!(b&(b-1)));
    auto start=chrono::steady_clock::now();
    for(int t=a;t<b;){
        int u=max(1,t*2);
        Counts z[39];
        for(int k=t;k<u;k++){
            Reader in(path(".work/p",k));
            chk(in.head.lo==border(k)&&in.head.hi==border(k+1));
            for(int s=0;s<packed::count;s++){
                in.start(s);
                while(in.left){
                    Entry e=in.next();
                    int j=63-__builtin_clzll(e.p);
                    chk(j>=23&&j<=38);
                    z[j].j=j;z[j].put(e);
                }
            }
            if(k%8==7)cerr<<"block "<<k<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<"\n";
        }
        for(auto& h:z)if(h.j)h.save();
        t=u;
    }
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" rss "<<ru.ru_maxrss<<"\n";
}
#endif
