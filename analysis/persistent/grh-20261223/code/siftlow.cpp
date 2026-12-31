// Replay in the GRH directory: TMPDIR="$PWD/.work" bash code/siftlow.sh
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#include <gmp.h>
using namespace std;
using U=uint64_t;
using V=__uint128_t;
constexpr int R=385, H=12, K=26, A=K+1, P=241, Z=1<<24;
constexpr U S=U(1)<<50;
constexpr V T=V(1)<<70;
static U fit(V x) {assert(x<=UINT64_MAX);return U(x);}
static void add(U& x,U y) {x=fit(V(x)+y);}
static void add(V& x,V y) {x+=y;assert(x>=y);}
static U up(V x,U y) {assert(y);return fit(x?1+(x-1)/y:0);}
static U shift(V x,int b) {return fit(x?1+((x-1)>>b):0);}
static string dec(V x) {
    if(!x)return "0";
    string out;
    while(x){out+=char('0'+x%10);x/=10;}
    reverse(out.begin(),out.end());return out;
}
static int score(int p){return 1+(p>7);}
static int num(int p){return p==3?1:p<=31?4:2;}
static int den(int p){return p==3?1:p<=31?3:1;}
// Smallest b with p^H <= 2^b, via exact group endpoints.
static vector<int> ends(int h){
    vector<int> z;mpz_t t;mpz_init(t);
    for(int j=0;j<=24*h;j++){
        mpz_set_ui(t,1);mpz_mul_2exp(t,t,j);mpz_root(t,t,h);
        z.push_back(mpz_get_ui(t));
    }
    mpz_clear(t);return z;
}
static U root(U x){
    if(x<=1)return x;
    U a=1,b=U(1)<<32;
    while(b-a>1){
        U t=a+(b-a)/2;
        if(t*t>=x)b=t;else a=t;
    }
    return b;
}
static U geom(U x,U y) { // ceil sqrt(x*y), x<=y
    assert(x<=y);
    if(!x)return 0;
    V z=V(x)*y;
    U a=x,b=y;
    while(b-a>1){
        U u=a+(b-a)/2;
        if(V(u)*u>=z)b=u;else a=u;
    }
    return b;
}
struct Chart{
    const int n,l,w; // n is the largest required length
    const bool toy,matrix,joint;
    V pairs[25][A+1][A+1]={};
    vector<int> gs,ix;
    vector<vector<int>> rr;
    vector<U> f,e;
    Chart(int n0,bool check,bool mat,bool full):n(n0),l(n+1),w(l*(A+1)),toy(check),matrix(mat),joint(full),ix(R+1),f(w*R){
        for(int g=1;g<=R;g++)if(!(R%g)){
            ix[g]=int(gs.size());gs.push_back(g);
            vector<int> u;
            for(int a=0;a<R;a++)if(gcd(a,R)==g)u.push_back(a);
            rr.push_back(move(u));
        }
        for(int a=0;a<R;a++)if(gcd(6*a+1,R)==1)
            for(int k=0;k<=A;k++)if(!matrix||k==0||k==A)f[a*w+k*l]=S;
        e.resize(gs.size()*w);e[0]=S;
    }
    void small(int p,int b){
        const int c=score(p),j=num(p),h=den(p);
        vector<U> z(f.size());
        // Unrestricted score and length zero. Majorize all residues initially.
        U mx=0;
        for(int a=0;a<R;a++)mx=max(mx,f[a*w+A*l]);
        vector<U> x(R,up(mx,p-1)),y(R);
        for(int step=0;step<20;step++){
            for(int a=0;a<R;a++){
                int r=p*a%R;
                y[a]=up(V(f[r*w+A*l])+x[r],p);
            }
            swap(x,y);
        }
        for(int a=0;a<R;a++)z[a*w+A*l]=x[a];
        for(int k=c;k<=A;k++){
            int a0=(k==A?A:k-c);
            if(k==A){
                for(int t=1;t<=n;t++)for(int a=0;a<R;a++){
                    int u=(p*a%R)*w+k*l+max(0,t-b);
                    z[a*w+k*l+t]=up(V(f[u])+z[u],p);
                }
            } else {
                for(int a=0;a<R;a++){
                    int h0=(p*a%R)*w+a0*l;
                    for(int t=0;t<=n;t++){
                        int u=h0+max(0,t-b);
                        z[a*w+k*l+t]=up(V(f[u])+z[u],p);
                    }
                }
            }
        }
        for(int a=0;a<R;a++){
            bool hit=!(R%p)&&!(a%p);
            for(int t=a*w;t<(a+1)*w;t++)
                add(f[t],hit?z[t]:up(V(z[t])*j,h));
        }
        // Common-divisor coefficients, exact score and capped length.
        z.assign(e.size(),0);
        vector<U> next=e;
        for(int k=0;k+c<=K;k++)for(size_t m=0;m<gs.size();m++){
            int v=ix[gcd(gs[m]*p,R)]*w+(k+c)*l;
            for(int t=0;t<=n;t++){
                int u=int(m)*w+k*l+t,i=v+min(n,t+b);
                add(z[i],up(V(e[u])+z[u],p));
                V a=V(e[u])*j*(p*h-j)+V(z[u])*j*(p-1)*h;
                add(next[i],up(a,(p*h)*(p*h)));
            }
        }
        e.swap(next);
    }
    // Within each gcd class take the decreasing rearrangement for each (k,t).
    void arrange(){
        vector<U> a(f.size()),tmp(R);int base=0;
        for(size_t m=0;m<gs.size();m++){
            const auto& u=rr[m];int d=int(u.size());
            for(int t=0;t<w;t++){
                for(int j=0;j<d;j++)tmp[j]=f[u[j]*w+t];
                sort(tmp.begin(),tmp.begin()+d,greater<U>());
                for(int j=0;j<d;j++)a[base+t*d+j]=tmp[j];
            }
            base+=w*d;
        }
        assert(base==int(f.size()));f.swap(a);
    }
    void group(const vector<int>& prime,int b,U s){
        assert(s<S);
        int base=0;
        for(size_t m=0;m<gs.size();m++){
            int d=int(rr[m].size());
            vector<U> a(R);
            for(int p:prime)add(a[p%(R/gs[m])],up(V(S)*2,p));
            sort(a.begin(),a.end(),greater<U>());
            a.resize(d);
            assert(accumulate(a.begin(),a.end(),U(0))==s);
            while(a.size()&&!a.back())a.pop_back();
            U *x=f.data()+base;
            for(int k=2;k<=A;k++)for(int t=0;t<=n;t++){
                U *z=x+((k==A?A:k-2)*l+max(0,t-b))*d;
                U *out=x+(k*l+t)*d;
                if(k==A&&!t){
                    for(int j=0;j<d;j++)out[j]=up(V(out[j])*S,S-s);
                    continue;
                }
                if(!z[0])continue;
                V cap=0;
                for(size_t j=0;j<a.size();j++)cap+=V(a[j])*z[j];
                V c=0,prefix=0,prev=0;
                for(int j=0;j<d;j++){
                    if(j)assert(z[j]<=z[j-1]);
                    c+=cap;prefix+=V(s)*z[j];
                    V v=min(c,prefix);
                    assert(v>=prev);
                    add(out[j],shift(v-prev,50));
                    prev=v;
                }
            }
            base+=w*d;
        }
        for(size_t m=0;m<gs.size();m++){
            U *x=e.data()+m*w;
            for(int k=2;k<=K;k++)for(int t=0;t<=n;t++)
                add(x[k*l+min(n,t+b)],shift(V(s)*x[(k-2)*l+t],50));
        }
    }
    // Prices and a separate common cap. All products use the same group of q.
    void price(const vector<int>& prime,int top,int b){
        assert(top>=0&&top<=n);
        vector<V> both(K+1),either(K+1);
        vector<U> q(R),f2(w),mix(w);int base=0;
        for(size_t m=0;m<gs.size();m++){
            fill(q.begin(),q.end(),0);
            for(int p:prime)add(q[p%(R/gs[m])],up(T,U(p)*p));
            sort(q.begin(),q.end(),greater<U>());
            const auto& u=rr[m];int d=int(u.size());
            if(d<R)assert(q[d]==0);
            while(d&&!q[d-1])--d;
            vector<V> y(w);
            int h=int(u.size());
            for(int k=0;k<=A;k++)for(int t=0;t<=top;t++){
                int r=k*l+t;
                const U *a=f.data()+base+r*h;
                for(int j=0;j<d;j++){
                    if(j)assert(a[j]<=a[j-1]);
                    add(y[r],V(q[j])*shift(V(a[j])*a[j],56));
                }
            }
            base+=w*h;
            for(int t=0;t<=top;t++){
                U z=shift(y[A*l+t],50);
                if(joint)mix[A*l+t]=root(z);
                for(int k=0;k<=K;k++){
                    int j=k*l+t;
                    f2[j]=min(z,shift(y[j],50));
                    if(matrix){mix[j]=root(f2[j]);continue;}
                    U h=geom(f2[j],z);
                    mix[j]=fit(V(h)*2-f2[j]);
                    assert(mix[j]>=f2[j]);
                }
            }
            if(toy){
                for(int k=0;k<=5;k++)for(int t=0;t<=top;t++){
                    int j=k*l+t;
                    cout<<"norm "<<b<<' '<<gs[m]<<' '<<k<<' '<<t<<' '<<f2[j]
                        <<' '<<mix[j]<<"\n";
                }
            }
            if(matrix){
                // Full mode adds the rest of the Gram matrix and its unrestricted partner, s=A.
                int band=toy?b:(b+H-1)/H;
                for(int a=0;a<=(joint?K:K/2);a++){
                    const U *z=e.data()+m*w+a*l;
                    for(int t=0;t<=n;t++)if(z[t]){
                        int off=max(0,top-t);
                        for(int r=a;r<=(joint?K:K/2);r++){
                            U x=mix[(r-a)*l+off];if(!x)continue;
                            for(int s=r;s<=(joint?A:K-r);s++){
                                U y=mix[(s==A?A:s-a)*l+off];
                                add(pairs[band][r][s],V(x)*y*z[t]);
                            }
                        }
                    }
                }
                continue;
            }
            for(int k=0;k<=K;k++)for(int a=0;a<=k;a++){
                int off=(k-a)*l;
                const U *z=e.data()+m*w+a*l;
                for(int t=0;t<=n;t++)if(z[t]){
                    int j=off+max(0,top-t);
                    add(both[k],V(z[t])*f2[j]);add(either[k],V(z[t])*mix[j]);
                }
            }
        }
        cout<<"group "<<b<<' '<<prime.front()<<' '<<prime.back()<<' '<<prime.size()
            <<' '<<top<<"\n";
        for(int k=0;k<=K;k++){
            if(matrix)break;
            assert(!k||both[k]>=both[k-1]);
            cout<<"score "<<k<<' '<<dec(both[k])<<' '<<dec(either[k])<<"\n";
        }
    }
};

