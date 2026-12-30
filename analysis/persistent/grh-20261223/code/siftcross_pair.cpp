// Replay from here: TMPDIR="$PWD/.work" bash code/siftcross_pair.sh
#include <algorithm>
#include <array>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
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
V normlow;
struct Group{
    int b;
    U weight=0,s=0,normal=0;
    U cap;
    V common[2],joint[2],gate;
    V word[2];
    vector<pair<int,U>> primes;
    V cnt[2];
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
        normlow.push_back(norm);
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
        U w=ratio<true>(B(1)<<qbits,q*q);
        g.primes.emplace_back(q,w);
        g.weight=add(g.weight,w);
        g.s=add(g.s,quotient<true>(2*S,q));
        norm=add(norm,ratio<true>(B(2)*norm,q-1));
        g.normal=norm;
    }
    check(gc.size()==172);

    cout<<"groups "<<gc.size()<<" labels "<<big.size()<<" bits "<<3*bits+qbits<<endl;
}

template<bool up> V words(const V& old,int b,U s){
    check(s<S);
    V d=old;
    for(int j=b;j<N;j++)d[j]=add(d[j],ratio<up>(B(s)*d[j-b],S));
    U tail=0;
    for(int j=N-b;j<N;j++)tail=add(tail,d[j]);
    d[N]=ratio<up>(B(S)*d[N]+B(s)*tail,S-s);
    return d;
}

template<bool up> V difference(const V& a,int b,U s){
    // a = full prefix, followed by the new group at rate s.
    check(2*s<S);
    V d(N+1);
    for(int j=b;j<N;j++)
        d[j]=ratio<up>(B(s)*(a[j-b]+2*B(d[j-b])),S);
    U tail=a[N];
    for(int j=N-b;j<N;j++)tail=add(add(tail,a[j]),add(d[j],d[j]));
    d[N]=ratio<up>(B(s)*tail,S-2*s);
    return d;
}

template<bool up> V minhist(const V& a,const V& b,int n){
    V out(n+1);
    U w=0,v=0;
    for(int j=N;j>=n;j--){w=add(w,a[j]);v=add(v,b[j]);}
    out[n]=ratio<up>(B(w)*v,S);
    for(int j=n-1;j>=0;j--){
        v=add(v,b[j]);
        out[j]=ratio<up>(B(a[j])*v+B(w)*b[j],S);
        w=add(w,a[j]);
    }
    return out;
}

template<bool up> void high(){
    V old(N+1),first(N+1);
    old[0]=first[0]=S;
    for(auto& g:gc){
        g.word[up]=first=words<up>(first,g.b,g.s);
        g.cnt[up]=V(N-g.b+1);
    }
    size_t start=0;
    for(auto& g:gc){
        V p=words<up>(old,g.b,g.s);
        V h=difference<up>(p,g.b,g.s);
        g.common[up]=h;
        vector<int> nonzero;
        for(int j=0;j<=N;j++){
            old[j]=add(p[j],h[j]);
            if(h[j])nonzero.push_back(j);
        }
        V a(N+1);a[0]=S;
        for(size_t z=start;z<gc.size();z++){
            Group& t=gc[z];
            if(z>start)a=words<up>(a,t.b,t.s);
            int n=N-t.b;
            V p=minhist<up>(a,a,n);
            V cnt(n+1);
            for(int j:nonzero)for(int i=0;i<=n;i++)
                if(p[i]){
                    int k=max(0,n-i-j);
                    cnt[k]=add(cnt[k],ratio<up>(B(p[i])*h[j],S));
                }
            for(int i=0;i<=n;i++)t.cnt[up][i]=add(t.cnt[up][i],
                 ratio<up>(B(cnt[i])*g.normal,t.normal));
        }
        start++;
    }
}

template<bool up> V small(const V& a,int p){
    int b=tick(p); U i=p<=31?4:2,d=p<=31?3:1;
    V x(N+1);
    for(int j=b;j<N;j++)
        x[j]=ratio<up>(B(i)*a[j-b]+B(d)*x[j-b],d*p);
    B tail=B(i)*a[N];
    for(int j=N-b;j<N;j++)tail+=B(i)*a[j]+B(d)*x[j];
    x[N]=ratio<up>(tail,d*(p-1));
    for(int j=0;j<=N;j++)x[j]=add(x[j],a[j]);
    return x;
}


