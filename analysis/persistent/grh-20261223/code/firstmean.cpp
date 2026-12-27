// Here: bash code/firstmean.sh 255255 12 30000000 16
// Single-label harmonic column with discounts certified by initial products.
#include <algorithm>
#include <cstdint>
#include <ctime>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
#ifdef BYSLICE
#include "nonzeroparts.hpp"
__uint128_t bands[31];
#endif
using namespace std;
using U=uint64_t;
using B=__uint128_t;
using Z=mpz_class;
using F=mpq_class;
constexpr U unit=U(1)<<52;
int R,u,Q,L;
bool toy;
int N;
void check(bool b){if(!b)throw logic_error("initial mean");}
Z wide(B x){return (Z(U(x>>64))<<64)+U(x);}
U narrow(const Z& x){check(x>=0&&mpz_fits_ulong_p(x.get_mpz_t()));return x.get_ui();}
U down(F x){return narrow((x.get_num()*unit)/x.get_den());}
U up(F x){return narrow((x.get_num()*unit+x.get_den()-1)/x.get_den());}
U add(U a,U b){U t;check(!__builtin_add_overflow(a,b,&t));return t;}
F frac(U a,U b){F x(a,b);x.canonicalize();return x;}
const F base=frac(5001,10000);
int step(int l){
    Z p;mpz_ui_pow_ui(p.get_mpz_t(),l,u);
    return int(mpz_sizeinbase(p.get_mpz_t(),2));
}
struct Grid{
    int r;
    vector<U> a,g;
    vector<int> perm;
    Grid(int m):r(m),a((N+1)*r),g(a.size()),perm(r){}
    void project(int l){
        check(r%l==0&&l>2);
        int h=r/l;
        Grid z(h);
        for(int j=0;j<=N;j++)for(int k=0;k<r;k++){
            if(k%l==0)continue;
            U& b=z.a[h*j+k%h];b=max(b,a[r*j+k]);
        }
        *this=move(z);
    }
    void update(int l){
        int b=step(l);
        U mx=*max_element(a.begin(),a.begin()+r);
        check(mx<(U(1)<<61));
        vector<U> z(r);
        for(int j=0;j<r;j++){
            perm[j]=U(j)*l%r;
            g[j]=(mx+l-2)/(l-1);
        }
        for(B p=1;p<(B(1)<<54);p*=l){
            for(int j=0;j<r;j++){
                int t=perm[j];
                z[j]=(a[t]+g[t]+l-1)/l;
            }
            copy(z.begin(),z.end(),g.begin());
        }
        for(int j=1;j<=min(b,N);j++)copy_n(g.begin(),r,g.begin()+r*j);
        for(int j=b+1;j<=N;j++){
            int line=r*j,fr=r*(j-b);
            for(int k=0;k<r;k++){
                int t=fr+perm[k];
                g[line+k]=(a[t]+g[t]+l-1)/l;
            }
        }
        if(l<=31){
            for(size_t i=0;i<a.size();i++)a[i]+=(4*g[i]+2)/3;
        }else for(size_t i=0;i<a.size();i++)a[i]+=2*g[i];
    }
    // Subtract only complete products of the primes through 97. The rounding of
    // each subtracted term goes down. Higher thresholds then take prefix minima.
    void discount(const vector<int>& primes){
        check(r==R&&primes.back()==97);
        int size=(1<<L),lim=min(N,L*(u+1));
        vector<U> loss(r*(lim+1));
        vector<int> allowed(r);
        for(int x=0;x<r;x++)allowed[x]=gcd(2*x+1,r)==1;
        vector<pair<int,int>> powers;
        U visits=0,tak=0;
        for(int d=3;d<size;d+=2){
            int n=d,s=0;
            powers.clear();
            for(int l:primes)if(n%l==0){
                int v=1;
                while(n%l==0){n/=l;v*=l;s+=step(l);}
                powers.emplace_back(l,v);
                if(n==1)break;
            }
            if(n!=1)continue;
            visits++;
            F cost=base,inflation=1;
            U e=1;
            for(size_t i=0;i<powers.size();i++){
                auto [l,f]=powers[i];e*=f;
                inflation*=l<=31?frac(4,3):frac(2,1);
                bool small=i+1<powers.size()&&powers[i+1].first<=31;
                F shared=base*(small?frac(866026,1000000):frac(707107,1000000));
                F point=(frac(1,2)+frac(84,1000000)*e*e)/inflation;
                F bound=max(point,shared);
                if(bound<cost)cost=bound;
            }
            check(e==U(d)&&s<=L*(u+1));
            U z=down((base-cost)*inflation/d);
            if(!z)continue;
            tak++;
            if(toy)cout<<"discount,"<<d<<','<<min(s,N)<<','<<z<<'\n';
            U* row=loss.data()+r*min(s,N);
            int stride=d%r,y=0;
            for(int j=0;j<r;j++){
                if(allowed[y])row[j]=add(row[j],z);
                y+=stride;if(y>=r)y-=r;
            }
        }
        cout<<"covered,"<<visits<<','<<tak<<'\n';
        for(int i=lim-1;i>=0;i--){
            int t=i*r;
            for(int j=0;j<r;j++)loss[t+j]=add(loss[t+j],loss[t+r+j]);
        }
        for(size_t i=0;i<loss.size();i++){
            check(loss[i]<=a[i]);a[i]-=loss[i];
        }
        for(size_t i=r;i<a.size();i++)a[i]=min(a[i],a[i-r]);
    }
};
int main(int argc,char **argv){
    check(argc==5||argc==6);
    R=stoi(argv[1]);u=stoi(argv[2]);Q=stoi(argv[3]);L=stoi(argv[4]);
    toy=argc==6;
    check((R==105||R==15015||R==255255)&&u>0&&u<=16&&Q>=101&&Q<=30000000&&L>=5&&L<=20);
    N=(toy?12:38)*u;
    Grid x(R);
    for(int j=0;j<R;j++)if(gcd(2*j+1,R)==1)x.a[j]=up(base);
    vector<bool> co(Q+1);
    vector<int> primes;
    int ct=0;B sum=0;
    cout<<"setup,"<<R<<','<<u<<','<<Q<<','<<L<<','<<N<<','<<unit<<endl;
    auto report=[&](int p){
        cout<<"cut,"<<p<<','<<x.r<<','<<ct<<','<<wide(sum)<<','<<x.a[1]<<endl;
        cerr<<"q "<<p<<" cells "<<x.r<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    };
    for(int l=3;l<=Q;l+=2)if(!co[l]){
        if(l<=Q/l)for(int j=l*l;j<=Q;j+=2*l)co[j]=true;
        const int lim[]={251,2500,50000,1300000,7000000,17000000};
        const int pr[]={17,13,11,7,5,3};
        for(int i=0;i<6;i++)if(x.r%pr[i]==0&&l>lim[i]){
            report(l);x.project(pr[i]);
        }
        x.update(l);ct++;
        if(l<=97)primes.push_back(l);
        if(l==97){
            x.discount(primes);
            report(97);
        }
        if(l>97){
            U v=x.g[x.r*N+1%x.r];
            check(v<(U(1)<<61));
            check(!__builtin_add_overflow(sum,B(v)*v,&sum));
#ifdef BYSLICE
            bands[part(l)]+=B(v)*v;
#endif
        }
        if(toy){
            for(int i=0;i<=N;i++)for(int j=0;j<x.r;j++)
                cout<<"step,"<<l<<','<<i<<','<<j<<','<<x.a[i*x.r+j]<<','<<x.g[i*x.r+j]<<'\n';
        }
    }
    U bound=0;
    for(int j=0;j<x.r;j++)if(gcd(j,x.r)==1)bound=max(bound,x.a[j]);
    cout<<"total,"<<ct<<','<<wide(sum)<<','<<bound<<endl;
#ifdef BYSLICE
    for(int i=0;i<=30;i++) cout<<"slice,"<<i<<','<<cutpoints[i]<<','<<wide(bands[i])<<'\n';
#endif
    cerr<<"total cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
