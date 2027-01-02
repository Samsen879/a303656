// Here: bash code/neargcd.sh
#include <iostream>
#include <stdexcept>
#include <algorithm>
#include <array>
#include <vector>
#include <cstdlib>
#include <cstdint>
using namespace std;
using B=__uint128_t;
using U=uint64_t;
static void ck(bool b){if(!b)throw logic_error("integer");}
static string out(B x){
    string s;do{s+=char('0'+x%10);x/=10;}while(x);
    reverse(s.begin(),s.end());return s;
}
static B up(B x,U d){
    ck(x<(B(1)<<127)&&d);
    if(x<=(~U(0))-d)return (U(x)+d-1)/d;
    return (x+d-1)/d;
}
static B scale(B x,U n,U d){
    ck(x<(B(1)<<125)&&n<=2*d&&d<(1ull<<42));
    return (x/d)*n+up((x%d)*n,d);
}
static B down2(B x,int k){if(k>=127)return B(x!=0);return (x>>k)+bool((x&((B(1)<<k)-1)));}
static int bits(B v){U h=v>>64;ck(v>0);return h?128-__builtin_clzll(h):64-__builtin_clzll(U(v));}
#ifdef FREE_FACTORS
constexpr bool whole=true;
#else
constexpr bool whole=false;
#endif
constexpr int E=whole?68:80,K=8,TOP=255,N=K*TOP,L=16;
constexpr B S=B(1)<<E,H=B(1)<<122;
static B a[N+1],w[N+1],t[N+1],b[N+1],z[N+1];
static void prime(U q){
    B m=q*q;m*=m;m*=m;
    int s=bits(m);
    ck(s>=13&&s<=128&&q%2&&q<65536);
    // w collects terminal powers, t collects lower prime powers
    w[0]=up(a[0],q*q-1);t[0]=up(a[0],q-1);z[0]=0;
    for(int i=0;i<=N;i++){
        if(i){
            int j=max(i-s,0);
            w[i]=up(a[j]+w[j],q*q);
            t[i]=up(a[j]+t[j],q);
        }
        if(i>=s-1)z[i]=up(b[i-s+1]+z[i-s+1],q);
        else z[i]=0;
    }
    for(int i=0;i<=N;i++){
        if(q<=31){
            w[i]=up(4*w[i],3);t[i]=up(4*t[i],3);z[i]=up(8*z[i],3);
        }else{t[i]*=2;z[i]*=4;}
        if(whole){
            // Sum over either possible order of the two exponents at positive gap.
            w[i]+=up(2*w[i],q-1);
            t[i]+=up(2*t[i],q-1)+up(a[i]*(q<=31?8:4),(q<=31?3:1)*(q-1));
        }
        a[i]+=t[i];b[i]+=z[i];
        ck(a[i]<H&&b[i]<H);
    }
}
static B A[N+1];
static void block(int k){
    int l=min(10,k/4),h=1<<l;
    U den=k*1000*h, num=1000*h+1620;
    ck(den>4*num);
    int r=(k+1)*K;
    U g=whole?2001:2000;
    for(int i=0;i<=N;i++){
        if(i==0)t[i]=scale(a[0],1000*den,1000*den-g*num);
        else t[i]=a[i]+scale(t[max(i-r,0)],g*num,1000*den);
        if(i>=k*K)b[i]+=scale(b[i-k*K],4*num,den);
        ck(t[i]<H&&b[i]<H);
    }
    for(int i=0;i<=N;i++){
        if(whole){
            // exp(x) <= 1+x+3x^2/5, x=4.001 * num/den <.28
            B y=scale(t[i],4001*num,1000*den);
            t[i]+=y+scale(y,3*4001*num,5*1000*den);
            ck(t[i]<H);
        }
        int j=max(i-r,0);
        // geometric tail for q^{-2a}; k>=16.
        if(i==0)w[i]=t[0]+down2(t[0],2*k-1);
        else w[i]=t[j]+down2(w[j],2*k);
        ck(w[i]<H);
        B x=scale(w[i],722*h+1530,den);
        if(whole)x+=down2(x,k-2);
        A[i]+=down2(x,k);ck(A[i]<H);a[i]=t[i];
    }
}
int main(){
    a[0]=b[0]=S;
    vector<bool> composite(1<<L,false);
    int cnt=0;
    for(int q=3;q<1<<L;q+=2)if(!composite[q]){
        if(q<256)for(int j=q*q;j<1<<L;j+=q)composite[j]=true;
        prime(q);cnt++;
        for(int i=0;i<=N;i++){A[i]+=w[i];ck(A[i]<H);}
    }
    ck(cnt==6541);
    cerr<<"before dyadic "<<out(a[0])<<" "<<out(A[40*K])<<endl;
    for(int k=L;k<TOP;k++)block(k);
    cerr<<"after dyadic "<<out(a[0])<<" "<<out(A[40*K])<<endl;
    cout<<"i m-tail numerator k-mass numerator at 2^"<<E<<"\n";
    for(int i=0;i<=N;i++){
        ck(A[i]<H&&(!i||A[i]<=A[i-1]));
        cout<<i<<" "<<out(A[i])<<" "<<out(b[i])<<"\n";
    }
}
