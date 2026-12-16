// Here: TMPDIR="$PWD/.work" g++ -O3 -Wall -Wextra -std=c++17 code/excess.cpp -o .work/excess && .work/excess 400000000 1000000000 > .work/res1000.txt
// Exact brackets for X3 and a lower bound on X4. Signed-free arithmetic and integer roots.
#define ORDERS_LIBRARY
#include "exterior.cpp"
#include <map>
using Pair=array<u64,2>;
constexpr u64 Agrid=1ull<<24,Vgrid=1ull<<54,Egrid=1ull<<58;
struct P {u32 D,H; Pair v;bool operator<(const P&x)const{return D<x.D;}};
struct Residue {
    u32 q,r; Pair v;
    bool operator<(const Residue&x)const{return q<x.q||(q==x.q&&r<x.r);}
};
u64 cast(u128 n){check(n<(u128(1)<<64));return (u64)n;}
u128 times(u128 x,u128 y){check(!y||x<=(~u128(0))/y);return x*y;}
u64 divr(u128 x,u128 d,bool upper){
    check(d>0);
    return cast(!x?0:upper?(x-1)/d+1:x/d);
}
void add(Pair& a,Pair b){for(int i=0;i<2;i++)a[i]=cast((u128)a[i]+b[i]);}
u32 rate(u32 p){return p<=31?4:5;}
u64 cubefloor(u64 n){
    u64 r=cbrtl(n);
    check(r<=1000000);
    while(r*r*r>n)--r;
    while((r+1)*(r+1)*(r+1)<=n)++r;
    return r;
}
Pair weight(u32 p,u32 h,u32 g,u32 D) {
    u32 H=max(h,g);
    if(H==D)return {Agrid,Agrid};
    const u64 hg=(u64)h*g, unit=1ull<<52;
    Pair t;
    for(int i=0;i<2;i++){
        u64 w=divr(unit,H,i);
        u64 rp=i?root_ceil(p):root_floor(p);
        w=min(w,divr(unit,p,i)+divr((u128)unit*rp,hg,i));
        if(hg>=27000000){
            u64 r=cubefloor(hg);
            if(!i&&r*r*r!=hg)++r;
            w=min(w,divr((u128)unit*41,20*r*r,i)+divr((u128)unit*4,p,i));
        }
        u128 n=times((u128)D*D,w),den=(u128)16*H;
        t[i]=max(Agrid,i?root_ceil((n-1)/den+1):root_floor(n/den));
    }
    t[1]=min(t[1],Agrid*(D/H));
    check(t[1]>=t[0]);
    return t;
}
vector<u32> divisors_of(u32 r){
    vector<u32> v{1};
    while(r>1){
        u32 p=first(r),a=1,n=v.size();
        while(r%p==0){
            r/=p;a*=p;
            for(u32 j=0;j<n;j++)v.push_back(v[j]*a);
        }
    }
    return v;
}
Pair inflate(u32 r,Pair v){
    while(r>1){
        u32 p=first(r),z=rate(p);
        for(int i=0;i<2;i++)v[i]=divr((u128)v[i]*z,z-1,i);
        r=strip(r,p);
    }
    return v;
}
// v is measured in units of 2^-54. Return Egrid times the charged square.
u64 square(u32 q,u32 d,u64 v,bool upper){
    u128 t=(u128)v*v;
    while(d>1){
        u32 p=first(d),a=1,z=rate(p);
        do {d/=p;a*=p;}while(d%p==0);
        t=times(t,a==p?(u64)p*(z-1)-z:(u64)(a-a/p)*(z-1));
        t=upper&&t?(t-1)/z+1:t/z;
    }
    u32 z=rate(q);
    return divr(times(t,z*z),(u128)(4*(z-1))<<50,upper);
}
// Lower bound F_q(r)*C_q in the same Vgrid units as the supplied C_q.
u64 rowlo(u32 r,u64 G){
    while(r>1){
        u32 p=first(r),z=rate(p),a=1,e=0;
        while(r%p==0){a*=p;r/=p;e++;}
        G=divr(times(G,z*((u64)(e+1)*(p-1)+1)),(u128)a*((u64)(z-1)*(p-1)+z),false);
    }
    return G;
}
int main(int argc,char**argv){
    if(argc!=3)throw invalid_argument("lower inclusive cutoff, upper cutoff");
    u32 lo=stoul(argv[1]),hi=stoul(argv[2]);
    check(lo%4==0&&lo>=4&&lo<hi&&hi<=2000000000);
    rlimit lim{4600ull<<20,4600ull<<20};check(!setrlimit(RLIMIT_AS,&lim));
    composite.assign(hi/2+1,false);spf.assign(hi/4+1,0);
    for(u32 i=3;i<=hi/i;i+=2)if(!composite[i/2]){
        for(u32 j=i*i;j<=hi;j+=2*i){
            composite[j/2]=true;
            if(j<=hi/2&&!spf[j/2])spf[j/2]=i;
        }
    }
    vector<P> ps;
    size_t n=0,nfull=0;
    for(u32 p=lo+3;p<=hi;p+=4)if(!composite[p/2]){
        ++n;u32 h=order(9,p),g=order(25,p);
        u32 H=max(h,g),D=h/gcd(h,g)*g;
        check(D>1&&(p-1)%(2*D)==0&&D%H==0);
        if(H==(p-1)/2)++nfull;
        ps.push_back({D,H,weight(p,h,g,D)});
    }
    sort(ps.begin(),ps.end());
    vector<Residue> rs;
    for(size_t i=0,j=0;i<ps.size();i=j){
        u32 d=ps[i].D;
        bool deduct=d>lo/2&&gcd(2*d+1,15u)==1;
        Pair b{};
        for(;j<ps.size()&&ps[j].D==d;j++)add(b,ps[j].v);
        if(deduct)for(auto& a:b){check(a>=Agrid);a-=Agrid;}
        if(!b[1])continue;
        u32 q=0;
        for(u32 x=d;x>1;x/=q)q=first(x);
        u32 r=strip(d,q);
        for(int k=0;k<2;k++)b[k]=divr((u128)b[k]<<30,d,k); // R'_D / D
        rs.push_back({q,r,b});
    }
    sort(rs.begin(),rs.end());
    cout<<"input "<<lo<<" "<<hi<<" "<<n<<" "<<nfull<<" "<<rs.size()<<" "<<Egrid<<endl;
    Pair E[6]{};
    u128 X[6]={};
    u32 u=3;u64 G=Vgrid;
    for(size_t i=0,j=0;i<rs.size();i=j){
        u32 q=rs[i].q;
        for(;u<q;u+=2)if(!composite[u/2])G=cast((u128)G+divr((u128)G*rate(u),(u64)(u-1)*(rate(u)-1),false));
        map<u32,Pair> sums;
        auto k=band(q);
        while(j<rs.size()&&rs[j].q==q){
            u32 r=rs[j].r;
            Pair v{};
            while(j<rs.size()&&rs[j].q==q&&rs[j].r==r)add(v,rs[j++].v);
            u64 a=cast((u128)v[0]*r),R=rowlo(r,G);
            u64 h=divr((u128)a*R,Vgrid,false);
            X[k]+=divr(times((u128)h*a,rate(q)*rate(q)),(u128)(4*(rate(q)-1))<<50,false);
            v=inflate(r,v);
            for(u32 d:divisors_of(r))add(sums[d],v);
        }
        for(auto const&[d,x]:sums)add(E[k],{square(q,d,x[0],false),square(q,d,x[1],true)});
    }
    for(int i=0;i<6;i++)cout<<"band "<<i<<" "<<E[i][0]<<" "<<E[i][1]<<" "<<decimal(X[i])<<"\n";
    rusage ru{};getrusage(RUSAGE_SELF,&ru);cerr<<"peak KiB "<<ru.ru_maxrss<<endl;
}
