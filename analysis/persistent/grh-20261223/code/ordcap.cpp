// Here: bash code/ordcap.sh 8
#include <algorithm>
#include <ctime>
#include <iostream>
#include <vector>
#include <stdexcept>
#include <gmpxx.h>
using namespace std;
using Z=mpz_class;
using R=mpq_class;
using V=vector<Z>;
const Z S=Z(1)<<272;
void check(bool x){if(!x)throw logic_error("ordcap");}
Z up(const Z& a,const Z& b){
    check(a>=0&&b>0);
    Z c;mpz_cdiv_q(c.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());return c;
}
Z unit(const R& a){return up(a.get_num()*S,a.get_den());}
inline Z hi(const Z& a){Z t;mpz_cdiv_q_2exp(t.get_mpz_t(),a.get_mpz_t(),272);return t;}
#ifdef ORDWEIGHT
#include "ordscale.h"
#endif
struct Table{
    int u,N;
    vector<int> J;
    V W,T,H,L,A,tail;
#ifdef ORDWEIGHT
    PriceScale scale;
#endif
    explicit Table(int m,const vector<int>& j,int high):u(m),N(high*m),J(j),
          W(N+1),T(N+1),H(N+1),L(N+1),A(N+1),tail(N+1){
        W[0]=S;T[0]=S;
#ifdef ORDWEIGHT
        scale.setup(u,N,J);
#endif
    }
    void charge(int b,const V& x,const Z& w,V& result){
        #ifdef ORDWEIGHT
        scale.update(b,x,w,W,result);
        #else
        tail[N]=W[N];
        for(int i=N-1;i>=0;i--)tail[i]=tail[i+1]+W[i];
        for(int i=0;i<=N;i++)A[i]=x[i]*x[i];
        for(size_t j=0;j<J.size();j++){
            int k=max(0,J[j]*u-b);
            Z v=A[0]*tail[k];
            for(int i=0;i<k;i++)
                mpz_addmul(v.get_mpz_t(),W[i].get_mpz_t(),A[k-i].get_mpz_t());
            v*=w;
            mpz_cdiv_q_2exp(v.get_mpz_t(),v.get_mpz_t(),272*3);
            result[j]+=v;
        }
        #endif
    }
    // H = z^b W /(1-y z^b) with degrees saturated at N.
    void mass(int b,const Z& alpha,const Z& beta,const Z& y,const Z& zero=S){
        check(y>=0&&y<S&&alpha>0&&beta>=0&&0<b&&b<N);
        fill(H.begin(),H.begin()+b,0);
        for(int i=b;i<N;i++)H[i]=W[i-b]+hi(y*H[i-b]);
        Z v=0,z=0;
        for(int i=N-b;i<=N;i++)v+=W[i];
        for(int i=N-b;i<N;i++)z+=H[i];
        H[N]=up(S*v+y*z,S-y);
        W[N]=hi(zero*W[N]+alpha*v+beta*(z+H[N]));
        for(int i=N-1;i>=b;i--)W[i]=hi(zero*W[i]+alpha*W[i-b]+beta*H[i-b]);
        if(zero!=S)for(int i=0;i<b;i++)W[i]=hi(zero*W[i]);
    }
    void prime(int b,int p,V& ans){
        R I=p<=31?R(4,3):R(2);
        R r(1,p),k=p<=31?R(4,3):R(1);
        H[0]=up(p*T[0],p-1);
        for(int i=1;i<=N;i++)H[i]=T[i]+up(H[max(0,i-b)],p);
        charge(b,H,unit(k*r*r),ans);
#if defined(ORDANGLE)
        // Average over the independent primitive directions.  W has step p^-2.
        Z coef=unit(I*r);
        for(int i=0;i<=N;i++)T[i]+=hi(coef*H[max(0,i-b)]);
        mass(b,unit(I*(p-I)*r*r/(p+1)),unit(I*r*r*r*r*(p-1)/(p+1)),unit(r*r));
#elif defined(ORDCOUPLE)
        // 1 = marginal-preserving product, 2 = condition on the minimum.
        R f,zero,first,second;
        if(ORDCOUPLE==1||((ORDCOUPLE==3||ORDCOUPLE==5)&&p<7)){
            f=1;
            zero=1+(I-1)*r;
            first=(1-r)*(2*I-1)*r;
            second=(1-r)*I*r*r;
        }else{
            R a=1+(2*I-1)*r;
            R no=1-I*r/a;
            f=I*(1-r)/(1+(I-1)*r);
            zero=a*no*no/(1-r);
            first=I*(1+r)*r*no*no/(1-r);
            second=first*r;
        }
        check(f>0&&zero>0&&first>0&&second>0);
        Z coef=unit(f*r);
        for(int i=0;i<=N;i++)T[i]+=hi(coef*H[max(0,i-b)]);
        mass(b,unit(first),unit(second),unit(r),unit(zero));
#else
        Z coef=unit(I*r);
        for(int i=0;i<=N;i++)T[i]+=hi(coef*H[max(0,i-b)]);
        R c1=I-I*I*r,c2=I*(1-r)-(I*I-1)*r*c1;
        R c3=I*(1-r)-(I*I-1)*r*c2;
        check(0<c2&&c2<=c3&&c3<=c1&&c1<=I);
        mass(b,unit(c1*r),unit(c3*r*r),unit(r));
#endif
    }
    void group(int b,const Z& s,const Z& rho,const Z& w,V& ans){
        check(rho>0&&s>=rho&&s+rho<S&&w>0);
        Z y=(s+rho+1)/2;
#if defined(ORDSMALL)
        // No common factor above 251.  Keep W unchanged, but include F on both arms.
#elif defined(ORDANGLE)
        Z x=2*w,c=(x+hi(rho*rho)+1)/2;
        mass(b,x,hi(x*c),c);
#else
        mass(b,s,hi(s*y),y);
#endif
        H[0]=up(s*T[0],S-y);
        for(int i=1;i<=N;i++){
            int k=max(i-b,0);
            H[i]=hi(s*T[k]+y*H[k]);
        }
        for(int i=0;i<=N;i++)T[i]+=H[i];
        charge(b,T,w,ans);
    }
};
int main(){
    int test,u,ns,ng,n,cnt;
    Z scale;
    cin>>test>>u>>ns>>n>>ng>>scale>>cnt;
    check(cin&&scale==S&&u>=4&&ng>0&&ns>0);
    vector<int> J(ns);
    for(int& k:J)cin>>k;
    V cuts(ng+1);
    for(Z& t:cuts)cin>>t;
int original_max=J.back();
#ifdef ORDCOUPLE
    #ifdef ORDWEIGHT
    J=PriceScale::limits(J.back());ns=int(J.size());
    cout<<"weighted"<<ORDCOUPLE<<',';
    #else
    cout<<"couple"<<ORDCOUPLE<<',';
    #endif
#else
    cout<<"ordcap,";
#endif
    cout<<test<<','<<u<<','<<n<<','<<ng<<','<<cnt<<','<<S<<endl;
    cout<<"J";for(int j:J)cout<<','<<j;cout<<endl;
    cout<<"cuts";for(auto& t:cuts)cout<<','<<t;cout<<endl;
    vector<V> ans(ng,V(ns));
    Table tab(u,J,original_max);int prev=0;
    for(int i=0;i<n;i++){
        int g,b;Z s,r,w;cin>>g>>b>>s>>r>>w;
        check(cin&&0<=g&&g<ng&&1<=b&&prev<=b);prev=b;
        if(!r){
            check(w==0&&s>=3&&s<=251);
            tab.prime(b,int(s.get_ui()),ans[g]);
        }else tab.group(b,s,r,w,ans[g]);
        if(test){
            for(int k=0;k<=tab.N;k++)cout<<"cell,"<<i<<','<<k<<','<<tab.W[k]<<','<<tab.T[k]<<'\n';
        }
        if((i+1)%100==0)cerr<<"groups "<<i+1<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    for(int g=0;g<ng;g++){
        cout<<"fee,"<<g;for(Z& a:ans[g])cout<<','<<a;cout<<endl;
    }
    string word;check(!(cin>>word));
    cerr<<"end groups "<<n<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