const vector<int> second={5,7,11,13,17,19,23,29,31,37,41};
int block=0;

// End the word with a letter from groups [k,t]. For the given block prime,
// keep one required residue and avoid one arbitrary residue for each
// earlier prime. Union bound; prefix range differences are exact.
struct Reserve{
    vector<V> count;
    vector<vector<V>> joint;
    vector<int> prior;
    explicit Reserve(int r){
        for(int p:second)if(p<r)prior.push_back(p);
        count.push_back(V(r));
        vector<V> zero;
        for(int p:prior)zero.emplace_back(r*p);
        joint.push_back(zero);
        for(auto& g:gc){
            V a=count.back();
            vector<V> c=joint.back();
            for(auto [p,w]:g.primes){
                (void)w;
                int j=p%r; U u=quotient<true>(2*S,p);
                a[j]=add(a[j],u);
                for(size_t t=0;t<prior.size();t++){
                    int s=prior[t],k=j*s+p%s;
                    c[t][k]=add(c[t][k],u);
                }
            }
            count.push_back(move(a));
            joint.push_back(move(c));
        }
    }
    V lower(int t)const{
        V res(t+2);
        for(int g=t;g>=0;g--){
            U best=~U(0);
            for(int a=1;a<block;a++){
                U u=count[t+1][a]-count[g][a];
                for(size_t i=0;i<prior.size()&&u;i++){
                    int p=prior[i];
                    U v=0;
                    for(int j=a*p+1;j<(a+1)*p;j++)
                        v=max(v,joint[t+1][i][j]-joint[g][i][j]);
                    u-=min(v,u);
                }
                best=min(best,u);
            }
            res[g]=max(best,res[g+1]);
        }
        return res;
    }
};

template<bool up> void applygate(int s,Group& t,const V& first,const V& gate){
    Group& g=gc[s-1];
    const V& h=g.common[up];
    int n=N-t.b;
    V p=minhist<up>(first,gate,n);
    V cnt(n+1);
    for(int j=0;j<=N;j++)if(h[j])
        for(int i=0;i<=n;i++)if(p[i]){
            int k=max(0,n-i-j);
            cnt[k]=add(cnt[k],ratio<up>(B(p[i])*h[j],S));
        }
    for(int i=0;i<=n;i++)
        t.joint[up][i]=add(t.joint[up][i],ratio<up>(B(cnt[i])*g.normal,t.normal));
}

// A fixed subdistribution on private lengths. Its tails are lower bounds
// for every admissible incoming unit; use this SAME integer array in both
// directions of the first-end Bonferroni estimate.
void prepare(){
    Reserve res(block);
    for(int t=0;t<int(gc.size());t++){
        auto& q=gc[t];
        int n=N-q.b;
        V u=res.lower(t),later(n+1);
        V first[2]={V(N+1),V(N+1)};
        for(int d=0;d<2;d++){
            q.joint[d]=V(n+1);
            first[d][0]=S;
        }
        for(int s=t;s>=0;s--){
            int b=gc[s].b;
            U rate=gc[s].s;
            V a(n+1);
            int k=s;
            for(int j=0;j<=n;j++){
                while(k<=t&&gc[k].b<j)k++;
                U left=add(u[k],later[j]);
                if(!j)a[j]=ratio<false>(B(S)*left,S-rate);
                else a[j]=add(left,ratio<false>(B(rate)*a[max(0,j-b)],S));
                later[j]=add(later[j],ratio<false>(B(rate)*a[max(0,j-b)],S));
                if(j)check(a[j-1]>=a[j]);
            }
            V gate(N+1);gate[n]=a[n];
            for(int i=0;i<n;i++)gate[i]=a[i]-a[i+1];
            if(!s){
                q.gate=move(gate);
            }else{
                first[0]=words<false>(first[0],b,rate);
                first[1]=words<true>(first[1],b,rate);
                applygate<false>(s,q,first[0],gate);
                applygate<true>(s,q,first[1],gate);
            }
        }
    }
}

