// Here: bash code/pastfixed.sh 32768 (requires the labels from past.sh)
#define SELECTOR_LIBRARY
#include "selector.cpp"
#include <ctime>
namespace oldfixed {
constexpr U unit=1ull<<48,drop=1ull<<32;
constexpr int maxr=135135;
int spf[maxr+1],tiny[maxr+1],fast[maxr+1];
U cutoff;
U orbits=0,classified=0,combined=0;
vector<int> freq(10000001),visit;
int groups=0;
void fill(){
    for(int p=2;p<=maxr;p++)if(!spf[p])for(int k=p;k<=maxr;k+=p)spf[k]=p;
    for(int i=3;i<=maxr;i+=2)for(int n=i;n>1;){
        int p=spf[n];
        if(p<=31)tiny[i]++;else fast[i]++;
        do{n/=p;}while(n%p==0);
    }
}
struct P {
    U p,q,h,g,n,D,m,l,r;
    U A=0,B=0;
    U Z,C,Fh,Fg,Fn;
    T diag;
    array<U,4> E,mean;array<T,4> lin;
    bool on[4]{};
    P(U p,U q,U h,U g):p(p),q(q),h(h),g(g){
        check(p<10000000&&q>31&&h&&g&&p%4==3);
        U P=p-1;
        n=gcd(h,g);D=h/n*g;check(D%q==0&&P%(2*D)==0);
        m=h;l=g;while(m%q==0)m/=q;while(l%q==0)l/=q;
        r=lcm(m,l);check(r<=maxr);
        U a=P/h,b=P/g,c=P/D;
        T N=T(a)*b,e=a+b+c-3;check(N>e);
        U rt=root(T(p)<<20);
        U hi=min<T>(min(h,g),((T(p-2)+e)*1024+(N-1-e)*rt)/(1024*N));
        T J=T(D)*n;
        Z=small(up(unit,D));
        C=small(up(T(unit)*rt,1024*J));
        T low=T(unit)*(rt-1025)/(1024*J);
        Fh=small(low*h/P);Fg=small(low*g/P);Fn=small(low*n/P);
        diag=mul(T(Z)*Z,D/n);
        for(int o=0;o<4;o++){
            on[o]=T(powm(3,D*(o/2),p))*powm(5,D*(o%2),p)%p==P;
            U f=D<=cutoff?exact(o):hi;
            check(f>0&&f<=hi);
            E[o]=f;
            mean[o]=small(up(T(unit)*f,J));
            lin[o]=up(mul(T(Z)*Z,f),T(n)*n);
        }
        // The local pair is multiplied by r/v, a unit modulo this power.
        for(U d=r;d>1;){
            U t=spf[d],v=1;
            do{v*=t;d/=t;}while(d%t==0);
            U x=powm(9,D/v,p),y=powm(25,D/v,p);
            bool flip=D/g%t==0;
            if(!flip)swap(x,y);
            U i=0,z=1;
            for(;i<v&&z!=y;i++)z=z*x%p;
            check(i<v&&z==y);
            A+=(flip?i:1)*(r/v);
            B+=(flip?1:i)*(r/v);
        }
        A%=r;B%=r;
        check(gcd(gcd(A,B),r)==1);
    }
    U exact(int o)const{
        U hi=0,zero=0;
        visit.clear();
        U y=(o&1)?5:1;
        for(U j=0;j<g/n;j++,y=y*25%p){
            U x=o>=2?3:1;
            for(U i=0;i<h;i++,x=x*9%p){
                U w=x+y;
                if(w>=p)w-=p;
                if(!w){zero++;continue;}
                U id=1;
                for(U a=n;a;a>>=1){
                    if(a&1)id=id*w%p;
                    w=w*w%p;
                }
                if(freq[id]++==0)visit.push_back(id);
                hi=max(hi,U(freq[id]));
            }
        }
        for(int id:visit)freq[id]=0;
        check(zero==on[o]);
        orbits+=D;classified++;
        return hi;
    }
    T second(int o,T uv)const{return plusT(diag,mul(lin[o],uv));}
};
struct Data{
    U u,v,d,c,w[2];T factor,zz,noise;
    Data(const P&x,const P&y){
        u=gcd(x.m,y.m);v=gcd(x.l,y.l);d=gcd(x.r,y.r);
        w[0]=gcd(u*(x.D/x.h),v*(x.D/x.g));
        w[1]=gcd(u*(y.D/y.h),v*(y.D/y.g));
        U z=x.A*y.B,t=x.B*y.A;
        c=gcd(d,z>=t?z-t:t-z);
        check(w[0]%c==0&&w[1]%c==0&&d%w[0]==0&&d%w[1]==0);
        int l=tiny[x.r]+tiny[y.r]-tiny[d],h=fast[x.r]+fast[y.r]-fast[d];
        check(l<=10&&l>=0&&h<=6&&h>=0);
        factor=U(1)<<h;
        for(int i=0;i<10;i++)factor*=i<l?4:3;
        zz=mul(T(x.Z)*y.Z,c);
        noise=mul(T(x.C)*y.C,T(u)*v-1);
    }
    Edge cost(const P&x,const P&y,int o)const{
        auto mixed=[&](const P& a,const P& b,U w){
            T v0=plusT(b.mean[o],T(w-1)*b.C);
            T loss=plusT(T(gcd(v,a.D/a.h)-1)*b.Fh,T(gcd(u,a.D/a.g)-1)*b.Fg);
            loss=plusT(loss,T(c-1)*b.Fn);
            check(v0>=loss);
            T ans=min(v0-loss,T(w)*b.mean[o]);
            return mul(a.Z,ans);
        };
        T uv=T(u)*v;
        T f=plusT(T(x.mean[o])*y.mean[o],noise);
        T g=T(root(x.second(o,uv)))*root(y.second(o,uv));
        T h1=up(mul(T(x.mean[o])*y.Z,min(y.g*u,y.h*v)),y.n);
        T h2=up(mul(T(y.mean[o])*x.Z,min(x.g*u,x.h*v)),x.n);
        auto lift=[&](T z){
            T t=mul(factor,up(z,drop));check(t<(T(1)<<88));return I(t);
        };
        return {lift(zz),lift(mixed(x,y,w[0])),lift(mixed(y,x,w[1])),lift(min(min(f,g),min(h1,h2)))};
    }
};
void emit(const vector<P>& v){
    int n=int(v.size());check(n&&n<=1000);
    vector<Price> z(4,Price(n));
    for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
        Data d(v[i],v[j]);
        for(int o=0;o<4;o++){
            Edge e=d.cost(v[i],v[j],o);
            if(i==j)z[o].one(v[i].on[o],i,e);
            else z[o].two(v[i].on[o],v[j].on[o],i,j,e);
        }
    }
    combined+=U(n)*n;
    cout<<v[0].q<<','<<n;
    for(auto &y:z){
        I star=0,dual=y.ref;
        for(int i=0;i<n;i++){star+=max(y.star0[i],y.star1[i]);dual+=max(I(0),y.change[i]+y.pos[i]);}
        I upper=min(star,dual);
        check(max(y.ref,y.all)<=upper&&upper<=y.edge);
        cout<<','<<dec(upper);
    }
    cout<<'\n';groups++;
    if(groups%5000==1)cerr<<v[0].q<<" "<<groups<<" "<<combined<<" "<<orbits<<" "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
void solve(){
    fill();
    unsigned long long p,q,h,g;
    vector<P> v;
    U last=0,labels=0;
    while(scanf("%llu,%llu,%llu,%llu",&p,&q,&h,&g)==4){
        if(!v.empty()&&q!=v.back().q){emit(v);v.clear();}
        check(q>=last&&(v.empty()||p>v.back().p));
        v.emplace_back(p,q,h,g);
        last=q;labels++;
    }
    check(!v.empty()&&feof(stdin));emit(v);
    cout<<"done,"<<labels<<','<<groups<<','<<combined<<','<<classified<<','<<orbits<<'\n';
    cerr<<"cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
}
int main(int argc,char**argv){
    check(argc==2);
    oldfixed::cutoff=stoull(argv[1]);
    oldfixed::solve();
    return 0;
}
