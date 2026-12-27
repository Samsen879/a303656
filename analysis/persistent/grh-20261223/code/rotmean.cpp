// Here: bash code/rotmean.sh 2 46
// A length window with different weights near and far from the threshold.
#include <algorithm>
#include <array>
#include <cstdint>
#include <ctime>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
#include "nonzeroparts.hpp"
using namespace std;
using U=uint64_t;
using Wide=__uint128_t;
using I=int64_t;
using Z=mpz_class;
using F=mpq_class;
constexpr U A=U(1)<<52;
constexpr int top=1<<24;
int R,u,Q,J,L,H,gap,col;
bool toy;
Wide bands[31];
void test(bool v){if(!v)throw logic_error("rotmean");}
Z big(Wide x){return (Z(U(x>>64))<<64)+U(x);}
F rat(U a,U b){F x(a,b);x.canonicalize();return x;}
#ifdef HALF_LIMIT
static_assert(HALF_LIMIT==31 || HALF_LIMIT==97);
const F base=rat(5001,10000),least=rat(1,HALF_LIMIT==31?5:10);
#else
const F base=rat(5001,10000),least=rat(16,31);
#endif
I lower(F x){
    Z z;Z a=x.get_num()*A;
    mpz_fdiv_q(z.get_mpz_t(),a.get_mpz_t(),x.get_den_mpz_t());
    test(mpz_fits_slong_p(z.get_mpz_t()));
    return z.get_si();
}
int lg(int n,int k){
    Z t;mpz_ui_pow_ui(t.get_mpz_t(),n,k);
    return int(mpz_sizeinbase(t.get_mpz_t(),2))-1;
}
bool active(int z){
    bool s=z%3==0,t=z%5==1||z%5==3;
    return col==1?t:col==2?s:s!=t;
}
struct Shift{int d;I delta;bool only;};
struct Grid{
    int r;
    vector<U>a;
    U upper;
    Grid(int k):r(k),a(size_t(k)*(H+1)),upper(-lower(-base)){}
    void init(){
        for(int j=0;j<=gap;j++)for(int x=0;x<r;x++)
            if(gcd(2*x+1,r)==1)a[j*r+x]=(j==0&&active(x))?-lower(-base*(1-least)):I(upper);
    }
    void project(int p){
        test(r%p==0);
        int m=r/p;
        for(int i=0;i<=H;i++){
            for(int x=0;x<m;x++){
                U z=0;
                for(int j=x;j<r;j+=m)if(j%p)z=max(z,a[i*r+j]);
                a[i*m+x]=z;
            }
        }
        r=m;a.resize(size_t(m)*(H+1));a.shrink_to_fit();
    }
    U update(int p,vector<U>& keep){
        int b=1+lg(p,u);
        vector<int> perm(r);
        vector<U> next(r),wind(r*min(b,H+1));
        U mx=*max_element(a.begin(),a.begin()+r);
        test(mx<=upper&&upper<(U(1)<<61));
        for(int x=0;x<r;x++){
            perm[x]=U(x)*p%r;
            wind[x]=(mx+p-2)/(p-1);
        }
        for(Wide k=1;k<(Wide(1)<<54);k*=p){
            for(int x=0;x<r;x++){
                int y=perm[x];next[x]=(a[y]+wind[y]+p-1)/p;
            }
            copy_n(next.data(),r,wind.data());
        }
        for(int i=1;i<min(b,H+1);i++)copy_n(wind.data(),r,wind.data()+i*r);
        for(int i=0;i<=H;i++){
            U* w=wind.data()+(i%b)*r;
            U* row=a.data()+i*r;
            if(i+b<=H)for(int x=0;x<r;x++){
                int y=perm[x];
                next[x]=(row[y]+w[y]+p-1)/p;
            }
            if(toy)copy_n(w,r,keep.data()+i*r);
            if(p<=31){for(int x=0;x<r;x++)row[x]+=(4*w[x]+2)/3;}
            else{for(int x=0;x<r;x++)row[x]+=2*w[x];}
            if(i==H){
                upper+=2*((upper+p-2)/(p-1));
                return w[1%r];
            }
            if(i+b<=H)copy_n(next.data(),r,w);
        }
        throw logic_error("grid");
    }
    void fix(const vector<int>& primes){
        test(r==R&&primes.back()==97);
        vector<vector<Shift>> events(H+1);
        vector<I> loss(r);
        vector<int> mark(r);
        for(int x=0;x<r;x++)mark[x]=gcd(2*x+1,r)==1?(active(x)?2:1):0;
        I cap=0;int count=0;
        for(int d=1;d<(1<<L);d+=2){
            vector<pair<int,int>> factors;
            int n=d,s=0,t=1;
            for(int p:primes)if(n%p==0){
                int y=1;
                while(n%p==0){n/=p;y*=p;s+=1+lg(p,u);}
                factors.emplace_back(p,y);
                if(p>3&&p<=31)t=max(t,p==5&&y>=25?25:p);
            }
            if(n>1)continue;
            count++;
            F cost=base,inf=1;
            U e=1;
            for(size_t i=0;i<factors.size();i++){
                auto [p,y]=factors[i];e*=y;
                inf*=p<=31?rat(4,3):rat(2,1);
                bool small=i+1<factors.size()&&factors[i+1].first<=31;
                F lim=base*rat(small?866026:707107,1000000);
                F point=(rat(1,2)+rat(84,1000000)*e*e)/inf;
                if(max(lim,point)<cost)cost=max(lim,point);
            }
#ifdef HALF_LIMIT
            F share=1;
            for(int a=1;a<=HALF_LIMIT;a+=2)if(a%3&&d%a==0)
                for(int b=a;a*b<=HALF_LIMIT;b+=2)if(b%3&&d%b==0)
                    share=min(share,rat(a+b,2*a*b));
#else
            F share=rat(t+1,2*t);
#endif
            int end=gap+lg(d,u),far=H-((6*u+1)*J-lg(d,6*u+1)+5)/6;
            test(e==U(d)&&s<=far&&far<=end&&end<=s+gap&&s+gap<=H&&share>=least);
            auto push=[&](int pos,F val,bool only){
                I a=lower(val*inf/d);
                test(a>-(I(1)<<60)&&a<(I(1)<<60)&&cap<=(I(1)<<61)-abs(a));
                cap+=abs(a);events[pos].push_back({d,a,only});
            };
            push(gap+s,base,false);
            push(s,-base*least,true);
            push(end,-cost,false);
            push(far,cost*share,true);
        }
        int maximum=0;
        for(int i=H;i>=0;i--){
            for(auto e:events[i]){
                int y=0,b=e.d%r,k=1+int(e.only);
                for(int x=0;x<r;x++){
                    if(mark[y]>=k)loss[x]+=e.delta;
                    y+=b;if(y>=r)y-=r;
                }
            }
            if(!events[i].empty())maximum=max(i,maximum);
            if(i>maximum)continue;
            for(int x=0;x<r;x++){
                I v=I(a[i*r+x])-loss[x];
                test(v>=0&&v<(I(1)<<61));a[i*r+x]=U(v);
            }
        }
        upper=*max_element(a.begin(),a.end());
        cout<<"fixed,"<<count<<','<<cap<<','<<maximum<<endl;
    }
};
int main(int argc,char**argv){
    test(argc==3||argc==4);
    col=stoi(argv[1]);J=stoi(argv[2]);toy=argc==4;
    test(1<=col&&col<=3);
    if(toy){test(J==15);R=105;u=4;L=10;Q=113;H=(u+1)*J;gap=H-12*u;}
    else{test(J>=38&&J<=52);R=255255;u=17;L=16;Q=top;H=(69*J+3)/4;gap=H-38*u;}
    cout<<"setup,"<<col<<','<<J<<','<<R<<','<<u<<','<<Q<<','<<L<<','<<H<<','<<gap<<','<<A<<endl;
    Grid grid(R);grid.init();
    vector<U> keep(toy?size_t(R)*(H+1):0);
    vector<bool> composite(Q+1);
    vector<int> primes;
    int num=0;
    auto report=[&](int p){cerr<<p<<" "<<grid.r<<" "<<num<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;};
    for(int p=3;p<=Q;p+=2)if(!composite[p]){
        if(p<=Q/p)for(int v=p*p;v<=Q;v+=2*p)composite[v]=true;
        int limits[]={251,2500,50000,1300000,7000000};
        int pr[]={17,13,11,7,5};
        for(int i=0;i<5;i++)if(p>limits[i]&&grid.r%pr[i]==0){
            report(p);grid.project(pr[i]);
        }
        U add=grid.update(p,keep);num++;
        if(p<=97)primes.push_back(p);
        if(p==97){grid.fix(primes);report(p);}
        if(p>97){
            Wide& z=bands[part(p)];
            test(add<(U(1)<<61)&&!__builtin_add_overflow(z,Wide(add)*add,&z));
        }
        if(toy)for(int j=0;j<=H;j++)for(int x=0;x<grid.r;x++)
            cout<<"cell,"<<p<<','<<j<<','<<x<<','<<grid.a[j*grid.r+x]<<','<<keep[j*grid.r+x]<<'\n';
    }
    for(int i=0;i<=30;i++)cout<<"slice,"<<i<<','<<cutpoints[i]<<','<<big(bands[i])<<'\n';
    cout<<"end,"<<num<<','<<grid.r<<','<<grid.upper<<endl;
    report(Q);
}