// Harmonic weights on the larger integer table, without any primality sieve.
static int mass(){
    constexpr int h=128,n=40*h,lim=220*h,l=n+1;
    const auto c=ends(h);
    auto tick=[&](int p){return int(lower_bound(c.begin(),c.end(),p)-c.begin());};
    vector<vector<int>> box(24*h+1);
    vector<bool> sieve(Z,true);
    for(int p=2;p<Z;p++)if(sieve[p]){
        if(p>2)box[tick(p)].push_back(p);
        for(int j=2*p;j<Z;j+=p)sieve[j]=false;
    }
    for(int kind=0;kind<2;kind++){
        vector<U> a(lim+1),b(lim+1),u((A+1)*l),z((A+1)*l);
        a[0]=u[0]=S;
        for(const auto& row:box)for(int p:row)if(p<=P){
            int v=tick(p),i=kind?num(p):1,j=kind?den(p):1,d=score(p);
            // Lower mass at exact floor length.
            for(int r=v-1;r<=lim;r++){
                int t=r-(v-1);
                b[r]=fit((V(a[t])+b[t])/p);
            }
            for(int r=v-1;r<=lim;r++)add(a[r],fit(V(i)*b[r]/j));
            fill(b.begin(),b.end(),0);
            // Upper mass with two lower cutoffs, for score and ceil length.
            z[0]=up(u[0],p-1);
            for(int k=0;k<=A;k++)for(int t=0;t<=n;t++){
                int r=k*l+t;if(!r)continue;
                int s=max(0,k-d)*l+max(0,t-v);
                z[r]=up(V(u[s])+z[s],p);
            }
            for(size_t r=0;r<u.size();r++)add(u[r],up(V(i)*z[r],j));
        }
        V lower[25]={},higher[25][K+1]={};
        for(int v=0;v<int(box.size());v++){
            U q0=0,q1=0,r0=0,r1=0;
            for(int p:box[v])if(p>P){add(q0,S/p);add(q1,up(S,p));add(r0,fit(T/(U(p)*p)));add(r1,up(T,U(p)*p));}
            if(!q1)continue;
            int band=(v+h-1)/h;
            assert(8<=band&&band<=24);
            U q2=fit(V(q1)*(kind+1));assert(q2<S);
            U q3=fit(V(q0)*(kind+1));
            // Lower uses only earlier groups in the cofactor.
            U aa=0;
            for(int t=n-(v-1)-(tick(3)-1);t<=lim;t++)add(aa,a[t]);
            add(lower[band],V(aa)*q0);
            // Add zero or one factor of this group to the lower table.
            for(int t=lim;t>=v-1;t--)add(a[t],fit((V(q3)*a[t-(v-1)])>>50));
            // Upper uses any word, including in the top group.
            u[0]=up(V(u[0])*S,S-q2);
            for(int k=0;k<=A;k++)for(int t=0;t<=n;t++){
                int r=k*l+t;if(!r)continue;
                int s=max(0,k-2)*l+max(0,t-v);
                add(u[r],shift(V(q2)*u[s],50));
            }
            cout<<"tail "<<kind<<' '<<v<<' '<<r0<<' '<<r1<<' '<<aa;
            for(int k=0;k<=K;k++){
                U vv=u[(k+1)*l+n-v-tick(3)];
                add(higher[band][k],V(vv)*q1);cout<<' '<<vv;
            }
            cout<<"\n";
        }
        for(int band=8;band<=24;band++){
            cout<<"mass "<<kind<<' '<<band<<' '<<dec(lower[band]);
            for(int k=0;k<=K;k++){
                if(k)assert(higher[band][k]<=higher[band][k-1]);
                cout<<' '<<dec(higher[band][k]);
            }
            cout<<"\n";
        }
    }
    return 0;
}
int main(int argc,char **argv){
    if(argc==2&&string(argv[1])=="mass")return mass();
    assert(argc<=2);
    string mode=argc==1?"main":argv[1];
    bool joint=(mode=="joint"||mode=="toyjoint");
    bool toy=(mode=="toy"||mode=="toymatrix"||mode=="toyjoint");
    bool matrix=(mode=="matrix"||mode=="toymatrix"||joint);
    assert(toy||matrix||mode=="main");
    int h=toy?2:H,goal=(toy?15:40)*h;
    auto cuts=ends(h);
    auto tick=[&](int p){return int(lower_bound(cuts.begin(),cuts.end(),p)-cuts.begin());};
    int first=toy?37:251,lo=toy?11:P,b0=tick(3),n=goal-b0-tick(first);
    Chart a(n,toy,matrix,joint);vector<vector<int>> primes(24*h+1);
    if(toy){
        for(int p:{3,5,7,11,37,41,43,47,53,59,61,67})
            primes[tick(p)].push_back(p);
    }else{
        vector<bool> sieve(Z,true);
        for(int p=2;p<Z;p++)if(sieve[p]){
            if(p>2)primes[tick(p)].push_back(p);
            for(int j=2*p;j<Z;j+=p)sieve[j]=false;
        }
    }
    int count=0;
    for(const auto& row:primes)for(int p:row)if(p<=lo){
        a.small(p,tick(p));++count;
    }
    cout<<"base "<<R<<' '<<h<<' '<<goal<<' '<<n<<' '<<K<<' '<<count<<"\n";
    a.arrange();
    int groups=0,labels=0;
    for(const auto& row:primes){
        vector<int> top;U s=0;
        for(int p:row)if(p>=first){top.push_back(p);add(s,up(V(S)*2,p));}
        if(top.empty())continue;
        ++groups;labels+=int(top.size());int b=tick(top.front());
        a.group(top,b,s);a.price(top,goal-b0-b,b);
    }
    if(!toy)assert(labels==1077818);
    if(matrix)for(int j=0;j<=24;j++)for(int r=0;r<=(joint?K:K/2);r++)for(int s=r;s<=(joint?A:K-r);s++){
        if(a.pairs[j][r][s])cout<<"entry "<<j<<' '<<r<<' '<<s<<' '<<dec(a.pairs[j][r][s])<<"\n";
    }
    cout<<"end "<<groups<<' '<<labels<<"\n";
}
