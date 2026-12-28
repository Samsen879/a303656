// Here: bash code/primefield.sh 0 4
#include "packed.hpp"
#include <array>
#include <chrono>
#include <ctime>
#include <iostream>
#include <numeric>
#include <sys/resource.h>
using namespace packed;
using namespace std;
using Big=__uint128_t;
constexpr Word scale=59049;
vector<unsigned> primes;
void init(){
    vector<bool> v(1<<19);
    for(unsigned t=3;t<v.size();t+=2)if(!v[t]){
        primes.push_back(t);
        for(unsigned i=3*t;i<v.size();i+=2*t)v[i]=true;
    }
}
string digits(Big x){
    string s;do{s+=char('0'+x%10);x/=10;}while(x);
    reverse(s.begin(),s.end());return s;
}
struct Factors{
    Word z[16];unsigned l=0;
    Word wt=scale;
    void append(Word d){
        chk(l<10);z[l++]=d;
        if(d>31)wt*=2;
        else{chk(wt%3==0);wt=wt/3*4;}
    }
    Factors(Word x,Word q){
        chk(x%q==0);append(q);
        do{x/=q;}while(x%q==0);
        for(Word d:primes){
            if(d*d>x)break;
            if(x%d==0){append(d);do{x/=d;}while(x%d==0);}
        }
        if(x!=1)append(x);
    }
    Word weight(Word n)const{
        Word w=scale;
        for(unsigned i=0;i<l;i++)if(n%z[i]==0){
            if(z[i]>31)w*=2;
            else w=w/3*4;
        }
        return w;
    }
    template<typename Fn>
    void walk(Word d,Word value,Word lo,unsigned i,const Fn& f)const{
        if(d*value<=lo)return;
        if(d==1){f(value);return;}
        while(i<l && d%z[i])i++;
        chk(i<l);Word b=z[i];Word x=d;
        do{x/=b;}while(x%b==0);
        for(Word e=1;;e*=b){
            walk(x,value*e,lo,i+1,f);
            if(e==d/x)break;
        }
    }
};
#ifndef AXISCREDIT_USE_FACTORS
inline Word fourth(Word b){return 400*b*b*b*b;}
inline Word sixth(Word b){return b*b*b*b*b*b;}
Word single[40],joint[40];
Word cutoff(Word M,int j){
    Word x=single[j];while(fourth(x+1)<=M)x++;
    return x;
}
struct Total{
    Word n=0,any=0,both=0,na=0,nc=0;
    Big a=0,c=0,ma=0,mc=0;
    void add(const Entry& e,int j){
        n++;
        Word m=e.p>>1,x=min(e.a,e.b),y=max(e.a,e.b);
        Word r=joint[j];
        if(x<=r && y<256 && fourth(y)<=m)return;
        Word h=gcd(x,y);
        bool one=(y>=256||fourth(y)>m);
        if(h<=r && !one)return;
        Factors f(m,e.q);
        if(one){
            Word l=cutoff(m,j);
            chk(fourth(l)<=m&&fourth(l+1)>m&&l<y);
            any++;Word sum=0;
            f.walk(y,1,l,0,[&](Word d){sum+=d;na++;});
            if(x>l)f.walk(x,1,l,0,[&](Word d){if(y%d){sum+=d;na++;}});
            a+=Big(sum)*f.wt;
            ma+=Big(y)*f.wt;
        }
        if(h>r){
            both++;chk(h<(1ull<<23));
            f.walk(h,1,r,0,[&](Word d){
                c+=Big(d)*d*f.weight(m/d);nc++;
            });
            mc+=Big(h)*h*f.weight(m/h);
        }
    }
    void dump(int j){
        if(!n)return;
        cout<<j<<","<<n<<","<<any<<","<<both<<","<<na<<","<<nc;
        for(auto x:{a,c,ma,mc})cout<<","<<digits(x);
        cout<<"\n";
    }
};
int main(int argc,char**argv){
    chk(argc==3);
    int lo=stoi(argv[1]),hi=stoi(argv[2]);chk(0<=lo&&lo<hi&&hi<=256);
    auto start=chrono::steady_clock::now();
    init();
    for(int j=23;j<39;j++){
        while(fourth(single[j]+1)<=(1ull<<(j-1)))single[j]++;
        while(sixth(joint[j]+1)<=(1ull<<j))joint[j]++;
    }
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
        if((i+1)%4==0||i==hi-1)cerr<<"after "<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    cout<<"counts";for(auto x:ctr)cout<<","<<x;cout<<"\n";
    for(int j=23;j<39;j++)w[j].dump(j);
    sm.dump(0);
    struct rusage z{};getrusage(RUSAGE_SELF,&z);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" KiB "<<z.ru_maxrss<<endl;
}
#endif
