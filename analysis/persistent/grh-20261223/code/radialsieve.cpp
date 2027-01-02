// Here: bash code/radialsieve.sh 1 (indices 1 through 7). See RADIAL.md.
#include <algorithm>
#include <array>
#include <ctime>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
using D=unsigned __int128;
#ifdef MEAN_TRIAL
constexpr int R=105, countD=28;
#else
constexpr int R=15015, countD=28;
#endif
constexpr U unit=U(1)<<52;
static string show(D n){
    string s;do{s+=char('0'+(n%10));n/=10;}while(n);
    reverse(s.begin(),s.end());return s;
}
static void check(bool x){if(!x)throw logic_error("radialsieve range");}
static int bits(int p,int u){
    mpz_class v;mpz_ui_pow_ui(v.get_mpz_t(),p,u);
    return int(mpz_sizeinbase(v.get_mpz_t(),2));
}
struct Block{
    int W,cells,n;
    vector<int> cls,perm;
    vector<U> t,g,y;
    Block(int W,int n):W(W),n(n){
        for(int d=1;d<2*countD;d+=2){
            int c=gcd(R/W,d);
            if(find(cls.begin(),cls.end(),c)==cls.end())cls.push_back(c);
        }
        cells=W*int(cls.size());
        t.resize((n+1)*cells);g.resize(t.size());perm.resize(cells);y.resize(cells);
    }
    int id(int x,int c)const{
        auto a=find(cls.begin(),cls.end(),gcd(c,R/W));
        if(a==cls.end())return -1;
        return W*int(a-cls.begin())+x%W;
    }
    void project(const Block& old,int ell){
        check(W*ell==old.W&&old.n>=n);
        for(int j=0;j<old.cells;j++){
            int x=j%old.W;
            int h=id(x,old.cls[j/old.W]*(x%ell==0?ell:1));
            if(h<0)continue;
            for(int i=0;i<=n;i++)t[i*cells+h]=max(t[i*cells+h],old.t[i*old.cells+j]);
        }
    }
    // h is the largest index any subsequent prime or current top needs.
    void refine(int p,int b,int h){
        check(0<=h&&h<=n);n=h;
        U m=*max_element(t.begin(),t.begin()+cells);
        check(m<(U(1)<<61));
        for(int j=0;j<cells;j++){
            perm[j]=(j/W)*W+U(p)*(j%W)%W;
            g[j]=(m+p-2)/(p-1);
        }
        for(D c=1;c<(D(1)<<54);c*=p){
            for(int j=0;j<cells;j++){
                int l=perm[j];
                y[j]=(t[l]+g[l]+p-1)/p;
            }
            copy(y.begin(),y.end(),g.begin());
        }
        for(int i=1;i<=min(n,b);i++)copy_n(g.begin(),cells,g.begin()+i*cells);
        for(int i=b+1;i<=n;i++){
            int I=i*cells,J=(i-b)*cells;
            for(int j=0;j<cells;j++){
                int l=J+perm[j];
                g[I+j]=(t[l]+g[l]+p-1)/p;
            }
        }
    }
    U top(int i,int j,int b,int p)const{
        if(i<=b)return g[j];
        check(i-b<=n);
        int l=(i-b)*cells+perm[j];
        return (t[l]+g[l]+p-1)/p;
    }
    void advance(int p){
        int m=(n+1)*cells;
#ifdef RADIAL_MEAN
        if(R%p==0){
            check(W==R&&p<=13);
            for(int j=0;j<m;j++)t[j]+=(j%p? (4*g[j]+2)/3:g[j]);
            return;
        }
#endif
        if(p<=31)for(int j=0;j<m;j++)t[j]+=(4*g[j]+2)/3;
        else for(int j=0;j<m;j++)t[j]+=2*g[j];
    }
};
#ifdef RADIAL_MEAN
#include "radialmean.hpp"
#endif
int main(int argc,char**argv){
    check(argc==3);
    int s=stoi(argv[1]),small=stoi(argv[2]);
    check(1<=s&&s<=7&&(small==0||small==1));
    int Q=small?137:30000000,u=small?3:20,L=small?9:40;
    array<int,4> cuts=small?array<int,4>{13,17,23,31}:array<int,4>{2500,50000,1300000,7000000};
    array<int,4> lost{13,11,7,5};
#ifdef RADIAL_MEAN
    check(s>=4&&bool(small)==(R==105));
    if(small){cuts={31,43,109,1000};lost={7,5,3,1};}
#endif
    array<int,countD> floors{};
    for(int i=0;i<countD;i++)floors[i]=L*u-bits(2*i+1,u)+1;
    Block a(R,L*u);
    for(int x=0;x<R;x++){
        bool z=x%3==0,w=x%5==1||x%5==3;
        int k=s%4;
        bool active=k==1?w:k==2?z:k==3?(w!=z):false;
        constexpr U halfUpper=(unit*2501+4999)/5000;
        U price=active?unit:(s>3?halfUpper:0);
        a.t[x]=(gcd(2*x+1,R)==1?price:0);
    }
    array<D,countD> sum{};
#ifdef RADIAL_TWIN
    array<D,countD> diag{},other{};
#endif
    vector<bool> comp(Q+1);
    int stage=0,count=0,used=0;U ops=0;
    for(int p=3;p<=Q;p+=2)if(!comp[p]){
        if(p<=Q/p)for(int f=p*p;f<=Q;f+=2*p)comp[f]=true;
        int b=bits(p,u),h=max(0,L*u-b);
        while(stage<4&&p>cuts[stage]){
            cerr<<count<<" primes to "<<cuts[stage]<<" cells "<<a.cells<<" ops "<<ops
                      <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<"\n";
            int ell=lost[stage++];check(a.W%ell==0);
            Block next(a.W/ell,h);
            next.project(a,ell);a=move(next);
        }
        count++;ops+=U(h+1)*a.cells;
        a.refine(p,b,h);
        if(p>97){
            used++;
            for(int i=0;i<countD;i++){
                int d=2*i+1,j=a.id(d,d);check(j>=0);
                D x=a.top(floors[i],j,b,p);
                D v=x*x;check(sum[i]+v>=sum[i]);sum[i]+=v;
#ifdef RADIAL_TWIN
                D w=(x<<32), y=(w+p-2)/(p-1);
                check(diag[i]+y>=diag[i]);diag[i]+=y;
                D z=(y+p-1)/p;
                check(other[i]+z>=other[i]);other[i]+=z;
#endif
            }
        }
        a.advance(p);
#ifdef RADIAL_MEAN
        if(p==(small?23:97))subtract_extra(a,s,u,small);
#endif
    }
    cerr<<"end "<<Q<<" cells "<<a.cells<<" ops "<<ops<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<"\n";
    cout<<"# "<<s<<" "<<Q<<" "<<u<<" "<<L<<" "<<R<<" "<<count<<" "<<used<<" "<<unit<<" "<<ops;
    for(int z:cuts)cout<<" "<<z;
    cout<<"\nd,i,numerator,terminal";
#ifdef RADIAL_TWIN
    cout<<",diag,other";
#endif
    cout<<"\n";
    for(int i=0;i<countD;i++){
        int d=2*i+1;U m=0;
        for(int j=0;j<a.W;j++)if(gcd(j,a.W)==gcd(d,a.W)){
            int l=a.id(j,d);check(l>=0);m=max(m,a.t[l]);
        }
        check(m<(U(1)<<61));
        cout<<d<<","<<floors[i]<<","<<show(sum[i])<<","<<m;
#ifdef RADIAL_TWIN
        cout<<","<<show(diag[i])<<","<<show(other[i]);
#endif
        cout<<"\n";
    }
}
