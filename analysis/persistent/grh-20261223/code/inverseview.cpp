// Here: bash code/inverseview.sh 512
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
constexpr int K=4096;
static U w[2][16][K+1];
static string show(B n){
    string s;do{s+=char('0'+n%10);n/=10;}while(n);
    reverse(s.begin(),s.end());return s;
}
struct I {
    B l=0,h=0;
    void add(I r,U n=1){
        chk(r.l<=r.h&&r.h<=(B(1)<<77)&&n<(1ull<<40)&&h+r.h*n>=h);
        l+=r.l*n;h+=r.h*n;
    }
    I div11()const{return {l/11,(h+10)/11};}
    void print(){cout<<" "<<show(l)<<" "<<show(h);}
};
static I power(B x,int k){
    chk(x&&x<(B(1)<<84)&&(k==7||k==8));
    U u=U(x>>64);
    int b=u?127-__builtin_clzll(u):63-__builtin_clzll(U(x));
    int i=int((x*K)>>b)-K;
    chk(i>=0&&i<K);
    int d=b*k/16,r=b*k%16;
    U *v=w[k-7][r];
    return {B(v[i+1])<<16>>d,((B(v[i]+1)<<16)+(B(1)<<d)-1)>>d};
}
static U sixth(U c){chk(c<256);return c*c*c*c*c*c;}
static bool side(U c,U m){return c>=256||sixth(c)>m;}
struct Tot{
    U n=0,ds=0,ws=0,c6=0,add=0,removed=0,pmax=0;
    B vmax=0,second=0;
    I S,Ss,Sd,Sw,Sp,miss;
    void take(U p,U c,U a,U b,int j){
        U m=p/2,d=m/c;
        B W=B(d/a)*(d/b),P=B(a)*b*c*c;
        bool high=P>=1000000||10000*P*P>m,low=side(c,m);
        bool big=side(c,1ull<<j);
        chk((big||high)&&(!big||low)&&W*P==B(m)*m);
        n++;ds+=low;ws+=high;c6+=big;
        I all=power(W,7),u=low?power(B(d)*d,7):I{},v=high?power(W,8).div11():I{};
        I s{max(u.l,v.l),max(u.h,v.h)};
        chk(s.l<=all.h);
        S.add(all);Ss.add(s);Sd.add(u);Sw.add(v);if(high&&!low)Sp.add(v);
        if(s.h>vmax){second=vmax;vmax=s.h;pmax=p;}else second=max(second,s.h);
    }
    void recover(U c,U lo,U hi,U num,U seen,int j){
        chk(num>=seen);
        removed+=seen;
        if(num==seen)return;
        U m0=max(border(lo)/2,10000*c*c*c*c),m1=min(border(hi)/2,sixth(c)-1);
        U d0=(m0+c-1)/c,d1=m1/c;
        chk(c>100&&c<=127&&d0<=d1&&sixth(c)<=(1ull<<j));
        U amt=num-seen;n+=amt;ds+=amt;add+=amt;
        I s{power(B(d1)*d1,7).l,power(B(d0)*d0,7).h};
        S.add(s,amt);Ss.add(s,amt);Sd.add(s,amt);miss.add(s,amt);
        cout<<"extra "<<j<<" "<<lo<<" "<<hi<<" "<<c<<" "<<num<<" "<<seen<<" "<<amt<<" "<<d0<<" "<<d1<<"\n";
    }
    void print(int j){
        if(!n)return;
        cout<<"window "<<j<<" "<<n<<" "<<ds<<" "<<ws<<" "<<c6<<" "<<add<<" "<<removed;
        S.print();Ss.print();Sd.print();Sw.print();Sp.print();miss.print();
        if(j==37)chk(pmax==207307865467ull&&second*1000<vmax*999);
        cout<<" "<<pmax<<" "<<show(vmax)<<"\n";
    }
} t[43];
static void extra(const char*name,U lo,U hi,U labels,U*cnt){
    critical::Stream s;s.read(name);
    chk(s.get()==critical::format&&s.get()==lo&&s.get()==hi);
    U j=s.get();chk(j>=40&&j<=42&&s.get()==labels&&s.get()==0);
    chk(border(lo)>>j==1&&(border(hi)-1)>>j==1);
    U n=s.get(),left=s.get(),big=s.get(),high=s.get(),nt=s.get();
    chk(big<=nt&&high<=nt&&nt<=n&&n<=labels&&n<=left);
    for(U k=0;k<5*nt;k++)s.get();
    U x=0,y=0,all[128]{};
    while(left){
        U a=x,b=y;x=2*((x>>1)+s.get())+1;y=2*((x==a?y>>1:0)+s.get())+1;
        U count=s.get(),val=s.get();
        chk((x>a||(x==a&&y>b))&&count&&count<=left&&val);left-=count;
        if(x==y&&x>100&&x<128&&sixth(x)<=(1ull<<j))all[x]=count;
    }
    chk(s.i==s.b.size());
    for(U c=101;c<128;c+=2)t[j].recover(c,lo,hi,all[c],cnt[c],j);
}
int main(int argc,char**argv){
    chk(argc>=4);ifstream data(argv[1]);
    for(auto &a:w)for(auto &b:a)for(auto &v:b){
        data>>v;chk(data.good()&&v>=(1ull<<58)&&v<=(1ull<<60));
    }
    U lo=0,limit=stoull(argv[2]),last=0;chk(limit<=4096);
    for(int i=3;i<argc;i++){
        critical::Stream s;
        s.read(argv[i]);chk(s.get()==crossdata::version&&s.get()==lo);
        U e=s.get(),labels=s.get();chk(lo<e&&e<=limit&&s.get()==0);
        U len=s.get(),p=0,cnt[128]{};chk(len<=labels&&len<1ull<<23);
        for(U k=0;k<len;k++){
            U z=s.get();chk(z<(1ull<<42));p=(((p>>2)+z)<<2)+3;
            U c=2*s.get()+1,a=2*s.get()+1,b=2*s.get()+1;
            chk(p>border(lo)&&p<=border(e)&&p>last);
            last=p;
            chk((p/2)%c==0&&B(a)*b<=(p/2)/c&&((p/2)/c)%(a*b)==0&&gcd(a,b)==1);
            int j=63-__builtin_clzll(p);chk(j>=23&&j<=42);
            t[j].take(p,c,a,b,j);
            if(j>=40&&c>100)
                for(U d=101;d<=127&&sixth(d)<=(1ull<<j);d+=2)
                    if(c%d==0&&sixth(d)>p/2)cnt[d]++;
        }
        chk(s.i==s.b.size());
        if(lo>=512){chk(++i<argc);extra(argv[i],lo,e,labels,cnt);}
        lo=e;
    }
    chk(lo==limit);for(int j=23;j<=42;j++)t[j].print(j);
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<"cpu "<<double(clock())/CLOCKS_PER_SEC<<" rss "<<r.ru_maxrss<<endl;
}
