// Here: bash code/linegrid.sh 288 40 6 4 13 3 2
#include <vector>
#include <array>
#include <cassert>
#include <limits>
#include <iostream>
#include <ctime>
#include <cmath>
#include <algorithm>
#include <cfenv>
#include <cstdint>
#include <cstdio>
using namespace std;
#include "lineceil.hpp"
using Vec=vector<Scalar>;
int J,m,Y,g,bits,which,unit,T,N,R; // N length cap, R=T+1
double num(){
    double d;
    assert(scanf("%la",&d)==1 && d>=0&&isfinite(d));
    return d;
}
struct Step{Scalar x,y,end;};
Step readstep(){return {num(),num(),num()};}
struct Family{Step A,W,B;};
Family readfamily(){return {readstep(),readstep(),readstep()};}
struct Birth{int t;Family f,h;};
struct Top{int t;Family f;Scalar base;Vec fee;};
// Geometric x/(1-x) on the length axis, capping all lengths at N.
Vec geom(const Vec&v,int k,Scalar x,Scalar end) {
    Vec w(N+1);
    for(int j=0;j<N;j++)w[min(j+k,N)]+=x*(v[j]+w[j]);
    w[N]=(w[N]+x*v[N])*end;
    return w;
}
#ifdef SLOPE_GRID
#include "slopebase.hpp"
#else
Vec init(){
    Vec r(64);
    vector<Vec> state(64,Vec(N+1)),price(64,Vec(R));
    for(int i=0;i<64;i++){
        r[i]=num();state[i][0]=r[i];
        for(auto&x:price[i])x=num();
    }
    int primes[]={3,5,7,11,13,17,19,23,29,31};
    for(int a=0;a<6;a++){
        int p=num(),k=num();assert(p==primes[a]);
        Scalar I=num();assert(num()==1);
        Scalar z=num(),x=num(),end=num();
        for(int i=0;i<64;i++){
            int j=i|(1<<a);if(j==i)continue;
            Vec& A=state[i];Vec& B=state[j];
            Vec U=geom(A,k,x,end),V=geom(B,k,x,end),H=geom(V,k,x,end);
            for(int l=0;l<=N;l++){
                A[l]+=I*z*B[l];B[l]=I*(U[l]+V[l]+H[l]+z*V[l]);
            }
        }
    }
    Vec W((N+1)*R);
    for(int a=0;a<64;a++)
        for(int j=0;j<=N;j++)for(int t=0;t<R;t++)
            W[j*R+t]+=state[a][j]*price[a][t];
    for(int a=6;a<10;a++){
        int p=num(),k=num();assert(p==primes[a]);
        Scalar I=num(),u=num(),z=num(),x=num(),end=num();
        for(int t=0;t<R;t++){
            Vec v(N+1);
            for(int j=0;j<=N;j++)v[j]=W[j*R+t];
            auto G=geom(v,k,x,end),H=geom(G,k,x,end);
            for(int j=0;j<=N;j++)W[j*R+t]=v[j]+I*(z*v[j]+u*(2*G[j]+H[j]+z*G[j]));
        }
    }
    return W;
}
#endif
// B is length only; A pushes a score forward; W evaluates a function on the increased score.
// Return only the increment H=a*z^k/(1-b*z^k), where one shift increases the score by t.
void transfer(const Vec&v,Vec&w,int k,Step f,int t,int dir){
    int n=dir?T:0,r=n+1,off=N*r,s=dir?t:0;
    assert(v.size()==size_t((N+1)*r) && 0<k && k<=N && t>=0 && t<=T);
    w.assign(v.size(),0);
    for(int i=0;i<N;i++){
        int j=i*r,h=min(i+k,N)*r;
        if(!s){
            for(int l=0;l<r;l++)w[h+l]+=f.x*v[j+l]+f.y*w[j+l];
        }else if(dir>0){
            for(int l=0;l<=n-s;l++)w[h+l+s]+=f.x*v[j+l]+f.y*w[j+l];
            for(int l=n-s+1;l<=n;l++)w[h+n]+=f.x*v[j+l]+f.y*w[j+l];
        }else{
            for(int l=0;l<=n;l++)w[h+l]+=f.x*v[j+min(l+s,n)]+f.y*w[j+min(l+s,n)];
        }
    }
    if(!s){
        for(int l=0;l<r;l++)w[off+l]=(w[off+l]+f.x*v[off+l])*f.end;
    }else if(dir>0){
        for(int l=0;l<n;l++)w[off+min(n,l+s)]+=f.x*v[off+l]+f.y*w[off+l];
        w[off+n]=(w[off+n]+f.x*v[off+n])*f.end;
    }else{
        w[off+n]=(w[off+n]+f.x*v[off+n])*f.end;
        for(int l=n-1;l>=0;l--)w[off+l]+=f.x*v[off+min(n,l+s)]+f.y*w[off+min(n,l+s)];
    }
}
void add(Vec&v,const Vec&w){assert(v.size()==w.size());for(size_t i=0;i<v.size();i++)v[i]+=w[i];}
void step(Vec&A,Vec&W,Vec&B,int k,int t,Family f){
    Vec h;
    transfer(A,h,k,f.A,t,1);add(A,h);
    transfer(W,h,k,f.W,t,-1);add(W,h);
    transfer(B,h,k,f.B,t,0);add(B,h);
}
void tail(Vec&v,int r){
    for(int i=N*r-1;i>=0;i--)v[i]+=v[i+r];
}
Scalar one(const Vec&U,const Vec&B,const Vec&W,int z){
    Scalar x=0;
    for(int i=0;i<=N;i++){
        int a=max(0,z-i);
        Scalar s=0;
        for(int l=0;l<R;l++)s+=U[a*R+l]*W[i*R+l];
        x+=s*B[a];
    }
    assert(asdouble(x)>=0&&isfinite(asdouble(x)));
    return x;
}
int main(){
    static_assert(numeric_limits<double>::is_iec559);
    assert(fesetround(FE_UPWARD)==0);
    volatile double d=1,e=0x1p-100;
    assert(d+e>1 && -(-d+e)<1);
    assert(scanf("%d%d%d%d%d%d%d%d",&J,&m,&Y,&g,&bits,&which,&unit,&T)==8);
    N=J*g;R=T+1;
    int rows=(14-Y)*4+1;
    Vec A((N+1)*R),W=init(),B(N+1);
    A[0]=B[0]=1;
    int k;
    while(true){
        assert(scanf("%d",&k)==1);if(!k)break;
        auto f=readfamily();step(A,W,B,k,0,f);
    }
    vector<Birth> large(80*g+2);
    vector<Top> qp(80*g+1);
    for(int i=18*g;i<=80*g+1;i++){
        int t;assert(scanf("%d%d",&k,&t)==2 && i==k);
        large[i]={t,readfamily(),readfamily()};
        if(i<=80*g){
            assert(scanf("%d",&t)==1);
            Top a{t,readfamily(),num(),Vec(rows)};
            for(auto&v:a.fee)v=num();
            qp[i]=a;
        }
    }
    assert(scanf("%d",&k)==EOF);
    printf("J m y g level parity unit count %d %d %d %d %d %d %d %d\n",J,m,Y,g,bits,which,unit,rows);
    for(int i=18*g;i<=80*g+1;i++){
#ifdef GRID_THROUGH
        if(i>GRID_THROUGH*g+1)break;
#endif
        auto b=large[i];
        step(A,W,B,i+1,b.t,b.f);step(A,W,B,i+1,0,b.h);
        if(i==18*g)continue;
        k=i-1;auto f=qp[k];Vec U,D;
        transfer(A,U,k+1,f.f.A,0,1);
        for(int l=0;l<=N;l++)for(int t=0;t<=T;t++)
            U[l*R+min(T,t+f.t)]+=A[l*R+t];
        tail(U,R);
        transfer(B,D,k+1,f.f.B,0,0);add(D,B);tail(D,1);
        printf("%d",k);
        for(int j=0;j<rows;j++){
            int z=(J-1-Y)*g-j*(g/4)-k-1;
            double val=asdouble(f.base*f.fee[j]*one(U,D,W,z));
            printf(" %a",val);
        }
        printf("\n");
        if(k%(8*g)==0)fprintf(stderr,"k %d CPU %.4f\n",k,double(clock())/CLOCKS_PER_SEC);
    }
    assert(fegetround()==FE_UPWARD);
    return 0;
}
