// Here: bash code/twomarks.sh 56 4 401
// Upper dynamic program. m=M includes every tau >= 2^M; scale by tau.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <sstream>
#include <vector>
using namespace std;
using U=uint64_t;
using B=__uint128_t;
using Z=mpz_class;
using F=mpq_class;
using V=vector<U>;
constexpr int M=23,Q=1<<24,R=15015,H=48,C=58;
constexpr U S=U(1)<<H,T=U(1)<<C,LIM=S*2048;
#ifdef SHIFTCRT
constexpr int seg=256,one=4096;
#else
constexpr int seg=512,one=4096;
#endif
#ifndef BETAMAX
#define BETAMAX 1000
#endif
constexpr int cap=BETAMAX;
static_assert(cap>=1&&cap<=1000);
int J,u,start,N,L,A;
#ifdef SHIFTCRT
int need;
#endif
bool tiny=false;
array<array<int,4>,R+1> bet;
vector<pair<int,int>> rates;
#ifdef SIGN10
constexpr int extra=SIGN10;
int multiplier[24];
V zero_move;
#endif
int rate(int p){
    if(p<start)return 0;
    if(start!=101)return 1000;
    auto it=upper_bound(rates.begin(),rates.end(),pair{p,2001});
    if(it==rates.begin())throw logic_error("missing rate");
    return prev(it)->second;
}
vector<U> thresh;
V W,G,H1;
#ifdef COUPLE
constexpr int vertices=4;
int coeffs[128];
#else
constexpr int vertices=3;
#endif
#if defined(BOOST) && defined(COUPLE)
constexpr int colors=8;
#elif defined(COUPLE)
constexpr int colors=4;
#elif defined(BOOST)
constexpr int colors=6;
#else
constexpr int colors=3;
#endif
array<V,colors> answer;
#ifdef SHIFTCRT
void check(bool b,int loc=__builtin_LINE()){if(!b)throw logic_error("two marks "+to_string(loc));}
#else
void check(bool b){if(!b)throw logic_error("two marks");}
#endif
U ceilq(U x,U y){return x/y+bool(x%y);}
U ceilw(B x,U y){return U((x+y-1)/y);}
U grouped(U x,U y){return (B(x)*y+T-1)>>C;}
Z wide(B x){return (Z(U(x>>64))<<64)+U(x);}
Z ceilz(const Z& x,const Z& y){Z f;check(x>=0&&y>0);mpz_cdiv_q(f.get_mpz_t(),x.get_mpz_t(),y.get_mpz_t());return f;}
U narrow(const Z& x){check(mpz_fits_ulong_p(x.get_mpz_t()));return x.get_ui();}
U upper(const F& x,U scale){return narrow(ceilz(x.get_num()*scale,x.get_den()));}
U lower(const F& x,U scale){check(x>=0);return narrow(x.get_num()*scale/x.get_den());}
F frac(U x,U y){check(y>0);F r(x,y);r.canonicalize();return r;}
#ifdef HALFGRID
bool half_phase=false;
F scaled_mass(int m){return half_phase?frac(U(3)<<m,2):F(U(1)<<m);}
#else
U scaled_mass(int m){return U(1)<<m;}
#endif
U floorlog(U x){check(x>0);return 63-__builtin_clzll(x);}
int length(U d){
    auto it=lower_bound(thresh.begin(),thresh.end(),d);
    return min(N,int(it-thresh.begin()));
}
void thresholds(){
    for(int i=0;i<=N;i++){
        Z x=Z(1)<<i,z;mpz_root(z.get_mpz_t(),x.get_mpz_t(),u);
        thresh.push_back(mpz_fits_ulong_p(z.get_mpz_t())?z.get_ui():UINT64_MAX);
    }
    check(thresh[0]==1);
}
struct Group{
    int lo,hi,b,count;U sum;
#ifdef SHIFTCRT
    U survival=0;
#endif
};
#ifdef SLOPE
#ifdef BOOST
#include "bonus.hpp"
#ifdef SHIFTCRT
#include "offset.hpp"
#endif
#endif
int oldtag(int p){
    constexpr int cut[]={31,47,67,97,151,199,251,397,499,601,997,1999,
                         4999,9973,20000,100000,1000000,5000000};
    return int(lower_bound(begin(cut),end(cut),p)-begin(cut));
}
#ifdef OLDSHIFT
int oldcount(int p){
    constexpr int ks[]={0,1,1,2,2,2,3,3,4,4,5,6,6,0,0,0,0,0,0};
    return ks[oldtag(p)];
}
#endif
#ifdef COMBINED
F sigma(int p){
    constexpr int price[]={0,42,82,130,183,256,330,433,620,830,1150,1400,
                           1800,2500,3500,5000,8000,15000,30000};
    return frac(price[oldtag(p)],1000);
}
F wgt(int p){
    return p<101?frac(5,2):p<401?frac(91,50):p<1001?frac(29,20):p<3001?frac(4,3):p<9974?frac(6,5):frac(23,20);
}
#elif defined(REPRICE)
F sigma(int p){
    constexpr int price[]={0,65,133,220,320,445,600,895,1190,1280,1600,1600,
                           1800,2500,3500,5000,8000,15000,30000};
    return frac(price[oldtag(p)],1000);
}
F wgt(int p){
    return p<101?frac(5,2):p<401?frac(163,100):p<1001?frac(13,10):p<3001?frac(6,5):p<9974?frac(113,100):frac(11,10);
}
#else
F sigma(int p){
    constexpr int price[]={0,22,38,74,108,180,253,394,510,720,1100,1400,
                           1800,2500,3500,5000,8000,15000,30000};
    return frac(price[oldtag(p)],1000);
}
F wgt(int p){
    return p<101?F(6):p<401?frac(12,5):p<1001?frac(3,2):p<3001?frac(4,3):p<9974?frac(6,5):frac(23,20);
}
#endif
#else
int oldtag(int p){
    constexpr int cut[]={31,47,67,97,151,199,251,397,499,601,997,1999};
    return int(lower_bound(begin(cut),end(cut),p)-begin(cut));
}
F sigma(int p){
    constexpr int price[]={0,7,12,25,45,75,115,200,330,500,800,1000,1000};
    return frac(price[oldtag(p)],1000);
}
F wgt(int p){return p<=97?F(11):p<401?F(2):frac(5,4);}
#endif
vector<Group> primes(){
    vector<Group> out;
    vector<bool> co(Q);int count=0;
    for(int p=3;p<Q;p+=2)if(!co[p]){
        if(p<Q/p)for(int i=p*p;i<Q;i+=p+p)co[i]=true;
        if(p<=13)continue;
        if(tiny&&p>521)break;
        int b=length(p);
        #ifdef SHIFTCRT
        check(b>0&&b<=N&&b==int(lower_bound(thresh.begin(),thresh.end(),U(p))-thresh.begin()));
#else
        check(b>0&&u*24<=N);
#endif
        U s=ceilq(T,p);
        if(out.empty()||out.back().lo<307||out.back().b!=b||out.back().sum+s>T/128||
#ifdef SLOPE
           (p>=3001&&out.back().lo<3001)||
#ifdef BOOST
           bonus(p)!=bonus(out.back().lo)||
#ifdef SHIFTCRT
           intercept(p)!=intercept(out.back().lo)||
#endif
#endif
#endif
           oldtag(p)!=oldtag(out.back().lo)||rate(p)!=rate(out.back().lo)||(p>=start&&out.back().lo<start)){
            out.push_back({p,p,b,0,0});
        }
        auto&g=out.back();g.hi=p;g.sum+=s;g.count++;
#ifdef SHIFTCRT
        g.survival=min(g.sum,ceilw(B(g.survival)*(p-1)+T,p));
#endif
        if(p>97)count++;
    }
    if(!tiny)check(count==1077846);
    for(auto&g:out)check(g.count==1||g.sum<=T/128);
    return out;
}
// Scaled upper maximization on chords of r=1/(1-h), h in [0,1/2].
U gain(U d,U cost,int x){
    if(d==0)return 0;
    if(x>=one/2||cost==0)return 2*d;
    U best=d;
    for(int l=0;l<one/2;l+=seg){
        int h=l+seg;
        if(h<=x){best=max(best,ceilw(B(d)*one,one-h));continue;}
        U a=ceilw(B(d)*one,one-l),b=ceilw(B(d)*one,U(one-l)*(one-h));
        U t=max(0,l-x),y=h-x;
        // b(y'-l) - cost*(y'-x)_+^2
        if(b>=2*cost*y)best=max(best,a+b*seg-cost*y*y);
        else if(b<=2*cost*t){
            if(B(cost)*t*t<a)best=max(best,a-cost*t*t);
        }else{
            U q=b/(4*cost),r=b%(4*cost);
            U sq=b*q+U((B(b)*r+4*cost-1)/(4*cost));
            U pos=a+b*max(0,x-l)+sq,neg=b*max(0,l-x);
            if(pos>neg)best=max(best,pos-neg);
        }
    }
    return min(best,2*d);
}
#ifdef IID
#include "iid.hpp"
#else
#ifdef PAIRWEIGHT
#include "pairweight.hpp"
#endif
// A bound for one successful jump, including all exponents.
void jump(const V& x,V& out,const Group& g,U mx){
    check(mx<LIM);
    int p=g.lo,q=g.hi,b=g.b;
    check(p>13);
    // For k>K the loss is bounded by 2(K+2)*mx/p^K.
    int K=1;B z=p;
    while(B(2*(K+2))*mx>z*512){z*=p;K++;check(K<24);}
    fill(out.begin(),out.end(),512);
    B pow=1;
    for(int k=1;k<=K;k++,pow*=p){
#ifdef PAIRWEIGHT
        if(k==1){weightedjump(x,out,g);continue;}
#endif
        int dm=floorlog(k+1);
        U num=(2<<dm)-(k+1),den=k+1;
        B div=pow*q*den;
        auto cf=[&](U f){return U((B(q-1)*T*f+div-1)/div);};
        U a=cf(num),c=cf(den-num);
        for(int j=0;j<=k;j++){
            int dx=min(N,b*j),dy=min(N,b*(k-j));
            for(int m=0;m<=M;m++){
                int from=min(M,m+dm),to=min(from+1,M);
                for(int i=0;i<L;i++){
                    int h=L*min(N,i+dx);
                    const U*s=x.data()+A*from+h,*t=x.data()+A*to+h;
                    U*v=out.data()+A*m+L*i;
                    if(c){
                        for(int l=0;l<L-dy;l++)v[l]+=U((B(a)*s[l+dy]+B(c)*t[l+dy]+T-1)>>C);
                        U y=U((B(a)*s[N]+B(c)*t[N]+T-1)>>C);
                        for(int l=L-dy;l<L;l++)v[l]+=y;
                    }else{
                        for(int l=0;l<L-dy;l++)v[l]+=grouped(a,s[l+dy]);
                        U y=grouped(a,s[N]);
                        for(int l=L-dy;l<L;l++)v[l]+=y;
                    }
                }
            }
        }
    }
}
#ifdef TANGENT
struct Fee{U y;int x;int64_t line;
#ifdef SHIFTCRT
    U allowance;
#ifdef OLDSHIFT
    int halfshift;
    U correction;
#endif
#endif
};
F slope(int p){
    if(p<=97)return F(2);
#ifdef COMBINED
    return p<401?frac(73,50):p<1001?frac(151,100):p<3001?frac(29,20):p<9974?frac(57,40):frac(69,50);
#elif defined(MANY)
    return frac(p<401?1606:p<1001?1526:p<3001?1505:p<9974?1485:1476,1000);
#elif defined(REPRICE)
    return p<401?frac(7,5):p<1001?frac(3,2):p<3001?frac(33,20):p<9974?frac(17,10):frac(9,5);
#endif
    if(TANGENT>0)return frac(TANGENT,1000);
    return p<401?frac(8,5):p<1001?frac(31,20):p<3001?frac(3,2):p<9974?frac(37,25):frac(73,50);
}
#else
struct Fee{U y;int x;};
#endif
struct Charges{
    int p,b,k,hue;
    vector<int> bins;
    vector<Fee> table;
    array<U,M+1> cost;
    Charges(const Group& g,int label):p(g.lo),b(g.b),
#ifdef SHIFTCRT
        k(max(1,(need+b-1)/b)),
#else
        k(max(1,(N+b-1)/b)),
#endif
        hue((label%vertices)%3),bins(L),table(k*k*(M+1)){
        F w=wgt(p),z=sigma(p);
        F lam=z/(1+w*z);
#ifdef TANGENT
        F v=slope(p),half=v/2,loss=w*(1-half)*(1-half),inter=half*half-loss;
        check(v>1&&v<=2&&inter>=half*half*cap/1000);
#endif
        vector<F> a(k);
        if(p>97){
            a[0]=frac(p,p-1);
            if(k>=2)a[1]=frac(1,p-1);
            for(int i=2;i<k;i++)a[i]=a[i-1]/p;
        }
#ifdef SHIFTCRT
        for(int i=0;i<L;i++)bins[i]=max(0,(need-i+b-1)/b-1);
#else
        for(int i=0;i<L;i++)bins[i]=max(0,(N-i+b-1)/b-1);
#endif
#ifdef CLONEGAP
        vector<int> first(k,0);if(p>97)first[0]=2;
        if(is_kept){
            // The upper endpoints of both exponents can always be tracked
            // by the lower endpoint and a fixed difference, with truncation.
            check(p>97);
            auto prev=bins;
            vector<pair<int,int>> keys;
            vector<F> halfs;
            first.clear();
            for(int i=0;i<L;i++){
                int z=prev[i],t=prev[min(N,i+CLONEGAP*u)];
                pair<int,int> h{z,t};
                if(keys.empty()||keys.back()!=h){
                    keys.push_back(h);
                    halfs.emplace_back((a[z]+a[t])/2);
                    first.push_back((z==0)+(t==0));
                }
                bins[i]=int(keys.size())-1;
            }
            k=int(keys.size());a.swap(halfs);
            table.resize(k*k*(M+1));
        }
#endif
        for(int m=0;m<=M;m++){
            auto tau=scaled_mass(m);
            cost[m]=m==M?0:lower(p*lam/tau,S/(one*one));
            check(cost[m]<=S);
            auto F0=[&](F t)->F{
#ifdef TANGENT
                if(m==M)return v*t;
                F h=w*tau*t/p;
                if(h<=half)return t*h;
                return t*(v-half*half/h);
#else
                if(m==M)return 2*t;
                F h=w*tau*t/p;
                if(h<=1)return t*h;
                return t*(2-1/h);
#endif
            };
            for(int i=0;i<k;i++)for(int j=0;j<k;j++){
                F y=(a[i]+a[j])/2,paid=F0(y);
#ifdef SHIFTCRT
                if(p>97&&(i==0||j==0))paid-=F0(frac((i==0)+(j==0),2))*intercept(p)/1000000;
#endif
#ifdef CLONEGAP
                if(is_kept){
                    F all=F0(frac(first[i]+first[j],4));
#ifdef RECTANGLE
                    if(label%vertices==3)
                        paid-=(all-F0(frac(first[i],4))-F0(frac(first[j],4)))*rate(p)*cap/1000000;
#endif
                    if(hue==1)paid-=(all-F0(frac(first[i],4)))*rate(p)*cap/1000000;
                    if(hue==2)paid-=all*rate(p)*cap/1000000;
                    if(bonus(p))paid-=all*(label<vertices?bonus_cut:bonus_cut-16)*bonus(p)/(1000*bonus_cut);
                    check(paid>=0);
                }else{
#endif
#ifdef COUPLE
                if(p>=start&&label%vertices==3&&i==0&&j==0)
                    paid-=(F0(F(1))-2*F0(frac(1,2)))*rate(p)*cap/1000000;
#endif
                if(p>=start&&hue){
                    int cnt=(i==0)+(j==0),marked=(j==0)+(hue>1&&i==0);
#ifdef SHARE_CROSS
                    if(marked==1&&cnt==2)paid-=(F0(F(1))-F0(frac(1,2)))*rate(p)*cap/1000000;
                    else
#endif
                    if(marked)paid-=F0(frac(cnt,2))*marked*rate(p)*cap/(1000000*cnt);
                }
#ifdef BOOST
                if(p>=start&&bonus(p)&&(i==0||j==0)){
                    F all=F0(frac((i==0)+(j==0),2));
                    paid-=all*(label<vertices?bonus_cut:bonus_cut-16)*bonus(p)/(1000*bonus_cut);
                    check(paid>=0);
                }
#endif
#ifdef CLONEGAP
                }
#endif
                U x=upper(w*y*tau/p,one);
#ifdef TANGENT
                int64_t line=0;
                if(m!=M){
                    F gap=max(F(0),F(half-w*tau*y/p));
                    F levy=(gap*gap-loss)*p/(w*tau);
                    check(levy>=-16);
                    if(levy>=4096)line=int64_t(4096*S);
                    else if(levy>=0)line=int64_t(lower(levy,S));
                    else line=-int64_t(upper(-levy,S));
                }
                check(paid>=0);
#ifdef SHIFTCRT
                U credit=allowance(g,label,m,i,j,y,w,half,inter);
                check(credit<=upper(paid,S));
#ifdef OLDSHIFT
                int cnt0=oldcount(p);
                U alt=x,rest=0;
                if(cnt0&&m<M){
                    F delta=frac(cnt0,p);
                    alt=upper(w*y*tau/p+delta/2,one);
                    x=upper(w*y*tau/p+delta,one);
                    rest=upper(z*cnt0*cnt0/(4*p*tau),S);
                    check(alt<=x&&rest<=S);
                }
                table[(m*k+i)*k+j]={upper(paid,S),int(min(U(one/2),x)),line,credit,int(min(U(one/2),alt)),rest};
#else
                table[(m*k+i)*k+j]={upper(paid,S),int(min(U(one/2),x)),line,credit};
#endif
#else
                table[(m*k+i)*k+j]={upper(paid,S),int(min(U(one/2),x)),line};
#endif
#else
                table[(m*k+i)*k+j]={upper(paid,S),int(min(U(one/2),x))};
#endif
            }
        }
    }
};
#endif
void run(const vector<Group>& groups,int hue){
    for(int m=0;m<=M;m++){
        U y=S>>(35+2);
        y*=m==M?(U(8)*Q):min(U(5)<<m,U(8)*Q);
#ifdef HALFGRID
        if(half_phase&&m!=M)y=(S>>38)*min(U(15)<<m,U(16)*Q);
#endif
        fill(W.begin()+m*A,W.begin()+(m+1)*A,y);
    }
    int cnt=0;
#ifdef PAIRWEIGHT
    for(auto&v:answer)v=W;
    policy_pair.resize(W.size());
#endif
#ifdef CLONEGAP
    static_assert(CLONEGAP>=1&&CLONEGAP<=24);
    kept=answer;
#endif
    for(auto it=groups.rbegin();it!=groups.rend();it++){
#ifdef CLONEGAP
        for(int stage=it->lo>97;stage>=0;--stage){
            is_kept=stage;
            if(is_kept)kept.swap(answer);
#endif
#ifdef PAIRWEIGHT
        for(hue=0;hue<colors;hue++){
        W.swap(answer[hue]);
        selecting=hue==0;
#endif
        const auto&g=*it;
#ifdef CLONEGAP
        extra_step=false;
        other=!is_kept&&g.lo>97?&kept[hue]:nullptr;
#endif
#ifdef BOOST
        twostates(g,hue);
#else
        U maxw=*max_element(W.begin(),W.end());
        jump(W,H1,g,maxw);
#endif
#ifdef SIGN10
        if(g.lo<=23&&multiplier[g.lo]){
            check(g.count==1);
            if(hue==0)zero_move=H1;
            else{
                U a=multiplier[g.lo];
                for(size_t l=0;l<H1.size();l++)
                    H1[l]=U((B(a)*H1[l]+B(1000-a)*zero_move[l]+999)/1000);
            }
        }
#endif
#ifdef PAIRWEIGHT
        selecting=false;
#endif
#ifdef CLONEGAP
        extra_step=true;
#endif
        Charges fees(g,hue);
        U mx=0;
        for(int m=0;m<=M;m++)for(int i=0;i<L;i++){
            int pos=m*A+i*L;
#ifndef IID
            U cost=fees.cost[m];
#endif
            auto f=fees.table.data()+(m*fees.k+fees.bins[i])*fees.k;
            for(int j=0;j<L;j++,pos++){
#ifdef IID
                auto [reward,cost]=f[fees.bins[j]];
                constexpr int h=0;
#else
#ifdef TANGENT
#ifdef SHIFTCRT
#ifdef OLDSHIFT
                auto [reward,h,line,credit,alt,rest]=f[fees.bins[j]];
#else
                auto [reward,h,line,credit]=f[fees.bins[j]];
#endif
#else
                auto [reward,h,line]=f[fees.bins[j]];
#endif
#else
                auto [reward,h]=f[fees.bins[j]];
#endif
#endif
                U a=H1[pos],z=W[pos],d=a>z?a-z:0;
                check(d<4096*S);
                U r=g.lo<=31?ceilq(4*d,3):gain(d,cost,h);
#ifdef OLDSHIFT
                if(rest&&d>rest&&alt<h)r=min(r,gain(d,cost,alt)+rest);
#endif
#ifdef TANGENT
                if(g.lo>97)r=max<int64_t>(int64_t(r),int64_t(2*d)-line);
#endif
                U step=grouped(g.sum,reward+r);
#ifdef SHIFTCRT
                G[pos]=step;W[pos]+=grouped(g.survival,reward+r-credit);mx=max(mx,step);
#else
                G[pos]=step;W[pos]+=step;mx=max(mx,step);
#endif
            }
        }
        for(int k=2;k<=g.count;k++){
            if(mx<=1024){for(auto&x:W)x+=64;break;}
            check(k<=16);
            jump(G,H1,g,mx);
            mx=0;
            U s=ceilq(2*g.sum,k);
            for(size_t i=0;i<W.size();i++){
                U v=grouped(s,H1[i]);
                G[i]=v;W[i]+=v;mx=max(mx,v);
            }
        }
#ifdef PAIRWEIGHT
#ifdef CLONEGAP
        if(!hue&&!is_kept)cnt++;
#else
        if(!hue)cnt++;
#endif
#else
        cnt++;
#endif
        U peak=*max_element(W.begin(),W.end());
        check(peak<LIM);
        if(cnt%20==0||g.lo==17){
            cerr<<hue<<" "<<cnt<<" "<<g.lo<<" "<<W[0]<<" "<<peak<<" "<<double(clock())/CLOCKS_PER_SEC<<endl;
        }
        if(tiny||g.lo==17){
#ifdef CLONEGAP
            const int tag=hue+colors*is_kept;
#else
            const int tag=hue;
#endif
            for(int m:{0,3,8,16,21,23})for(auto [i,j]:{pair{0,N},pair{0,0},pair{N/2,N/4},pair{N,N}})
#ifdef HALFGRID
              cout<<(half_phase?"half step ":"step ")<<tag<<" "<<g.lo<<" "<<g.hi<<" "<<m<<" "<<i<<" "<<j<<" "<<W[m*A+i*L+j]<<"\n";
#else
              cout<<"step "<<tag<<" "<<g.lo<<" "<<g.hi<<" "<<m<<" "<<i<<" "<<j<<" "<<W[m*A+i*L+j]<<"\n";
#endif
        }
#ifdef PAIRWEIGHT
        W.swap(answer[hue]);
        }
#endif
#ifdef CLONEGAP
            if(is_kept)kept.swap(answer);
        }
#endif
    }
#ifndef PAIRWEIGHT
    answer[hue]=W;
#endif
}

