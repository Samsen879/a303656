// Replay here: bash code/model.sh
// Euler importance sampler for the ORIGINAL (9) kernel. All output is HEURISTIC.
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <random>
#include <stdexcept>
#include <vector>
using namespace std;
using U=uint64_t;
using I=uint32_t;
constexpr int NM=7,NB=19,SP=4;
constexpr double PI2=1.23370055013616982735; // sum of inverse squares of odd integers
void insist(bool b){if(!b)throw logic_error("sampling invariant");}
mt19937_64 gen;
// 52 bits with neither endpoint
double uni(){return (double(gen()>>12)+0.5)*0x1p-52;}
int geo(double r){int i=0;while(uni()<r)++i;return i;}
int band(I q){
    const I border[]={3,31,97,997,9973,99991,999983,9999991,99999989};
    int k=0;while(k<9&&q>border[k])++k;return k;
}
double tilt(int k,bool pair){
    constexpr double t[2][6]={{1.93,.64,.44,.235,.09,.015},{.94,.275,.145,.060,.012,0}};
    return t[pair][min(k,5)];
}
struct Place{
    I l;
    double s,one,both,prob,logl;
    // prob = P(min(i,j)>0 | max(i,j)>0)
};
struct Dist{
    vector<Place> loc;
    vector<double> tops;
    int k;bool pair;
    double power;
    Dist(int b,bool off,const vector<I>& ps):k(b),pair(off),power(tilt(k,pair)){
        double s=0,Z=0;
        for(I l:ps){
            int j=band(l);if(j>k)break;
            double v=log(l);
            if(j==k) {
                double d=expm1(v*((pair?1.:2.)-power));
                Z+=exp(s)*(l<=31?4./3:1.)/(pair?d*d:d);
            }
            tops.push_back(Z);
            if(k==0){loc.push_back({l,0,0,0,0,v});break;}
            double one=exp(v*(power-1)),both=pair?exp(v*(2*power-1)):0;
            double B=(pair?2:1)*one/(1-one);
            double A=(1+B)*both/(1-both);
            s+=log1p((l<=31?4./3:2.)*(A+B));
            loc.push_back({l,s,one,both,A/(A+B),v});
        }
        insist(Z>0&&isfinite(Z));
    }
};
struct Entry {
    I l;
    int e[2];
    bool top;
};
struct Draw{
    vector<Entry> loc;
    mpz_class n[2],p[2];
    double logs=0,z=1;
    U c[2]{};
    void push(I l,int i,int j,bool top,double v){
        loc.push_back({l,{i,j},top});logs+=(i+j)*v;
        for(int d=0;d<2;d++){
            int e=d?j:i;
            if(e){
                for(int t=0;t<e;t++)n[d]*=l;
                z*=1-1./l/l;
            }
        }
    }
    void sample(const Dist &F){
        logs=0;z=1;n[0]=n[1]=1;loc.clear();
        size_t a=upper_bound(F.tops.begin(),F.tops.end(),uni()*F.tops.back())-F.tops.begin();
        if(a==F.tops.size())--a;
        auto &q=F.loc[a];insist(band(q.l)==F.k);
        double r=exp(q.logl*(F.power-(F.pair?1:2)));
        int i=1+geo(r),j=F.pair?1+geo(r):0;
        push(q.l,i,j,true,q.logl);
        for(size_t b=0;b<a;){
            double u=(b?F.loc[b-1].s:0)-log(uni());
            b=upper_bound(F.loc.begin()+b,F.loc.begin()+a,u,
                    [](double v,const Place &x){return v<x.s;})-F.loc.begin();
            if(b==a)break;
            const auto &x=F.loc[b++];
            int e=0,t=0;
            if(F.pair&&uni()<x.prob){
                e=1+geo(x.both);
                if(uni()<2*x.one/(1+x.one))t=1+geo(x.one);
            }else t=1+geo(x.one);
            int left=e+t,right=e;
            if(F.pair&&(gen()&1))swap(left,right);
            push(x.l,left,right,false,x.logl);
        }
        for(int d=0;d<=int(F.pair);d++){
            do{
                U m=U(1/uni());c[d]=m*2-1;
                if(uni()<=.5*m*(m+1.)/c[d]/c[d])break;
            }while(true);
            p[d]=n[d]*(2*c[d])+1;
        }
    }
};
int win(const mpz_class &p,const mpz_class &D){
    if(p<=10000000)return -1;
    if(p<=4000000000UL)return int(mpz_sizeinbase(p.get_mpz_t(),2))-24; // 0..8
    if(D<=300001){
        if((p==5415470351UL&&D==295121)||(p==8705089891UL&&D==178215))return 8;
        return -1;
    }
    int b=mpz_sizeinbase(p.get_mpz_t(),2);
    const int edges[]={36,40,48,56,64,80,96,128,192};
    int idx=9;
    for(int e:edges)idx+=b>e;
    insist(idx<NB);
    return idx;
}
struct Loss { int a=0,b=0; };
static Loss simulated(I l,int e){
    if(!e)return {};
    double u=uni()*(1.+l);
    if(u>=2)return {};
    int w=1;while(w<e&&uni()<1./l)w++;
    return u<1?Loss{w,0}:Loss{0,w};
}
int missing(const mpz_class &p,mpz_class t,I base,I l,int cap){
    mpz_class v;
    for(int k=0;k<cap;k++){
        mpz_divexact_ui(t.get_mpz_t(),t.get_mpz_t(),l);
        mpz_set_ui(v.get_mpz_t(),base);
        mpz_powm(v.get_mpz_t(),v.get_mpz_t(),t.get_mpz_t(),p.get_mpz_t());
        if(v!=1)return k;
    }
    return cap;
}
bool actual(const Draw &x,int d,vector<Loss>& out){
    const mpz_class &n=x.n[d],&p=x.p[d];
    if(x.c[d]>1){
        mpz_class v;
        for(int base:{9,25}){
            mpz_set_ui(v.get_mpz_t(),base);
            mpz_powm(v.get_mpz_t(),v.get_mpz_t(),n.get_mpz_t(),p.get_mpz_t());
            if(v!=1)return false;
        }
    }
    out.clear();
    for(auto &t:x.loc){
        int e=t.e[d];
        Loss u{missing(p,n,9,t.l,e),missing(p,n,25,t.l,e)};
        if(min(u.a,u.b)>0)return false;
        out.push_back(u);
    }
    return true;
}
double powi(double p,int i){double r=1;while(i--)r*=p;return r;}
double ratio(const Draw &x,const vector<Loss>& A,const vector<Loss>& B,bool pair,bool &shortaxis){
    double a=1,b=1,c=1,d=1,g=1,h=1;
    for(size_t i=0;i<x.loc.size();i++){
        auto &t=x.loc[i];auto m=A[i],n=B[i];
        a*=powi(t.l,m.a);b*=powi(t.l,m.b);
        if(pair){
            c*=powi(t.l,n.a);d*=powi(t.l,n.b);
            if(!t.top){
                int v=t.e[0],w=t.e[1],k=min(v,w);
                g*=powi(t.l,k-min(v-m.a,w-n.a));
                h*=powi(t.l,k-min(v-m.b,w-n.b));
            }
        }
    }
    double s=min(a,b),u=min(c,d);
    auto flag=[&](int j,double z){
        int f=mpz_sizeinbase(x.p[j].get_mpz_t(),2)-1;
        return log2(x.c[j]*z)>.115*f;
    };
    shortaxis=flag(0,s)||(pair&&flag(1,u));
    double v=pair?min(min(u*a,s*c)/g,min(u*b,s*d)/h):s;
    insist(v>0&&v<=s*u*1.00000001&&isfinite(v));
    return v;
}
struct Stat {
    double sum=0,sq=0,largest=0;
    U hits=0;
    void add(double v){
        insist(v>=0&&isfinite(v));
        if(v==0)return;
        hits++;sum+=v;sq+=v*v;largest=max(largest,v);
    }
};
struct Batch {
    Stat data[NM][NB][2][2]{};
    Draw x;
    vector<Loss> r[2],act[2];
    void run(const Dist &F,U count,const vector<I>& ps){
        for(U rep=0;rep<count;rep++){
            x.sample(F);
            if(F.pair&&x.p[0]==x.p[1])continue;
            int i=win(x.p[0],x.n[0]),j=F.pair?win(x.p[1],x.n[1]):i;
            if(i<0||j<0)continue;
            int b=max(i,j),cross=min(i,j)<9&&b>=9;
            double base=F.tops.back()*exp(-F.power*x.logs)*x.z*PI2*(F.pair?PI2:1.);
            double v[3]={1,1,1};
            bool prime=true,good[2]{};
            double w[2]={1,1};
            for(int d=0;d<=int(F.pair);d++){
                long e=0;
                double m=mpz_get_d_2exp(&e,x.p[d].get_mpz_t());
                double prob=2/(log(m)+e*log(2.));
                v[0]*=prob;
                for(I l:ps){
                    if(l>211)break;
                    if(mpz_divisible_ui_p(x.p[d].get_mpz_t(),l))prob=0;
                    else prob*=l/(l-1.);
                    if(l==31)v[1]*=prob;
                    if(!prob&&l>=31)break;
                }
                v[2]*=prob;
                prime=prime&&prob>0&&mpz_probab_prime_p(x.p[d].get_mpz_t(),20)!=0;
            }
            r[0].clear();r[1].clear();
            for(auto &t:x.loc){
                for(int d=0;d<2;d++)r[d].push_back(simulated(t.l,t.e[d]));
            }
            bool flag=false;
            double L=ratio(x,r[0],r[1],F.pair,flag);
            for(int z=0;z<=2;z++)data[z][b][cross][flag].add(base*v[z]*L);
            if(!prime)continue;
            data[3][b][cross][flag].add(base*L);
            for(int d=0;d<=int(F.pair);d++){
                if(x.c[d]>7)continue;
                good[d]=actual(x,d,act[d]);
                if(good[d]){
                    w[d]=double(x.c[d])*x.c[d];
                    for(auto &t:x.loc)if(t.e[d])w[d]/=1-1./t.l/t.l;
                }
            }
            for(int z=4;z<NM;z++){
                U lim=(1u<<(z-3))-1;
                bool a=x.c[0]<=lim,o=F.pair&&x.c[1]<=lim;
                if((a&&!good[0])||(o&&!good[1]))continue;
                double v0=base*(a?w[0]:1)*(o?w[1]:1);
                double f=ratio(x,a?act[0]:r[0],o?act[1]:r[1],F.pair,flag);
                data[z][b][cross][flag].add(v0*f);
            }
        }
    }
    void print(int id,int k,bool pair,U n){
        for(int z=0;z<NM;z++)for(int b=0;b<NB;b++)for(int c=0;c<2;c++)for(int f=0;f<2;f++){
            auto &v=data[z][b][c][f];
            if(v.hits)cout<<"row,"<<id<<","<<k<<","<<pair<<","<<z<<","<<b<<","<<c<<","<<f<<","<<v.hits<<","<<v.sum/n<<","<<v.sq/n/n<<","<<v.largest/n<<"\n";
        }
    }
};
#ifndef MODEL_LIBRARY
int main(int argc,char**argv){
    if(argc!=7)throw invalid_argument("seed batches scale k0 k1 batchoffset");
    U seed=stoull(argv[1]);int batches=stoi(argv[2]),scale=stoi(argv[3]),k0=stoi(argv[4]),k1=stoi(argv[5]),bo=stoi(argv[6]);
    insist(k0>=0&&k0<=k1&&k1<=8&&scale>0&&batches>0);
    I Q=k1>7?100000000:k1>6?10000000:k1>5?1000000:100000;
    vector<bool> comp(Q+1);vector<I> ps;
    for(I p=3;p<=Q;p+=2)if(!comp[p]){
        ps.push_back(p);
        if(p<=Q/p)for(I i=p*p;i<=Q;i+=2*p)comp[i]=true;
    }
    cout<<setprecision(17);
    // scale is number of samples per unit per batch
    const int sizes[2][9]={{1,6,8,12,6,2,1,1,1},{1,7,15,50,40,19,6,2,1}};
    for(int k=k0;k<=k1;k++)for(int off=0;off<2;off++){
        Dist dist(k,off,ps);
        for(int b=bo;b<bo+batches;b++){
            U n=U(scale)*sizes[off][k];
            U s=seed+U(b)*1000+2*k+off;
            gen.seed(s);
            cout<<"run,"<<b<<","<<k<<","<<off<<","<<n<<","<<s<<","<<dist.power<<","<<dist.tops.back()<<"\n";
            Batch B;B.run(dist,n,ps);B.print(b,k,off,n);
        }
        cerr<<"band "<<k<<" pair "<<off<<" N "<<U(scale)*sizes[off][k]*batches<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<"\n";
        cout.flush();
    }
}

#endif
