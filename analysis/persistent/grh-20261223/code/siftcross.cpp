// One-sided q^-2/(q-1) part of the repeated-top cross term.
// Replay from here: TMPDIR="$PWD/.work" bash code/siftcross.sh
#include <algorithm>
#include <array>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using namespace std;
using U=uint64_t;
using B=__uint128_t;
using V=vector<U>;
using Z=mpz_class;
constexpr int N=427,cut=241,limit=1<<24;
constexpr int bits=48,qbits=72;
constexpr U S=U(1)<<bits;
const vector<int> extra={11,13,17,19,23,29,31,37,41};
void check(bool a){if(!a)throw logic_error("siftcross");}
U add(U a,U b){U t;check(!__builtin_add_overflow(a,b,&t));return t;}
U fit(B a){U b=a;check(B(b)==a);return b;}
Z wide(B a){return (Z(U(a>>64))<<64)+U(a);}
template<bool up> U ratio(B a,U b){return fit((a+(up?b-1:0))/b);}
template<bool up> U quotient(U a,U b){return (up?add(a,b-1):a)/b;}
int tick(int p){
    Z d;mpz_ui_pow_ui(d.get_mpz_t(),p,N);
    return (mpz_sizeinbase(d.get_mpz_t(),2)+39)/40;
}
vector<int> low;
struct Group{
    int b;
    U weight=0,s=0,normal=0;
    vector<pair<int,U>> primes;
    V cnt[2][2];
};
vector<Group> gc;
int last;
void init(){
    vector<bool> comp(limit);
    vector<int> big;
    for(int p=3;p<limit;p+=2)if(!comp[p]){
        if(p<=cut)low.push_back(p);else big.push_back(p);
        for(int j=3*p;j<limit;j+=2*p)comp[j]=1;
    }
    check(big.size()==1077818);
    last=N-tick(cut);
    U norm=S;
    for(U p:low){
        if(p==3)norm=ratio<true>(4*B(norm),3);
        else{
            U i=p<=31?4:2,d=p<=31?3:1;
            norm=add(norm,ratio<true>(B(norm)*i*(3*p-1),d*(p-1)*(p-1)));
        }
    }
    int hi=0;
    for(U q:big){
        if(q>U(hi)){
            int b=tick(q),l=q,r=limit;
            Z top=Z(1)<<(40*b);
            while(r-l>1){
                int u=(r+l)/2;
                Z t;mpz_ui_pow_ui(t.get_mpz_t(),u,N);
                if(t<=top)l=u;
                else r=u;
            }
            hi=l;Group g{};g.b=b;gc.push_back(move(g));
        }
        auto& g=gc.back();
        B denom=B(q)*q*(q-1);
        U w=fit(((B(1)<<qbits)+denom-1)/denom);
        g.primes.emplace_back(q,w);
        g.weight=add(g.weight,w);
        g.s=add(g.s,quotient<true>(2*S,q));
        norm=add(norm,ratio<true>(B(2)*norm,q-1));
        g.normal=norm;
    }
    check(gc.size()==172);
    for(int upper=0;upper<=1;upper++){
        V x[2]={V(N+1),V(N+1)};
        x[0][0]=x[1][0]=S;
        for(auto& g:gc){
            for(int part=0;part<2;part++){
                int b=g.b;
                U s=(2-part)*g.s;check(s<S);
                V& d=x[part];
                auto step=[upper](B a,U den){return upper?ratio<true>(a,den):ratio<false>(a,den);};
                for(int j=b;j<N;j++)d[j]=add(d[j],step(B(s)*d[j-b],S));
                U tail=0;
                for(int j=N-b;j<N;j++)tail=add(tail,d[j]);
                d[N]=step(B(S)*d[N]+B(s)*tail,S-s);
                V& a=g.cnt[part][upper];
                a.assign(N-b+1,0);
                for(int j=0;j<=N;j++)a[max(0,N-b-j)]=add(a[max(0,N-b-j)],d[j]);
            }
        }
    }
    cout<<"groups "<<gc.size()<<" labels "<<big.size()<<" bits "<<3*bits+qbits<<endl;
}

