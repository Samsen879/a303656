// Here: bash code/pairmove.sh 40 4 20 5 9 13
// A feasible policy on the enlarged pair table. Only one hit per bin is used.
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
void ck(bool x){if(!x)throw logic_error("pairmove check");}
int bits(int p,int u){
    Z z;mpz_ui_pow_ui(z.get_mpz_t(),p,u);
    return mpz_sizeinbase(z.get_mpz_t(),2)-1;
}
int degree(int k){ck(k>0);return 31-__builtin_clz(unsigned(k));}
struct Group{
    int l,r,b;
    double a=0.,w=0.,p0[2]{1.,1.},p1[2]{0.,0.};
    Group(int p,int t):l(p),r(p),b(t){add(p);}
    void add(int p){
        r=p;
        a+=1./p;w+=1./(double(p)*p);
        for(int d=0;d<2;d++){
            p0[d]*=double(p-d-1)/p;
            p1[d]+=(1.-p1[d])*(1.+d)/p;
        }
    }
};
int retention(int p){
    return p>=16384?500:p>=3001?480:p>=1471?470:p>=751?450:p>=401?424:p>=151?353:304;
}
int logstep(int v,int L){
    if(!L)return degree(v);
    return bits(v,L)+(v!=1<<degree(v));
}
int main(int argc,char** argv){
    static_assert(numeric_limits<double>::is_iec559);
    ck((argc==7||argc==9)&&fesetround(FE_DOWNWARD)==0);
    ck((_mm_getcsr()&0xe040)==0x2000);
    volatile double a=1.,b=0x1p-100,h=3.;
    ck(a-b<a&&a+b==a&&a/h==0x1.5555555555555p-2);
    int J=atoi(argv[1]),u=atoi(argv[2]),H=atoi(argv[3]),x=atoi(argv[4]),y=atoi(argv[5]),e=atoi(argv[6]);
    ck(8<=J&&J<=42&&u>=1&&u<=12&&H>=7&&H<=24&&x>=0&&y>=0&&e>=6&&e<=H);
    int N=J*u,L=N+1,n=1<<H,F=L*L,M=x+(e-6)*y/12;
    ck(1<=M&&M<=24);
    int mark=argc==9?atoi(argv[7]):0,offset=argc==9?atoi(argv[8]):0;
    ck(argc==7||(1<=mark&&mark<=8&&0<=offset&&offset<=2*mark&&H==20&&u<=8&&x>0));
    if(mark)M=24*mark;
    vector<int> Tbound(M+1);
    if(mark)for(int m=0;m<=M;m++){
        Z a=Z(1)<<m,z;
        int r=mpz_root(z.get_mpz_t(),a.get_mpz_t(),mark);
        Tbound[m]=z.get_si()+!r;
    }
    V X(F*(M+1)),Y(X.size());
    // X_m(i,j) is the expected number of ordered pairs above thresholds
    // i and j, with the count at m. Only one pair at the root.
    X[0]=1.;
    vector<Group> gr;
    vector<bool> comp(n);
    int np=0;
    for(int p=3;p<n;p+=2)if(!comp[p]){
        if(p<=n/p)for(int i=p*p;i<n;i+=p*2)comp[i]=true;
        if(mark&&p>524288)break;
        int t=bits(p,u);
        if(p<=251||gr.back().r<=251||gr.back().b!=t||gr.back().a>=.001)gr.emplace_back(p,t);
        else gr.back().add(p);
        np+=p>97;
    }
    if(mark)cout<<"cap,"<<mark<<','<<offset<<',';
    cout<<"pairmove,"<<J<<','<<u<<','<<H<<','<<x<<','<<y<<','<<e<<','<<np<<','<<gr.size()<<'\n';
    double final0=0.;
    cout<<hexfloat;
    bool done=false;
    for(auto& g:gr){
        int p=g.l,b=g.b;
        int stop=1<<e;
        ck(degree(p)==degree(g.r));
        if(!mark&&!done&&p>stop){
            for(int m=1;m<=M;m++)for(int l=0;l<F;l++)X[l]+=X[m*F+l];
            M=0;X.resize(F);Y.resize(F);done=true;
        }
        if(p>97){
            int d=max(0,N-b);
            double A=0.;
            for(int m=0;m<=M;m++){
                double a=1.;
                if(mark){
                    int y=retention(p);
                    double h=Tbound[m];
                    if(y*h<=1000.*p)a=double(y*y)/1000000.;
                    else a=(2.*y*h-1000.*p)*p/(-((-1000.*h)*h));
                }
                A+=a*X[m*F+d*L+d];
            }
            final0+=g.w*A;
            cout<<g.l<<','<<g.r<<','<<g.b<<','<<A<<','<<g.w<<','<<final0<<'\n';
        }
        int lo=p==3?1:0,T=p==3?16:p<11?8:p<=31?4:p<=251?2:1;
        int t=x+(degree(p)-5)*y/12;
        if(mark)t=t*mark+offset;
        fill(Y.begin(),Y.end(),0.);
        for(int m=0;m<=M;m++){
            if(X[m*F]==0)continue;
            int r=p>31&&p<stop&&m>=t?2:1;
            int w=p<=31?4:r,v=p<=31?3:1;
            if(p!=3){
                double a=T==1?g.p0[r-1]:double(v*p-w)/(v*p);
                for(int l=m*F;l<(m+1)*F;l++)Y[l]+=a*X[l];
            }
            double tail=double(w)/v;
            for(int k=1;k<=T;k++){
                tail/=p;
                double weight=T==1?g.p1[r-1]:(k==T?tail:tail*(p-1)/p);
                int dest=m+logstep(k+1-lo,mark);
                if(mark&&dest>M)continue;
                dest=min(M,dest);
                for(int s=lo;s<=k;s++)for(int z=lo;z<=k;z++){
                    int di=s*b,dj=z*b;
                    for(int i=0;i<=N;i++){
                        auto Q=X.data()+m*F+max(0,i-di)*L,R=Y.data()+dest*F+i*L;
                        for(int j=0;j<=N;j++)R[j]+=Q[max(0,j-dj)]*weight;
                    }
                }
            }
        }
        X.swap(Y);
    }
    ck(fegetround()==FE_DOWNWARD&&fetestexcept(FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO)==0);
    cout<<"end,"<<final0<<'\n';
    cerr<<"cpu "<<double(clock())/CLOCKS_PER_SEC<<" low "<<final0<<'\n';
}