// For a fixed common low part and fixed private suffixes,
// the unit classes of q may be permuted, preserving weight cap and mass.
template<bool up> Z cap(const V& f,int H,const vector<int>& units,
        const vector<V>& weights,U norm){
    int count=int(units.size());
    V pref((last+1)*(count+1));
    for(int i=0;i<=last;i++){
        U* row=pref.data()+i*(count+1);
        for(int j=0;j<count;j++)row[j+1]=f[i*H+units[j]];
        sort(row+1,row+1+count);
        for(int j=1;j<=count;j++)row[j]=add(row[j],row[j-1]);
    }
    Z total=0;
    for(size_t t=0;t<gc.size();t++){
        auto& g=gc[t];
        U mx=g.cap;
        U W=g.weight,used=W/mx,rem=W%mx;
        check(used<=U(count)&&(used<U(count)||!rem));
        const V& d=norm?weights[t]:(block?g.joint[up]:g.cnt[up]);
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
        total+=u*(norm?norm:g.normal);
    }
    return total;
}

using Price=array<Z,3>;
template<bool up> Price price(int R,int h){
    int H=R*h;
    check(H>0&&H<=5005&&gcd(H,3)==1);
    for(auto& g:gc){
        V a(H);
        for(auto [p,w]:g.primes){int j=p%H;a[j]=add(a[j],w);}
        g.cap=*max_element(a.begin(),a.end());
    }
    // Low owner l, forced l factor. First suffix must be coprime to h.
    // Second suffix has only the size restriction.
    vector<vector<V>> weights(low.size());
    for(auto& g:gc){
        V left=g.word[up],right=block?g.gate:left;
        for(int j=int(low.size())-1;low[j]>7;j--){
            V vals=minhist<up>(left,right,N-g.b);
            reverse(vals.begin(),vals.end());
            weights[j].push_back(move(vals));
            int p=low[j];
            if(p!=block)right=small<up>(right,p);
            if(h%p)left=small<up>(left,p);
        }
    }
    Price result{};
    int n=(last+1)*H;
    V f(n),y(n),z(n),own(n);
    vector<int> units,perm(H);
    for(int a=0;a<H;a++){
        f[a]=gcd(2*a+1,R)==1&&(2*a+1)%h==0?S:0;
        if(gcd(a,H)==1)units.push_back(a);
    }
    int pos=-1;
    for(U p:low){
        pos++;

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

        }

        if(p==U(block)){m=0;r=0;}
        if(p>7&&p!=U(block)){
            U i=p<=31?4:2,j=p<=31?3:1;
            for(int k=0;k<=last;k++)for(int a=0;a<H;a++){
                int t=k*H+a;
                int prev=max(k-b,0)*H+perm[a];
                own[t]=ratio<up>(B(m)*j*z[prev]+B(i)*(p-1)*(p*j-i)*p*y[t],d*j*p);
            }
            result[p==11?0:1]+=cap<up>(own,H,units,weights[pos],normlow[pos]);
        }
        for(int a=0;a<n;a++){
            f[a]=ratio<up>(B(l)*f[a]+B(m)*z[a]+B(r)*y[a],d);
            check(f[a]<=2*S);
        }
    }
    result[2]=cap<up>(f,H,units,{},0);
    if(block)cout<<"block "<<block<<' ';
    cout<<"sieve "<<R<<' '<<h<<' '<<(up?1:0);
    for(auto& e:result)cout<<' '<<e;
    cout<<endl;
    return result;
}

Price& operator-=(Price& a,const Price& b){
    for(size_t i=0;i<a.size();i++)a[i]-=b[i];
    return a;
}
Price& operator+=(Price& a,const Price& b){
    for(size_t i=0;i<a.size();i++)a[i]+=b[i];
    return a;
}
void show(int mode,const Z& amount){
    Z den=Z(1)<<(3*bits+qbits);
    check(amount>0);
    cout<<"combined "<<mode<<' '<<amount<<' '<<(amount*1000000000000000000UL+den-1)/den<<endl;
}
int main(int argc,char** argv){
    init();
    high<true>();
    high<false>();
    if(argc==2){
        int stop=stoi(argv[1]);
        for(int r:second)if(r<=stop){
            block=r;
            prepare();
            Price a=price<false>(35,1);
            for(int p:extra)a-=price<true>(35,p);
            cout<<"rebate "<<r;
            for(auto& e:a)cout<<' '<<e;
            cout<<endl;
        }
        return 0;
    }
    check(argc==1);
    Price all=price<true>(35,1);
    for(int p:extra)all-=price<false>(35,p);
    for(int p:extra)for(int q:extra)if(p<q)all+=price<true>(1,p*q);
    show(7,all[0]+all[1]+all[2]);
    show(11,all[1]+all[2]);
    show(241,all[2]);
}
