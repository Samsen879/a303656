// Here: bash code/lightmoment.sh 0 32
#include "packed.hpp"
#include <gmpxx.h>
#include <algorithm>
#include <chrono>
#include <ctime>
#include <iostream>
#include <numeric>
#include <sys/resource.h>
using namespace packed;
using namespace std;
using U=__uint128_t;
using Z=mpz_class;
Z wide(U x){Z z=Word(x>>64);z<<=64;z+=Word(x);return z;}
constexpr Word S=1024;
string digits(U x){
    string s;
    do{s+=char('0'+x%10);x/=10;}while(x);
    reverse(s.begin(),s.end());return s;
}
Z power(Z x,int m){Z w=x;while(--m)w*=x;return w;}
struct Total{
    Word n=0,c=0,u=0,v=0;
    U base=0,low=0,high=0,psi=0,theta=0;
    void add(const Entry& e,int j){
        Word a=min(e.a,e.b),b=max(e.a,e.b);
        n++;
        if(a==1)return; // Y=1
        Word M=e.p>>1,C=gcd(a,b);
        U P=U(a)*b;
        chk(a<=M&&b<=M&&P<(U(1)<<46)&&C<(1ull<<23));
        U z=P*P;
        base+=U(C)*C;
        if(a==C||z<=U(M)*C*C*C){
            U w=U(C)*C*S;
            if(C>1){
                c++;
                low+=w;high+=w;
            }
            return;
        }
        if(C==1){
            if(z<=M)return;
            if(z<=32*M&&power(wide(z),25)<=(power(Z(M),25)<<(3*j)))return;
        }
        // For a>1 the integer cap a is >=3. 2^(j/25)<3 in this run.
        chk(a>=3&&a<(1ull<<25));
        if(z>=U(M)*a*a*a){
            U w=U(a)*a*S;
            u++;low+=w;high+=w;psi+=w;theta+=w;
            return;
        }
        v++;
        // floor and ceil of S*(P^2/M)^(2/3), checked strictly below the cap.
        Z target=wide(z)*wide(z)*S*S*S,den=Z(M)*M;
        auto pow3=[&](U t)->Z{Z y=wide(t);return den*y*y*y;};
        U l=U(S)*C*C,h=U(S)*a*a;
        chk(pow3(l)<target&&pow3(h)>target);
        while(l+1<h){
            U t=(l+h)>>1;
            if(pow3(t)<=target)l=t;else h=t;
        }
        if(pow3(l)==target)h=l;
        low+=l;high+=h;psi+=l;theta+=h;
    }
    void dump(int j){
        if(!n)return;
        cout<<j<<","<<n<<","<<c<<","<<u<<","<<v;
        for(auto x:{base,low,high,psi,theta})cout<<","<<digits(x);
        cout<<"\n";
    }
};
int main(int argc,char**argv){
    chk(argc==3);
    int lo=stoi(argv[1]),hi=stoi(argv[2]);chk(0<=lo&&lo<hi&&hi<=256);
    auto start=chrono::steady_clock::now();
    Total w[39],sm;
    Word ctr[packed::count]{};
    for(int i=lo;i<hi;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                Entry e=f.next();
                int j=63-__builtin_clzll(e.p);
                chk(j>=23&&j<39);
                w[j].add(e,j);ctr[s]++;
                if(e.q<=31)sm.add(e,j);
            }
        }
        if((i+1)%8==0||i==hi-1)cerr<<"after "<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    cout<<"counts";for(auto x:ctr)cout<<","<<x;cout<<"\n";
    for(int j=23;j<39;j++)w[j].dump(j);
    sm.dump(0);
    struct rusage z{};getrusage(RUSAGE_SELF,&z);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" KiB "<<z.ru_maxrss<<endl;
}
