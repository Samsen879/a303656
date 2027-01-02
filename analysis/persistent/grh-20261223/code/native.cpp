// Here: bash code/native.sh 11 14 7 3 97
// Enumerate all odd smooth D and certify both order labels for 2CD+1.
#include <algorithm>
#include <array>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <sys/resource.h>
#include <vector>
using namespace std;
using W=uint64_t;
using B=__uint128_t;
using I=uint32_t;
constexpr B S=B(1)<<64;
constexpr int J=32;
static void ck(bool b){if(!b)throw logic_error("native order");}
static void add(W& a,B b){ck(b<S&&B(a)+b<S);a+=W(b);}
struct Big {
    W x[4]{};
    void term(int k,B v) {
        while(v){
            ck(k<4);
            B t=B(x[k])+W(v);
            x[k++]=W(t);v=(v>>64)+(t>>64);
        }
    }
    void square(B j,W z){
        if(z==0)return;
        B a=B(z)*z;
        term(0,B(W(a))*W(j));term(1,(a>>64)*W(j));
        term(1,B(W(a))*(j>>64));term(2,(a>>64)*(j>>64));
    }
    string str()const{
        W y[4]={x[0],x[1],x[2],x[3]};string s;
        do{
            B carry=0;
            for(int k=3;k>=0;k--){B v=(carry<<64)+y[k];y[k]=W(v/10);carry=v%10;}
            s.push_back(char('0'+int(carry)));
        }while(y[0]||y[1]||y[2]||y[3]);
        reverse(s.begin(),s.end());return s;
    }
};
struct Mod {
    W p,R,neg;
    explicit Mod(W p0):p(p0),R(S%p),neg(1){
        for(int i=0;i<6;i++)neg*=2-p*neg;
        neg=0-neg;ck(p*neg==~W(0));
    }
    W mul(W a,W b)const{
        B z=B(a)*b;W v=(z+B(W(z)*neg)*p)>>64;
        return v>=p?v-p:v;
    }
    W power(W a,W n)const{
        W x=B(a)*R%p,y=R;
        while(n>1){if(n&1)y=mul(y,x);x=mul(x,x);n>>=1;}
        return mul(y,x);
    }
    // On return, h is the order at primes. A nonzero witness is a difference
    // for the full l-adic exponent of D if no division has taken place.
    W reduce(W base,W l,W& h)const{
        W a=power(base,h/l);
        if(a!=R)return a>R?a-R:p-(R-a);
        h/=l;
        while(h%l==0&&power(base,h/l)==R)h/=l;
        return 0;
    }
};
struct Cell{
    W lo=0,hi=0,vl=0,vh=0;
    void sum(const Cell& a){
        add(lo,a.lo);add(hi,a.hi);add(vl,a.vl);add(vh,a.vh);
    }
};
vector<I> primes;
struct Parts {
    I f[16],n=0,shift=0,den=1;
    B j=B(1)<<J;
    Parts(W r,I q){
        W m=r;
        for(I l:primes){
            if(l>=q||m==1)break;
            if(m%l)continue;
            ck(n<15);f[n++]=l;
            W a=1;
            do{a*=l;m/=l;}while(m%l==0);
            I d=l<=31?4:2,h=d-1;
            shift+=d==4?2:1;den*=h;
            ck(j%d==0);
            j=(j/d)*(a==l?W(h)*l-d:(a-a/l)*h);
        }
        ck(m==1&&shift<=J&&j>0&&j<=(B(r)<<J));
        f[n++]=q;
    }
    // Zero for rejection. Otherwise return D/H and set D/gcd(h,g).
    W certify(W p,W D,W &k)const{
        for(I l:primes){
            if(l>211)break;
            if(p%l==0)return 0;
        }
        Mod z(p);
        if(z.power(9,D)!=z.R||z.power(25,D)!=z.R)return 0;
        W h=D,g=D,v=z.R;
        for(I i=0;i<n;i++){
            W x=z.reduce(9,f[i],h),y=z.reduce(25,f[i],g);
            if(!x&&!y)return 0;
            v=z.mul(v,x?x:y);
        }
        if(gcd(v,p)>1)return 0;
        k=D/gcd(h,g);
        ck(lcm(h,g)==D&&B(D+1)*(D+1)>p);
        return D/max(h,g);
    }
};
static W price16(W D,W k,W t){
    if(D<=300001)return 16*t;
    if(t==1||16*B(k)*k<=D)return 16;
    // Rounded up to sixteenths. See UNIFORM (172).
    ck(D<(W(1)<<55)&&k<=D&&B(t)*t<=k);
    B v=(B(41)*41*41*k*k+D-1)/D;
    W a=16,b=16*t;
    while(b>a+1){
        W m=(a+b)/2;
        if(B(m)*m*m>=v)b=m;
        else a=m;
    }
    ck(b==16*t||B(b)*b*b>=v);
    return b;
}
#ifdef CAL_PANEL
#include "panel.hpp"
#endif
struct Run {
    W edge,T,C,budget=90000000;
    vector<W> rs;
    void build(W m,int j){
        ck(rs.size()<budget);
        rs.push_back(m);
        for(int i=0;i<j;i++){
            I l=primes[i];if(m>T/l)break;
            build(m*l,i+1);
        }
    }
    void run(int i,W high){
        I q=primes[i];
        T=high/q;
        rs.clear();rs.reserve(budget);
        build(1,i);
        sort(rs.begin(),rs.end());
        ck(rs.front()==1&&adjacent_find(rs.begin(),rs.end())==rs.end());
        vector<Cell> a(rs.size());
        W countD=0,hits=0,single=0,seven=0,special=0,maxC=0,maxT=0,weight=0,peak=0,tests=0;
        for(size_t u=0;u<rs.size();u++){
            W r=rs[u];Parts part(r,q);Cell& c=a[u];
            for(W D=r*q;;){
                countD++;
                B den=B(part.den)*D;
                B scale=S<<part.shift;
#ifdef CAL_PANEL
                cp::Price calc;
#else
                if(2*D>=edge){add(c.vl,scale/(16*den));add(c.vh,(scale+16*den-1)/(16*den));}
#endif
                W h=0,cap=0;
                for(W v=1;v<=C;v+=2){
                    W p=2*v*D+1;
                    if(p<=edge||D<=2*v)continue;
                    tests++;
#ifdef CAL_PANEL
                    calc.one(v,D,p);
#endif
                    W k=0,t=part.certify(p,D,k);
                    if(!t)continue;
                    hits++;h++;single+=(v==1);seven+=(v<=7);
                    maxC=max(maxC,v);maxT=max(maxT,t);
                    W b=price16(D,k,t);
                    special+=(b>16);add(cap,b);add(weight,b);
                }
#ifdef CAL_PANEL
                calc.finish(c,part,scale,den);
#endif
                if(h){
                    ck(cap<=((~B(0))-16*den)/scale);
                    peak=max(peak,h);
                    add(c.lo,scale*h/den);
                    add(c.hi,(scale*cap+16*den-1)/(16*den));
                }
                if(D>high/q)break;
                D*=q;
            }
        }
        // Right-to-left suffix transforms along each prime-power coordinate.
        for(int j=0;j<i;j++){
            W l=primes[j];
            size_t k=rs.size();
            size_t start=upper_bound(rs.begin(),rs.end(),T/l)-rs.begin();
            for(size_t t=start;t--;){
                W v=rs[t]*l;
                while(k>0&&rs[k-1]>=v)--k;
                ck(k<rs.size()&&rs[k]==v&&k>t);
                a[t].sum(a[k]);
            }
        }
        array<Big,6> fee{};
        W plus=0;
        for(size_t t=0;t<rs.size();t++){
            Parts part(rs[t],q);
            auto& c=a[t];ck(c.lo<=c.hi&&c.vl<=c.vh);
            W x=c.lo>c.vh?c.lo-c.vh:0;
            W y=c.hi>c.vl?c.hi-c.vl:0;
            plus+=x>0;
            W values[]={c.lo,c.hi,x,y,c.vl,c.vh};
            for(int n=0;n<6;n++)fee[n].square(part.j,values[n]);
        }
        cout<<q<<","<<countD<<","<<rs.size()<<","<<tests<<","<<hits<<","<<single<<","<<seven
            <<","<<weight<<","<<special<<","<<maxC<<","<<maxT<<","<<peak<<","<<plus;
        for(auto& f:fee)cout<<","<<f.str();
        cout<<endl;
        rusage ru{};getrusage(RUSAGE_SELF,&ru);
        cerr<<"q "<<q<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<" KiB "<<ru.ru_maxrss<<endl;
    }
};
int main(int argc,char**argv){
    ck(argc==6);
    int lo=stoi(argv[1]),b=stoi(argv[2]),c=stoi(argv[3]),l=stoi(argv[4]),h=stoi(argv[5]);
    ck(lo>=9&&lo<=60&&b>=10&&b<=54&&c>0&&c<=127&&c%2&&l>=3&&l<=h&&h<=251);
    Run run;
    run.edge=W(1)<<lo;run.C=c;
    W high=(W(1)<<b)-1;
    ck(B(2)*c*high+1<(S>>2));
    // Ensure no candidate D fails the D>2C cut.
    ck(run.edge>=4*W(c)*c+1);
    for(I p=3;p<=251;p+=2){
        bool ok=true;
        for(I t:primes)if(p%t==0){ok=false;break;}
        if(ok)primes.push_back(p);
    }
#ifdef CAL_PANEL
    cp::init();
#endif
    cout<<"q,orders,r,tests,hits,c1,c7,weight16,special,cmax,tmax,multiplicity,plus,lo,hi,dl,dh,ul,uh"<<endl;
    for(int i=0;primes[i]<=I(h);i++){
        if(primes[i]>=I(l))run.run(i,high);
        if(primes[i]==251)break;
    }
}
