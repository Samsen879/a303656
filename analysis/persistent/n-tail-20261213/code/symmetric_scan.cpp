// Exploratory only. Here: TMPDIR="$PWD/.work" g++ -O3 -Wall -Wextra -std=c++17 code/symmetric_scan.cpp -o .work/sym_scan && timeout 600 .work/sym_scan .work/rays2b.bin 400000000
#define RAYDATA_LIBRARY
#include "raydata.cpp"
#include <iomanip>
#include <cmath>
#include <map>
const double weights[]={128,16,3,1.75,1.25,1.0625};
double kk(u32 q){return q<=31?4./3:25./16;}
double rate(u32 q){return q<=31?4./3:1.25;}
u32 Y;
vector<u32> primes;
struct Cell{u32 D,u,p;};
struct State{
    u32 D,r,q,u,s,p;
    u32 f[11]{},e[11]{},cnt=0;
    double J=1,mean=0,inc=0;
    u32 K=0;
    double T;
    u32 cap(u64 n){
        double t=ceil(cbrt(n));
        double ratio=n<27000000?3:2.05;
        double P=max(Y,2*D+1);
        double z=ratio*t;
        if(10*P<=21*t*t)z=max(z,floor(n/P)+ceil(sqrt(P)));
        return floor(z);
    }
    u32 split(u32 a){
        u32 g[11];u32 m=0;
        for(u32 i=0;i<=cnt&&a>1;i++){
            u32 l=i<cnt?f[i]:q;
            if(a%l==0){
                u32 v=1;
                do{a/=l;v*=l;}while(a%l==0);
                g[m++]=v;
            }
        }
        check(a==1);
        if(m<=1)return 1;
        u32 best=0;
        for(u32 k=0;k<(1u<<(m-1));k++){
            u32 a=1,b=1;
            for(u32 j=0;j<m;j++)if(k>>j&1)a*=g[j];else b*=g[j];
            best=max(best,min(a,b));
        }
        return best;
    }
    void use(u32 l,u32 t){
        f[cnt]=l;e[cnt++]=t;
        J*=rate(l)*((t+1.)*(l-1)+1)/(l-1+rate(l));
    }
    void fac(){
        u32 a=r;
        for(u32 l:primes){
            if(l>a/l)break;
            if(a%l)continue;
            u32 i=0;do{i++;a/=l;}while(a%l==0);use(l,i);
        }
        if(a>1)use(a,1);
    }
    void walk(u32 i,u32 d,double prob){
        if(i<cnt){
            u32 l=f[i];
            prob/=((e[i]+1.)*(l-1)+1);
            for(u32 j=0;j<e[i];j++){
                walk(i+1,d,prob*(l-1));d*=l;
            }
            walk(i+1,d,prob*l);return;
        }
        u32 v=gcd(u,d),b=u/v,a=D/d,t=split(a/b);
        u32 x=b*t,y=a/t;
        u32 k=min(x,cap(u64(a)*b));
        double z=min(double(K)*K,double(K)*k);
        z=min(z,double(K)+double(x-1)*(y-1)-(b-1));
        mean+=prob*v*z/u/u;
        inc+=prob;
    }
    double score(){
        s=D/u;
        u32 b=split(s);
        if(b==1)return 1;
        K=min(u*b,cap(u64(D)*u));
        T=double(K)*b/u;
        if(T<=1)return 1;
        walk(0,1,1);
        check(abs(inc-1)<1.e-10&&mean<=T*1.00000001);
        return sqrt(max(1.,mean));
    }
};
int main(int argc,char**argv){
    check(argc==3);
    rlimit lim{512ull<<20,512ull<<20};check(!setrlimit(RLIMIT_AS,&lim));
    ifstream in(argv[1],ios::binary);Y=stoul(argv[2]);
    for(u32 x=3;x<50000;x+=2){
        bool good=true;for(u32 l:primes){if(l>x/l)break;if(x%l==0){good=false;break;}}
        if(good)primes.push_back(x);
    }
    Record v;
    vector<Cell> panel;
    u32 top=0;size_t pos=0;
    double C=1,ans[7]{},raw[7]{},flat[7]{},taper[7]{},maxscore=0,worst=0,high=0,ratio=0;
    u32 ct=0,changed=0,worstD=0,worstu=0;
    auto done=[&](){
        if(!panel.size())return;
        sort(panel.begin(),panel.end(),[](Cell a,Cell b){return a.D<b.D;});
        while(pos<primes.size()&&primes[pos]<top){u32 l=primes[pos++];C*=1+rate(l)/(l-1);}
        u32 k=band(top);
        double scale=weights[k]*kk(top)*C/(top-1);
        if(top>50000)scale*=pow(log(top)/log(50000.),1.25);
        size_t i=0;
        while(i<panel.size()){
            auto [D,u,p]=panel[i];
            State s{};s.D=D;s.r=strip(D,top);s.q=top;s.fac();
            double x=0,c=0,z=0,t=0;
            for(;i<panel.size()&&panel[i].D==D;i++){
                State a=s;a.u=panel[i].u;a.p=panel[i].p;
                double y=a.score();x+=y;c++;
                z+=max(1.,sqrt(a.T));
                t+=a.p>2*D+1?y:1;
                ct++;
                if(y>1){
                    changed++;
                    double l=double(a.u)/a.s/a.s;
                    if(worst<l){worst=l;worstD=D;worstu=a.u;}
                    if(a.u>=u64(a.s)*a.s)high=max(high,y);
                    maxscore=max(maxscore,y);
                    ratio=max(ratio,a.mean/(1.+pow(double(a.s)*a.s/a.u,2./3)));
                }
            }
            double w=scale*s.J/D;
            for(auto j:{k,6u}){
                ans[j]+=w*x*x;flat[j]+=w*c*c;raw[j]+=w*z*z;taper[j]+=w*t*t;
            }
        }
        panel.clear();
    };
    while(in.read((char*)&v,sizeof v)){
        if(v.p<=Y)continue;
        if(v.q!=top){done();top=v.q;}
        panel.push_back({lcm(v.h,v.g),gcd(v.h,v.g),v.p});
    }
    done();
    cout<<setprecision(14)<<"n changed maxscore worst D u high ratio "<<ct<<" "<<changed<<" "<<maxscore<<" "<<worst<<" "<<worstD<<" "<<worstu<<" "<<high<<" "<<ratio<<"\n";
    for(int i=0;i<=6;i++)cout<<i<<" "<<flat[i]<<" "<<taper[i]<<" "<<ans[i]<<" "<<raw[i]<<"\n";
}
