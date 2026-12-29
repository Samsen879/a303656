// Here: bash code/cellbudget.sh 16 16
// Positive Euler products for the common divisor u, grouped by q and upper log u.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
#include <gmpxx.h>
#include <ctime>
#include <stdexcept>
using namespace std;
using U=uint64_t;
using V=__uint128_t;
using Z=mpz_class;
constexpr int E=80,H=96;
constexpr V one=V(1)<<E,lim=V(1)<<116;
static void check(bool x){if(!x)throw logic_error("Euler budget");}
static V up(V x,U d){
#ifdef CELL_LOWER
    return x/d;
#else
    return x/d+bool(x%d);
#endif
}
static V mul(V x,U a,U d){
    check(x<lim&&a<=2*d&&d<(U(1)<<41));return x/d*a+up(x%d*a,d);
}
static V add(V x,V y){check(x<lim&&y<lim&&x+y<lim);return x+y;}
static Z wide(V x){return (Z(U(x>>64))<<64)+U(x);}
int main(int argc,char**argv){
    check(argc==3);
    int last=stoi(argv[1]),b=stoi(argv[2]);
    check(last>=5&&last<=17&&b>=1&&b<=8192);
    int n=b*H,m=1<<last;
    vector<V> w(n+1),z(n+1);
    vector<vector<V>> a(last,vector<V>(H+1));
    vector<bool> composite(m);
    vector<int> primes(last);
    w[0]=one;
    for(int p=3;p<m;p+=2)if(!composite[p]){
        if(p<512)for(int k=p*p;k<m;k+=2*p)composite[k]=true;
        int j=31-__builtin_clz(unsigned(p));primes[j]++;
        Z v;mpz_ui_pow_ui(v.get_mpz_t(),p,b);
        int s=mpz_sizeinbase(v.get_mpz_t(),2);
        check(j*b<s&&s<=(j+1)*b);
#ifdef CELL_LOWER
        --s;
#endif
        U l=p<=31?4:2,r=l-1,pp=U(p)*p;
        for(int k=0;k<=H;k++){
            V sum=0;
            for(int i=k*b;i<min(n+1,(k+1)*b);i++)sum=add(sum,w[i]);
            a[j][k]=add(a[j][k],mul(sum,p<=31?4:1,p<=31?3*pp:pp));
        }
        // z is the geometric tail after removing one power, without W(p).
        // A saturated source contributes all shifts to z[n].
        V total=0;
        for(int i=0;i<=n;i++)total=add(total,w[i]);
        for(int i=0;i<n;i++)z[i]=i<s?0:up(add(w[i-s],z[i-s]),p);
        V end=w[n];
        for(int i=n-s;i<n;i++)end=add(end,add(w[i],z[i]));
        z[n]=up(end,p-1);
        check(z[n]<=up(total,p-1)+4*U(n+1));
        // From i push W(p)*w[i] and I(p)*(p-1)/p^2*z[i] up one step.
        for(int i=n;i>=0;i--){
            V h=mul(w[i],l*(r*p-l),r*r*pp);
            V t=mul(z[i],l*(p-1),r*pp);
            auto& target=w[min(n,i+s)];
            target=add(target,add(h,t));
        }
    }
    cout<<"common "<<last<<" "<<b<<" "<<H<<" "<<E<<"\n";
    for(int j=1;j<last;j++){
        cout<<"q "<<j<<" "<<primes[j];for(V t:a[j])cout<<" "<<wide(t);cout<<"\n";
    }
    cout<<"tail";
    for(int k=0;k<=H;k++){
        V t=0;for(int i=k*b;i<min(n+1,(k+1)*b);i++)t=add(t,w[i]);
        cout<<" "<<wide(t);
    }
    cout<<"\n";
    cerr<<"CPU "<<clock()/double(CLOCKS_PER_SEC)<<endl;
}
