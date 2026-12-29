// Here: bash code/twinview.sh 512
#define BRIDGE_44
#include "packed.hpp"
#include <fstream>
#include <algorithm>
#include <iostream>
#include <numeric>
#include <array>
#include <ctime>
#include <sys/resource.h>
using namespace std;
using namespace packed;
using U=Word;
using B=__uint128_t;
#include "crossdata.hpp"
constexpr int K=2048;
static U w[2][20][K+1],cut[44],tc[44];
static string show(B n){
    string s;do{s+=char('0'+n%10);n/=10;}while(n);
    reverse(s.begin(),s.end());return s;
}
static void plusTo(B&a,B v){chk(a+v>=a);a+=v;}
struct Range{B l,h;};
static Range power(B x,int k){
    chk(x&&x<(B(1)<<84)&&(k==11||k==19));
    U u=U(x>>64);
    int b=u?127-__builtin_clzll(u):63-__builtin_clzll(U(x));
    int i=int((x*K)>>b)-K;
    chk(i>=0&&i<K);
    // Factor 2^(b*k/20)=2^d * 2^(r/20)
    int d=b*k/20,r=b*k%20;
    U *v=w[k==19][r];
    return {B(v[i])<<d,B(v[i+1]+1)<<d};
}
struct Grid{
    B lo=0,hi=0;
    void add(Range v,U d){
        chk(d&&v.l<=v.h&&v.h<(B(1)<<125));
        auto q=[&](B a){return ((a/d)<<10)+(((a%d)<<10)/d);};
        chk((v.h/d)<(B(1)<<118));
        plusTo(lo,q(v.l));plusTo(hi,q(v.h)+bool(v.h && ((v.h%d)<<10)%d));
    }
    void print(){cout<<" "<<show(lo)<<" "<<show(hi);}
};
struct Tot{
    U n=0,k=0,cnt=0,large=0,pmax=0,withT=0;
    Grid C,P,both,bothX,all,product;B ma=0;
    Grid tied[256]{};
    void take(U p,U c,B pr,int j){
        U X=1ull<<j,M=p>>1;
        bool high=pr>=1000000||10000*pr*pr>M;
        bool big=critical::big(c,j),sel=c>cut[j];
        chk(big||high);chk(!sel||big);
        n++;k+=sel;cnt+=high;large+=big;
        if(big&&c<=tc[j]){
            chk(c<256);
            withT++;tied[c].add({B(1)<<44,B(1)<<44},M);
        }
        Range a=power(B(c)*c,19),b=power(pr,11),e=power(pr,19);
        all.add({max(a.l,b.l),max(a.h,b.h)},p-1);
        product.add(e,p-1);
        if(!sel)a={0,0};
        if(high){b.l=b.l*2/3;b.h=(b.h*2+2)/3;}
        else b={0,0};
        Range r={max(a.l,b.l),max(a.h,b.h)};
        C.add(a,p-1);P.add(b,p-1);both.add(r,p-1);bothX.add(r,X);
        B m=(r.h+X-1)/X;
        if(ma<m){ma=m;pmax=p;}
    }
    void print(int j){
        if(!n)return;
        B m=0;U im=0;
        for(U i=0;i<256;i++)if(tied[i].hi>m){m=tied[i].hi;im=i;}
        cout<<j<<" "<<n<<" "<<k<<" "<<cnt<<" "<<large<<" "<<withT<<" "<<im<<" "<<show(m);
        C.print();P.print();both.print();bothX.print();all.print();product.print();
        cout<<" "<<pmax<<" "<<show(ma)<<"\n";
    }
};
static Tot t[44];
int main(int argc,char**argv){
    chk(argc>=5);ifstream data(argv[1]);
    for(int i=23;i<43;i++){data>>cut[i]>>tc[i];chk(data.good());}
    for(auto &a:w)for(auto &b:a)for(auto &v:b){
        data>>v;chk(data.good()&&v>=(1ull<<44)&&v<(1ull<<46));
    }
    U lo=stoull(argv[2]),limit=stoull(argv[3]),last=0;
    chk(lo<limit&&limit<=4096);
    for(int i=4;i<argc;i++){
        critical::Stream s;
        s.read(argv[i]);chk(s.get()==crossdata::version&&s.get()==lo);
        U e=s.get(),labels=s.get();chk(lo<e&&e<=limit&&s.get()==0);
        U len=s.get(),p=0;chk(len<=labels&&len<1ull<<23);
        for(U k=0;k<len;k++){
            U z=s.get();chk(z<(1ull<<42));p=(((p>>2)+z)<<2)+3;
            U c=2*s.get()+1,a=2*s.get()+1,b=2*s.get()+1;
            chk(p>border(lo)&&p<=border(e)&&p>last);
            last=p;
            chk((p/2)%c==0&&B(a)*b<=(p/2)/c&&((p/2)/c)%(a*b)==0&&gcd(a,b)==1);
            int j=63-__builtin_clzll(p);chk(j>=23&&j<=42);
            t[j].take(p,c,B(a)*b*c*c,j);
        }
        chk(s.i==s.b.size());lo=e;
    }
    chk(lo==limit);
    for(int j=23;j<=42;j++)t[j].print(j);
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<"cpu "<<double(clock())/CLOCKS_PER_SEC<<" rss "<<r.ru_maxrss<<endl;
}
