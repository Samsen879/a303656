// Here: bash code/pairflow.sh 40 2 24 128 1
// Price the movement relative to the Haar law by a separate table of
// future actions. Allocations are dyadic even if a slope comparison is close.
#include <cstdio>
#include <iostream>
#include <algorithm>
#include <numeric>
#include <cstdint>
#include <limits>
#include <cstdlib>
#include <vector>
#include <array>
#include <cmath>
#include <ctime>
#include <cfenv>
#include <immintrin.h>
#include <gmpxx.h>
using namespace std;
using Z=mpz_class;
using U=uint64_t;
void ck(bool b){if(!b)throw logic_error("check");}
double gap(double x){return -(-1.+x);}
double dn(double x,double y){return -(-x/y);}
int length(int p,int u){
    Z a;mpz_ui_pow_ui(a.get_mpz_t(),p,u);
    return mpz_sizeinbase(a.get_mpz_t(),2);
}
constexpr int shift=44,L=52;
using Row=array<double,L+1>;

constexpr U units(int j){return j?U(1)<<(j-1):0;}
constexpr U width(int j){return j<2?1:units(j);}
struct Stage{
    int l,r,b;
    double s,w,rho,slo;
    Stage(int p,int b):l(p),r(p),b(b),s(0),w(0),rho(1./p),slo(0){add(p);}
    void add(int p){
        r=p;s+=1./p;
        slo=-(-slo- dn(1,p));
        w+=1./(double(p)*p);
    }
};
struct Solver{
    const int J,u,H,den,method,N,d;
    vector<Stage> gr;
    vector<Row> A,B;
    Row lambda{};
    array<double,7> rplus{},rminus{};
    Solver(int j,int u0,int h,int g,int m):J(j),u(u0),H(h),den(g),method(m),N(j*u),d((N+1)*(N+2)/2),A(d),B(d){
        ck(8<=j&&j<=60&&1<=u&&u<=12&&h>=7&&h<=24&&g>=16&&g<=4096&&m>=0&&m<=5);
        for(int a=1;a<=L;a++)lambda[a]=ldexp(1.,a-1-shift);
        int fr[7][4]={{47,4608,0,1},{20537,661788,15,18383},{1264,20511,7,2279},{601,4950,3,275},{101,494,7,247},{29,101,5,101},{1,1,1,4}};
        for(int i=0;i<7;i++){
            volatile double x=fr[i][0],y=fr[i][2];
            rplus[i]=x/fr[i][1];
            rminus[i]=dn(y,fr[i][3]);
        }
        int n=1<<h;
        vector<bool> comp(n);
        for(int p=3;p<n;p+=2)if(!comp[p]){
            if(p<=n/p)for(int i=p*p;i<n;i+=2*p)comp[i]=true;
            int b=length(p,u);
            if(p<307||gr.back().r<307||gr.back().b!=b||gr.back().s+1./p>1./den)gr.emplace_back(p,b);
            else gr.back().add(p);
        }
        cerr<<"groups "<<gr.size()<<" cells "<<d<<'\n';
    }
    int at(int i,int j)const{
        i=min(i,N);j=min(j,N);
        if(i>j)swap(i,j);
        return j*(j+1)/2+i;
    }
    // Any allocation is valid, including when the slopes are nearly equal.
    template<int size>
    void greedy(Row& out,const Row*const* x)const{
        int pos[size]={};
        double slope[size]{};
        out[0]=0;
        for(int a=0;a<size;a++){
            slope[a]=(*x[a])[0]-(*x[a])[1];
            out[0]+=(*x[a])[0];
        }
        U spent=0,rem=0;int t=0;
        for(int j=1;j<=L;j++){
            while(1){
                if(!rem){
                    t=0;
                    for(int a=1;a<size;a++)if(slope[a]>slope[t])t=a;
                    rem=width(pos[t]);
                }
                U c=min(units(j)-spent,rem);
                spent+=c;rem-=c;
                if(!rem){
                    int k=++pos[t];
                    if(k<L)slope[t]=((*x[t])[k]-(*x[t])[k+1])/width(k);
                    else ck(j==L&&spent==units(L));
                }
                if(spent==units(j))break;
            }
            double z=0;
            U check=0;
            for(int a=0;a<size;a++){
                int k=pos[a];check+=units(k);
                if(a==t&&rem){
                    U w=width(k);check+=w-rem;
                    z+=((*x[a])[k]*rem+(*x[a])[k+1]*(w-rem))/w;
                }else z+=(*x[a])[k];
            }
            ck(check==units(j));out[j]=z;
        }
    }
    void split(Row& out,int i,int j,int b,int k,int lo,bool single)const{
        const Row* x[256];
        int n=0;
        if(single){
            for(int a=lo;a<=k;a++)for(int h=lo;h<=k;h++)
                x[n++]=&A[at(i+a*b,j+h*b)];
        }else{
            ck(lo==0&&k<=3);
            for(unsigned a=0;a<(1U<<k);a++)for(unsigned h=0;h<(1U<<k);h++)
                x[n++]=&A[at(i+__builtin_popcount(a)*b,j+__builtin_popcount(h)*b)];
        }
        if(n==1){out=*x[0];return;}
        if(method%3&&n==4){greedy<4>(out,x);return;}
        if(method%3==2&&n==9){greedy<9>(out,x);return;}
        int down=0;
        while((1<<down)<n)down++;
        Row z{};
        for(int a=0;a<n;a++)for(int h=0;h<=L;h++)z[h]+=(*x[a])[h];
        for(int h=0;h<=L;h++)out[h]=z[max(0,h-down)];
    }
    double bonus(double z,double c)const{
        // max (r-1)*z - c*((r-1)/2)^2 over r in [1,2].
        if(z<=0)return 0;
        if(2*z>=c)return z-c/4.;
        return (z*z)/c;
    }
    void step(const Stage& g){
        int p=g.l,b=g.b;const bool top=p>97,sg=p==g.r,three=p==3;
        double rho=g.rho;
        // Saturate the first jump, then geometric tail on successive jumps.
        double h=sg?rho:2*g.s;
        ck(h<=.34&&h>0);
        int K=(p==3?15:p<=7?12:p<=31?8:p<=157?5:3);
        double tail=1.;
        Row alpha{};
        for(int k=1;k<=K;k++){
            alpha[k]=(sg?double(p-1)/p:1.+(-2*g.slo))*tail;
            tail*=h;
        }
        double den0=gap(h);
        double q=K+2;
        // Conditional mean (k+1)^2 given k>K under the geometric upper law.
        double end=tail*(q*q+2*q*h/den0+h*(1+h)/den0/den0);
        if(!sg){ck(h<.25&&K==3);end=tail*256./gap(4*h);}
        double price=dn(-(-g.slo*g.slo),g.w);
        double mult=-(-g.slo*p);
        vector<double> v(N+1);
        if(top){
            v[N]=1./gap(rho);
            for(int a=N-1;a>=0;a--)v[a]=(a+b>=N?v[N]:rho*v[a+b]);
        }
        // Within a multi-prime block move its rewards AFTER its jumps.
        if(top&&!sg)for(int j=0;j<=N;j++)for(int i=0;i<=j;i++){
            double y=g.w*v[i]*v[j];
            for(auto& x:A[at(i,j)])x+=y;
        }
        double vmax=0.;
        for(auto& a:A)vmax=max(vmax,a[0]);
        for(int j=0;j<=N;j++)for(int i=0;i<=j;i++){
            if(three&&(i||j))continue;
            auto& a=A[at(i,j)];auto& out=B[at(i,j)];
            Row jump{},z{},prev{};
            for(int k=1;k<=K;k++){
                split(z,i,j,b,k,three,sg);
                for(int m=0;m<=L;m++){
                    prev[m]=max(prev[m],z[m]);
                    jump[m]+=alpha[k]*prev[m];
                }
            }
            for(int m=0;m<=L;m++){
                double z=jump[m]+end*vmax;
                double x=three?0.:a[m];
                double diff=max(0.,z-x)*g.s;
                double t=p<=31?x+diff*0x1.5555555555556p+0:x+diff+bonus(diff,lambda[m]*price);
                if(p>31&&method>=3&&diff>0.){
                    double c=lambda[m]*mult,z0=0.;
                    for(int a=0;a<7;a++)
                        z0=max(z0,rplus[a]*diff+(-rminus[a])*c);
                    t=min(t,x+diff+z0);
                }
                if(top&&sg)t+=g.w*v[i]*v[j];
                // Monotonicity in the penalty.
                out[m]=m?min(out[m-1],t):t;
            }
        }
        A.swap(B);
    }
    void run(){
        cout<<"pairflow,"<<J<<','<<u<<','<<H<<','<<den<<','<<method<<','<<gr.size()<<'\n';
        for(auto it=gr.rbegin();it!=gr.rend();it++){
            step(*it);
            if((H==7&&J==12&&u==1&&it->l>=97)||(H==9&&J==14&&u==1&&it->l>=307)){
                cout<<hexfloat;
                for(int j=0;j<=N;j++)for(int i=0;i<=j;i++){
                    cout<<"test,"<<it->l<<','<<i<<','<<j;
                    for(double x:A[at(i,j)])cout<<','<<x;
                    cout<<'\n';
                }
            }
            if(it->l<101||it->l==997){
                cerr<<"p "<<it->l<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" x "<<A[0][0]<<' '<<A[0][39]<<' '<<A[0][52]<<'\n';
            }
        }
        cout<<hexfloat;
        for(int i=0;i<=L;i++){
            double x=A[0][i];
            ck(x>=0&&isfinite(x));
            cout<<i<<','<<lambda[i]<<','<<x<<'\n';
        }
    }
};
int main(int argc,char** argv){
    static_assert(numeric_limits<double>::is_iec559);
    ck(argc==6&&fesetround(FE_UPWARD)==0);
    ck((_mm_getcsr()&0xe040)==0x4000);
    volatile double d=1.,x=0x1p-100,h=3.;
    ck(d+x>d&&-(-d+x)<d&&d/h>0x1.5555555555555p-2);
    Solver s(atoi(argv[1]),atoi(argv[2]),atoi(argv[3]),atoi(argv[4]),atoi(argv[5]));
    s.run();
    ck(fegetround()==FE_UPWARD&&fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO)==0);
}
