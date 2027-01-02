// Here: bash code/sweep_local.sh
#define BRIDGE_PRICE
#define BRIDGE_FRAMES
#define APPEND_WINDOW
#define SWEEP
#define main add_main
#include "windows.cpp"
#undef main
#include <random>
int main(){
    rlimit lim{700ull<<20,700ull<<20};insist(!setrlimit(RLIMIT_AS,&lim));
    slotbits=19;upper=U(1)<<39;build();Sweep w;
    ++w.id;
    using Z=Sweep::Z;
    mt19937_64 rnd(20261227);
    I neg=0,zero=0,pos=0,huge=0,part=0;
    Divisors divs;
    U vals[]={1,3,9,45,189,525,15015,3*37*37*41,1316288533ull,31381059609ull,
              3074448915ull,3ull*5*7*11*13*17*19*23*29,32985348831ull,251*257*263*269ull};
    auto direct=[&](U d,U u,U v,U a,U b,U den,I z){
        divs.of(d);
        Z value=0;
        for(I j=0;j<divs.n;j++){
            auto [t,y]=divs.a[j];
            U h=d/t,p=0;
            factor(h,[&](I,int e){if(e>1)p=2;else if(p!=2)p^=1;});
            if(p==2)continue;
            Z raw=min(Z(a)*gcd(u,t),Z(b)*gcd(v,t));
            value+=(p?-1:1)*raw*(Z(y.v)<<(z-y.z));
        }
        Z n=value*(Z(1)<<(Sweep::B-z)),r=n/den;
        return pair<Z,Z>{r-(den*r>n),r+(den*r<n)};
    };
    for(I it=0;it<30000;it++){
        U d=vals[rnd()%(sizeof(vals)/sizeof(vals[0]))];
        auto &t=w.keys[w.index_of(d)];
        auto draw=[&](){
            U z=1;
            factor(d,[&](I p,int e){
                for(I j=rnd()%(e+1);j;j--)z*=p;
            });
            return z;
        };
        Sweep::Node x{},y{};
        x.m=draw();x.n=draw();y.m=draw();y.n=draw();
        x.dir=rnd()%3;y.dir=rnd()%3;
        U n=1+rnd()%((1ull<<38)-1),k=1+rnd()%n;
        if(it%5==0){n=1+rnd()%30;k=1+rnd()%n;}
        x.fm=w.deficient(t,x.m);x.fn=w.deficient(t,x.n);
        y.fm=w.deficient(t,y.m);y.fn=w.deficient(t,y.n);
        auto g=w.weight(t,x,y,n,k);
        U a=1,b=1,h=1;
        if(x.dir==y.dir&&x.dir){a=x.dir==1?k:n;b=x.dir==1?n:k;h=k;}
        auto z=direct(d,gcd(x.m,y.m),gcd(x.n,y.n),a,b,h,t.z);
        insist(z.first==g.lo&&z.second==g.hi);
        if(g.hi<0)neg++;
        else if(g.lo>0)pos++;
        else zero++;
        huge+=n>=(1ull<<36)&&d>=(1ull<<30);
        part+=g.lo!=g.hi;
        Z s=Z(1)<<24;
        for(int j=0;j<4;j++){
            Z p=(Z(rnd())<<17)+(rnd()%131072),q=Z(rnd()>>22);
            if(j%2)q=-q;
            if(j<2)q=(q>>2)*s,p>>=24;
            Z a=q*p/s,b=q*p%s;
            insist(Sweep::times(q,p,0)==a-(b<0)&&Sweep::times(q,p,1)==a+(b>0));
        }
    }
    cout<<"signed Mobius 30000 PASS neg "<<neg<<" pos "<<pos<<" touches zero "<<zero
        <<" large "<<huge<<" inexact "<<part<<"; 120000 interval products PASS\n";
}