// mode=0 keeps every local factor; mode>0 changes factors above mode to rank one.
// For a rank-one prime > mode the low normalization differs from the common one.
template<bool up> Z price(int R,int h,int mode){
    int H=R*h;
    check(H>0&&H<=5005&&gcd(H,3)==1);
    int n=(last+1)*H;
    V f(n),y(n),z(n);
    vector<int> units,perm(H);
    for(int a=0;a<H;a++){
        f[a]=gcd(2*a+1,R)==1&&(2*a+1)%h==0?S:0;
        if(gcd(a,H)==1)units.push_back(a);
    }
    for(U p:low){
        int b=tick(p);
        for(int a=0;a<H;a++)perm[a]=U(a)*p%H;
        fill(y.begin(),y.begin()+H,up?S:0);
        fill(z.begin(),z.begin()+H,up?S:0);
        V v(H),w(H);
        for(int pass=0;pass<56;pass++){
            for(int a=0;a<H;a++){
                int t=perm[a];
                U b0=add(f[t],y[t]);
                v[a]=quotient<up>(b0,p);
                w[a]=quotient<up>(add(b0,z[t]),p);
            }
            copy(v.begin(),v.end(),y.begin());
            copy(w.begin(),w.end(),z.begin());
        }
        for(int j=1;j<=last;j++){
            int i=max(0,j-b)*H;
            for(int a=0;a<H;a++){
                int l=i+perm[a],t=j*H+a;
                U b0=add(f[l],y[l]);
                y[t]=quotient<up>(b0,p);
                z[t]=quotient<up>(add(b0,z[l]),p);
            }
        }
        U l,m,r,d;
        if(p==3){
            l=0;m=2;r=1;d=2;
        }else{
            U i=p<=31?4:2,j=p<=31?3:1;
            l=(p-1)*(j*(p-1)+i);
            m=i*(p-1)*(p-1);
            r=i*p*(p-1);
            d=j*(p-1)*(p-1)+i*(3*p-1);
            if(mode&&p>U(mode)){m=0;r=i*(j*(p-1)+i)*(p-1);l*=j;d*=j;}
        }
        for(int a=0;a<n;a++){
            f[a]=ratio<up>(B(l)*f[a]+B(m)*z[a]+B(r)*y[a],d);
            check(f[a]<=2*S);
        }
    }
    int count=int(units.size());
    V pref((last+1)*(count+1));
    for(int i=0;i<=last;i++){
        U* row=pref.data()+i*(count+1);
        for(int j=0;j<count;j++)row[j+1]=f[i*H+units[j]];
        sort(row+1,row+1+count);
        for(int j=1;j<=count;j++)row[j]=add(row[j],row[j-1]);
    }
    Z total=0;
    for(auto& g:gc){
        V a(H);
        for(auto [p,w]:g.primes){int j=p%H;a[j]=add(a[j],w);}
        U mx=*max_element(a.begin(),a.end());
        U W=g.weight,used=W/mx,rem=W%mx;
        check(used<=U(count)&&(used<U(count)||!rem));
        const V& d=g.cnt[mode>0][up];
        Z u=0;
        for(int i=0;i<int(d.size());i++)if(d[i]){
            U* row=pref.data()+i*(count+1);
            B x;
            if(up){
                int j=count-int(used);
                x=B(mx)*(row[count]-row[j]);
                if(rem)x+=B(rem)*(row[j]-row[j-1]);
            }else{
                x=B(mx)*row[used];
                if(rem)x+=B(rem)*(row[used+1]-row[used]);
            }
            u+=wide(x)*d[i];
        }
        total+=u*g.normal;
    }
    cout<<"sieve "<<mode<<' '<<R<<' '<<h<<' '<<(up?1:0)<<' '<<total<<endl;
    return total;
}
void show(int mode,const Z& amount){
    Z den=Z(1)<<(3*bits+qbits);
    check(amount>0);
    cout<<"combined "<<mode<<' '<<amount<<' '<<(amount*1000000000000000000UL+den-1)/den<<endl;
}
int main(){
    init();
    Z all=price<true>(35,1,0);
    for(int p:extra)all-=price<false>(35,p,0);
    for(int p:extra)for(int q:extra)if(p<q)all+=price<true>(1,p*q,0);
    show(0,all);
    for(int mode:{7,11}){
        Z lowpart=price<false>(35,1,mode);
        for(int p:extra)lowpart-=price<true>(35,p,mode);
        show(mode,all-lowpart);
    }
}