// Initial exponents on 3,5,7,11,13.
constexpr int small[]={3,5,7,11,13};
int powers[5];
struct Div{U n;int g;int b;};
Z Y=Z(1)<<128,paid[4],covered;
U cases=0,visits=0,peak=0;
bool possible(int c,int g){
    // At least one unit multiplier modulo 15 passes.
    bool a=g%3==0,b=g%5==0;
    return c==1?!b:c==2?a:a||!b;
}
B color(int m,int i,int j,int h,int k){
    int a=m*A+L*i+j,b=m*A+L*j+i;
#ifdef COUPLE
    int l=coeffs[h&k];h=coeffs[h];k=coeffs[k];
    check(max(h,k)<=l&&l<=cap);
    int r=min(h,k);
    return B(cap-l)*answer[0][a]+B(l-max(h,k))*answer[3][a]+
           B(h-r)*answer[1][b]+B(k-r)*answer[1][a]+B(r)*answer[2][a];
#endif
    auto ev=[&](int r){
        return B(cap-h-k+r)*answer[0][a]+B(h-r)*answer[1][b]+B(k-r)*answer[1][a]+B(r)*answer[2][a];
    };
#ifdef SHARE_CROSS
    return ev(min(h,k));
#else
    return min(ev(max(0,h+k-cap)),ev(min(h,k)));
#endif
}
#ifdef PAIRWEIGHT
#include "pairinitial.hpp"
#endif
void initial(int j,U n,U prod){
    if(j<5){
        int p=small[j];U t=n;
        int cutoff=52;
#ifdef PAIRWEIGHT
        if(tiny)cutoff=22;
#endif
        for(int k=0;t<=(U(1)<<cutoff);k++,t*=p){
            powers[j]=k;
            initial(j+1,t,prod*(k?4*(p-1):3*p-4));
        }
        return;
    }
    cases++;
    vector<Div> D={{1,1,0}};
    for(int i=0;i<5;i++){
        size_t size=D.size();
        U t=1;
        for(int k=1;k<=powers[i];k++){
            t*=small[i];
            for(size_t u=0;u<size;u++){
                U d=D[u].n*t;
                D.push_back({d,D[u].g*small[i],length(d)});
            }
        }
    }
    sort(D.begin(),D.end(),[](const Div& a,const Div& b){return a.n<b.n;});
    check(D.back().n==n&&D.size()<=(1<<13));
    visits+=D.size();peak=max(peak,U(D.size()));
    Z den=Z(243*R)*n;
    covered+=Y*prod*D.size()/den;
    for(int c=1;c<=3;c++){
        vector<pair<int,int>> val;
        for(auto&d:D)if(possible(c,d.g)){
            int u=bet[d.g][c];
            check(u>=0&&u<=1000);
            val.emplace_back(d.b,min(u,cap));
        }
        int t=int(val.size());
        if(!t)continue;
        int m=floorlog(t);
        int a=(2<<m)-t,b=t-a;
        check(m+1<M&&a>=0&&b>=0);
#ifdef IID
        B sum=iid_initial(val,m,a,b);
        paid[c]+=ceilz(Y*wide(sum)*prod,den*t*t*1000000*S);
#elif defined(PAIRWEIGHT)
        pairinit(val,c,m,a,b,den,prod);
#else
        B sum=0;
        for(int i=0;i<t;i++){
            auto [r,h]=val[i];auto [s,k]=val[t-1-i];
            sum+=a*color(m,r,s,h,k)+b*color(m+1,r,s,h,k);
        }
        paid[c]+=ceilz(Y*wide(sum)*prod,den*t*cap*S);
#endif
    }
}
void load(){
#ifdef SLOPE
#ifdef BOOST
    readbonus();
#endif
#ifdef SHIFTCRT
    ifstream f("code/receipts/offset.txt");
#elif defined(MANY)
    ifstream f("code/receipts/multibeta.txt");
#else
    ifstream f("code/receipts/slopebeta.txt");
#endif
    string line,name;
    getline(f,line);
    istringstream s(line);s>>name;check(name=="rates");
    int p,x;while(s>>p>>x){
        check(p>=101&&x>=0&&x<=1700&&(rates.empty()||p>rates.back().first));
        rates.emplace_back(p,x);
    }
    check(!rates.empty()&&rates[0].first==101);
#ifdef SHIFTCRT
    read_intercepts(f);
#endif
#elif defined(SIGN10)
    ifstream f("code/receipts/aux"+to_string(extra)+".txt");
    string tag;int t;
    f>>tag>>t;
    check(bool(f)&&tag=="extra"&&t==extra&&(t==6||t==7));
    for(int p:{17,19,23})if(p<=19||t==7){
        f>>multiplier[p];check(0<multiplier[p]&&multiplier[p]<1000);
    }
    f>>tag;check(tag=="rates");
    for(int j=0;j<61;j++){
        int p,x;f>>p>>x;
        check(bool(f)&&p>=101&&x>=0&&x<=1000&&(rates.empty()||p>rates.back().first));
        rates.emplace_back(p,x);
    }
    for(auto&v:bet)v.fill(0);
    for(int i=0;i<16;i++){
        int g,h;f>>g>>h;
        check(bool(f)&&g>0&&R%g==0&&g%3==0&&h>=0&&h<=cap);
        bet[g][2]=h;
    }
#else
    ifstream f(start==101?"code/receipts/curve.csv":"code/receipts/blocked.csv");
    string line;
    for(auto&v:bet)v.fill(-1);
    getline(f,line);getline(f,line);
    if(start==101){
        istringstream s(line);string name;
        s>>name;check(name=="rates");
        int p,x;while(s>>p>>x){
            check(p>=101&&x>=0&&x<=1000&&(rates.empty()||p>rates.back().first));
            rates.emplace_back(p,x);
        }
        check(rates.size()==61&&rates[0].first==101);
    }
    int n=0;
    while(getline(f,line)){
        for(char&c:line)if(c==',')c=' ';
        int h,g,b,d,p;istringstream s(line);
        s>>h>>g;if(h!=start)continue;
        check(g>0&&g<=R&&R%g==0&&bet[g][1]==-1);
        for(int i=1;i<=3;i++){s>>b>>d>>p;check(bool(s));bet[g][i]=b;}
        n++;
    }
    check(n==32);
#endif
}
void testgain(){
    U n=0;
    for(U z:{U(0),U(1),U(130),U(1)<<18,U(1)<<36,(U(1)<<48)-1})
      for(U d:{U(0),U(1),U(555),U(1)<<23,S,S*50,S*4096-1})
       for(int i=0;i<=one/2;i+=29){
           auto y=gain(d,z,i);
           check(y<=2*d&&y>=d);
           for(int k=0;k<=one/2;k+=8){
               U g=max(0,k-i);
               check((B(y)+B(z)*g*g)*(one-k)>=B(d)*one);n++;
           }
       }
    cout<<"gain "<<n<<"\n";
}
#ifndef MARK_TABLES
int main(int argc,char**argv){
    check(argc==4||argc==5);
    J=stoi(argv[1]);u=stoi(argv[2]);start=stoi(argv[3]);
#ifdef IID
    policy=start;check(policy>=0&&policy<=1000);start=101;
#endif
#ifdef PAIRWEIGHT
    depth_pair=start;start=101;check(depth_pair>=1&&depth_pair<=12);
#endif
    tiny=argc==5;
    check(J>=24&&J<=120&&u>0&&u<=16&&J*u<=600&&(start==101||start>=401));
    N=u*J;L=N+1;A=L*L;
    thresholds();load();
    auto ps=primes();
    cout<<"setup "<<J<<" "<<u<<" "<<start<<" "<<tiny<<" "<<M<<" "<<S<<" "<<T<<" "<<ps.size()<<"\n";
#ifdef IID
    cout<<"iid "<<policy<<endl;
#endif
#ifdef PAIRWEIGHT
#ifdef SIGN10
    cout<<"extra "<<extra<<endl;
#endif
#ifdef SHARE_CROSS
    cout<<"priority "<<depth_pair<<endl;
#else
    cout<<"pair "<<depth_pair<<endl;
#endif
#endif
    if(cap<1000)cout<<"cap "<<cap<<endl;
    testgain();
    W.resize(A*(M+1));H1=G=W;
    for(auto&g:ps)cout<<"group "<<g.lo<<" "<<g.hi<<" "<<g.b<<" "<<g.count<<" "<<g.sum<<"\n";
#ifdef PAIRWEIGHT
    run(ps,0);
#else
    for(int hue:{0,1,2})run(ps,hue);
#endif
    initial(0,1,1);
    F total=1;
    for(auto p:small)total*=1+frac(4,3*(p-1));
    Z missing=ceilz(total.get_num()*Y,total.get_den())-covered;
    check(missing>0);
    auto&A0=answer[0];
    U tail=*max_element(A0.begin(),A0.end());
    cout<<"initial "<<cases<<" "<<visits<<" "<<peak<<" "<<covered<<" "<<missing<<" "<<tail<<"\n";
    for(int c=1;c<=3;c++)cout<<"upper "<<c<<" "<<paid[c]<<" "<<(paid[c]+ceilz(missing*tail,S))<<"\n";
#ifdef IID
    cerr<<"iid "<<policy<<" pairs "<<pairs<<" maxJump "<<maxJ<<" ops "<<opcount<<endl;
#endif
#ifdef PAIRWEIGHT
    for(int c=1;c<=3;c++)cout<<"fixed "<<c<<" "<<equalprice[c]<<"\n";
    cerr<<"changes "<<changes<<" selections "<<auxsteps<<endl;
#endif
    cerr<<"cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
#endif
