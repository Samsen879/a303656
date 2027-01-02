// Here: bash code/pairfloor.sh 40 8 24
// Positive lower sum in the enlarged table. Only first top powers are used.
#include <algorithm>
#include <cmath>
#include <cfenv>
#include <limits>
#include <iostream>
#include <stdexcept>
#include <vector>
#include <ctime>
#include <immintrin.h>
#include <gmpxx.h>
using namespace std;
using Z=mpz_class;
using V=vector<double>;
void ck(bool x){if(!x)throw logic_error("pairfloor check");}
int bits(int p,int u){
    Z z;mpz_ui_pow_ui(z.get_mpz_t(),p,u);
    return mpz_sizeinbase(z.get_mpz_t(),2)-1;
}
struct Group{
    int l,r,b;
    double a=0.,w=0.;
    Group(int p,int t):l(p),r(p),b(t){add(p);}
    void add(int p){
        r=p;
        a+=(p<=31?4.:1.)/(p<=31?3*p:p);
        w+=1./(double(p)*p);
    }
};
int main(int argc,char** argv){
    static_assert(numeric_limits<double>::is_iec559);
    ck(argc==4&&fesetround(FE_DOWNWARD)==0);
    ck((_mm_getcsr()&0xe040)==0x2000);
    volatile double a=1.,b=0x1p-100,h=3.;
    ck(a-b<a&&a+b==a&&a/h==0x1.5555555555555p-2);
    int J=atoi(argv[1]),u=atoi(argv[2]),H=atoi(argv[3]);
    ck(8<=J&&J<=60&&u>=1&&u<=40&&H>=7&&H<=24);
    int N=J*u,L=N+1,n=1<<H;
    V X(L*L),Y(L*L);X[0]=1.;
    vector<Group> gr;
    vector<bool> comp(n);
    int np=0;
    for(int p=3;p<n;p+=2)if(!comp[p]){
        if(p<=n/p)for(int i=p*p;i<n;i+=p*2)comp[i]=true;
        int t=bits(p,u);
        if(p<=251||gr.back().r<=251||gr.back().b!=t||gr.back().a>=.001)gr.emplace_back(p,t);
        else gr.back().add(p);
        np+=p>97;
    }
    cout<<"pairfloor,"<<J<<','<<u<<','<<H<<','<<np<<','<<gr.size()<<'\n';
    double final0=0.;
    cout<<hexfloat;
    for(auto& g:gr){
        if(g.l>97){
            double A=0.;
            for(int i=max(0,N-g.b);i<=N;i++)
                for(int j=max(0,N-g.b);j<=N;j++)A+=X[i*L+j];
            final0+=g.w*A;
            cout<<g.l<<','<<g.r<<','<<g.b<<','<<A<<','<<g.w<<','<<final0<<'\n';
        }
        int p=g.l,b0=g.b,M=p==3?1:0,T=p==3?12:p<11?7:p<=31?4:p<=97?2:1;
        if(p>3)Y=X;else fill(Y.begin(),Y.end(),0.);
        double x=g.a;
        for(int k=1;k<=T;k++,x/=p){
            ck(g.l==g.r||k==1);
            for(int s=M;s<=k;s++)for(int t=M;t<=k;t++)if(max(s,t)==k){
                int di=b0*s,dj=b0*t;
                for(int i=0;i<=N;i++){
                    auto q=X.data()+i*L,r=Y.data()+min(N,i+di)*L;
                    for(int j=0;j<=N;j++)r[min(N,j+dj)]+=q[j]*x;
                }
            }
        }
        X.swap(Y);
    }
    ck(fegetround()==FE_DOWNWARD&&fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO)==0);
    cout<<"end,"<<final0<<'\n';
    cerr<<"cpu "<<double(clock())/CLOCKS_PER_SEC<<" low "<<final0<<'\n';
}
