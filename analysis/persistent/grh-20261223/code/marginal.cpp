// Here: bash code/marginal.sh 256 257 0 3 3 0
#define BRIDGE_SHARED_ONLY
#define BRIDGE_FUSED
#define BRIDGE_FRAMES
#define BRIDGE_LOW 11
#include "cost39.cpp"
#include <gmpxx.h>
#include <cassert>
#include <ctime>
#include <map>
namespace marginal {
constexpr U E=U(1)<<48;
inline B ceilq(B a,B b){chk(b);return a/b+(a%b!=0);}
inline B plusb(B a,B b){B x;chk(!__builtin_add_overflow(a,b,&x));return x;}
inline B mulb(B a,B b){B x;chk(!__builtin_mul_overflow(a,b,&x));return x;}
using Z=mpz_class;
static Z big(B v){Z w(U(v>>64));w<<=64;w+=U(v);return w;}
struct Axis{
    int n,base;
    U p;
    Z den;
    vector<Z> diag;
    vector<vector<Z>> mix;
    // c_i = al[i]/(d (p-1) p^i), Z_p=z/(d (p-1)^2), I=e/d.
    Axis(U l,U high,int off):base(off),p(l){
        U e=l<=31?4:2,d=l<=31?3:1;
        U z=d*(l-1)*(l-1)+e*(3*l-1);
        vector<U> al={d*(l-1)+e},pot={1};
        while(pot.back()<=high/l){
            pot.push_back(pot.back()*l);
            al.push_back(e*(pot.size()*(l-1)+1));
        }
        n=al.size();chk(2<=n&&n<=29);
        Z common=1;
        for(auto t:al)common=lcm(common,Z(t));
        den=common*common*(l-1);
        vector<Z> rev;
        for(auto t:al)rev.push_back(common/t);
        mix.assign(n,vector<Z>(n));
        for(int i=0;i<n;i++){
            diag.push_back(common*rev[i]*z*pot[i]);
            for(int j=0;j<n;j++)mix[i][j]=rev[i]*rev[j]*z*((i||j)?e:d)*pot[min(i,j)]*(l-1);
        }
    }
};
inline U C2(U x){return x<2?0:x*(x-1)/2;}
inline U C3(U x){return x<3?0:x*(x-1)*(x-2)/6;}
struct Cell {
    int depth;
    vector<B> m[4];
    void init(int d,U n){
        depth=d;chk(d>=0&&d<=3&&n<5000);
        chk(d<=2||C3(n)<30000000);
        m[0].resize(1);if(d>=1)m[1].resize(n);
        if(d>=2)m[2].resize(C2(n));
        if(d>=3)m[3].resize(C3(n));
    }
    inline void put(B weight,const int *idx,int k){
        m[0][0]=plusb(m[0][0],weight);
        if(depth>=1)for(int i=0;i<k;i++){
            U u=idx[i];
            m[1][u]=plusb(m[1][u],weight);
            if(depth>=2)for(int j=i+1;j<k;j++){
                U v=u+C2(idx[j]);
                m[2][v]=plusb(m[2][v],weight);
                if(depth==3)for(int t=j+1;t<k;t++){
                    U z=v+C3(idx[t]);
                    m[3][z]=plusb(m[3][z],weight);
                }
            }
        }
    }
    B at(const Axis*const* axes,int d,int num){
        int c=0;U v=0;
        for(int j=0;j<d;j++){
            const auto &a=*axes[j];
            int e=num%a.n;num/=a.n;
            if(e){
                U z=a.base+e-1;
                v+=c==0?z:c==1?C2(z):C3(z);
                c++;
            }
        }
        chk(!num&&v<m[c].size());
        return m[c][v];
    }
};
struct Levels {
    Cell mass;
    int depth;
    U q,labels=0,orders=0;
    B Uprice=0;
    U low,high,selector;
    vector<Axis> axis;
    int ix[3001];
    Z F[4],Jcost[4];
    U sets[4]{};
    Levels(U Q,U limit,int d,U price):depth(d),q(Q),selector(price){
        int len=0;
        low=high=E;
        for(U p:primes){
            if(p>=q)break;
            ix[p]=axis.size();axis.emplace_back(p,limit/q,len);
            len+=axis.back().n-1;
            U r=p<=31?3:1,w=p<=31?4:2;
            U num=r*(p-1)+w,den=r*(p-1);
            low=fit(B(low)*num/den);high=fit(ceilq(B(high)*num,den));
        }
        low/=q-1;high=fit(ceilq(high,q-1));
        mass.init(depth,len);
    }
    inline void add_order(U D,U g,U n){
        chk(q<3001&&D%q==0&&g>=16&&D>300001);
        labels+=n;orders++;
        U l=low,h=high,den=q<=31?3:1,bits=q<=31?2:0;
        U r=D;
        do{r/=q;}while(r%q==0);
        int idx[10],k=0;
        auto one=[&](U p,int i){
            chk(k<10&&p<q&&p>2);
            const auto&a=axis[ix[p]];chk(a.p==p&&1<=i&&i<a.n);
            idx[k]=a.base+i-1;chk(k==0||idx[k]>idx[k-1]);k++;
            U x=p<=31?3:1,y=p<=31?4:2;
            U s=x*((i+1)*(p-1)+1),t=x*(p-1)+y;
            l=fit(B(l)*s/t);h=fit(ceilq(B(h)*s,t));
            den*=x;bits+=1+(p<=31);
        };
        for(U p:primes){
            if(p*p>r)break;
            if(r%p==0){int i=0;do{r/=p;i++;}while(r%p==0);one(p,i);}
        }
        if(r>1)one(r,1);
        chk(bits<=22&&den<=177147&&l&&h>=l);
        B v=B(D)*den;
        B w=ceilq(mulb(B(h)<<(20+bits),g),v);
        B floor0=(B(l)<<(24+bits))/v;
        chk(w>=floor0&&floor0);
        B price;
        if(w<(B(1)<<64)){
            price=ceilq(w*w,floor0);
        } else {
            Z W=big(w),L=big(floor0);
            Z u=(W*W+L-1)/L;
            chk(u>=0&&mpz_sizeinbase(u.get_mpz_t(),2)<=128);
            Z t=u>>64;
            price=(B(t.get_ui())<<64)+u.get_ui();
        }
        Uprice=plusb(Uprice,price);mass.put(w,idx,k);
#ifdef MARG_CHECK
        cerr<<"entry "<<q<<' '<<D<<' '<<g<<' '<<big(w)<<' '<<big(floor0)<<'\n';
#endif
    }
    vector<B> grid;
    vector<Z> f,u,out;
    const Axis *a[3];
    Z localF,localJ;
    void compute(int d){
        sets[d]++;
        if(d==0){
            F[0]=big(mass.m[0][0]);F[0]*=F[0];Jcost[0]=F[0];
            return;
        }
        int N=1;
        Z den=1;
        for(int j=0;j<d;j++){N*=a[j]->n;den*=a[j]->den;}
        grid.resize(N);f.resize(N);u.resize(N);
        for(int i=0;i<N;i++)grid[i]=mass.at(a,d,i);
        for(int j=0,h=1;j<d;j++){
            int n=a[j]->n,step=h*n;
            for(int b=0;b<N;b+=step)for(int k=b;k<b+h;k++){
                auto &x=grid[k];
                for(int i=1;i<n;i++){
                    B y=grid[k+i*h];chk(x>=y);x-=y;
                }
            }
            h=step;
        }
        localF=0;
        for(int i=0;i<N;i++){
            f[i]=big(grid[i]);
            u[i]=f[i];
            if(!grid[i])continue;
            Z v=f[i]*f[i];
            for(int j=0,h=i;j<d;j++){int n=a[j]->n;v*=a[j]->diag[h%n];h/=n;}
            localF+=v;
        }
        for(int j=0,h=1;j<d;j++){
            int n=a[j]->n,step=h*n;out.resize(n);
            for(int b=0;b<N;b+=step)for(int k=b;k<b+h;k++){
                for(int r=0;r<n;r++)out[r]=0;
                for(int t=0;t<n;t++){
                    const auto &x=u[k+t*h];if(!x)continue;
                    const auto &col=a[j]->mix[t];
                    for(int r=0;r<n;r++)mpz_addmul(out[r].get_mpz_t(),x.get_mpz_t(),col[r].get_mpz_t());
                }
                for(int r=0;r<n;r++)out[r].swap(u[k+r*h]);
            }
            h=step;
        }
        localJ=0;
        for(int i=0;i<N;i++)if(grid[i])mpz_addmul(localJ.get_mpz_t(),f[i].get_mpz_t(),u[i].get_mpz_t());
        chk(localJ>=0&&localJ<=localF);
        F[d]+=localF/den;Jcost[d]+=localJ/den;
    }
    void visit(int d,size_t i){
        compute(d);
        if(d==depth)return;
        for(;i<axis.size();i++){
            a[d]=&axis[i];visit(d+1,i+1);
        }
    }
    void evaluate(vector<pair<U,U>>& marks,int s){
        sort(marks.begin(),marks.end());
        for(size_t i=0,j;i<marks.size();i=j){
            U g=marks[i].second;
            for(j=i+1;j<marks.size()&&marks[j].first==marks[i].first;j++)add(g,marks[j].second);
            add_order(marks[i].first,g,j-i);
        }
        visit(0,0);
        cout<<s<<','<<q<<','<<axis.size()<<','<<labels<<','<<orders<<','<<big(Uprice);
        for(int j=0;j<=depth;j++)cout<<','<<sets[j]<<','<<F[j]<<','<<Jcost[j];
        cout<<'\n';
        marks.clear();
    }
};
}
int main(int argc,char**argv){
    chk(argc==7);
    int i=stoi(argv[1]),j=stoi(argv[2]),s0=stoi(argv[3]),s1=stoi(argv[4]),d=stoi(argv[5]),mode=stoi(argv[6]);
    chk(256<=i&&i<j&&j<=2048&&0<=s0&&s0<s1&&s1<=11&&1<=d&&d<=3&&(d<3||s1<=4));
    chk(mode==0||mode==1||mode==2||mode==31||mode==127);
    rlimit limit{1580ull<<20,1580ull<<20};chk(setrlimit(RLIMIT_AS,&limit)==0);
    Blocks blocks(j,".work/lo",i);
    init();
    vector<pair<U,U>> a;
    cout<<"margin,"<<i<<','<<j<<','<<s0<<','<<s1<<','<<d<<','<<mode<<",48,72\n";
    for(int s=s0;s<s1;s++){
        U lastq=0,seen=0,total=0;
        auto finish=[&](){
            if(a.empty())return;
            marginal::Levels r(lastq,blocks.limit/2,d,mode);
            r.evaluate(a,s);total+=r.labels;
        };
        U all=blocks.range(s,s+1,[&](int z,const Entry&e){
            chk(z==s&&e.p>border(i)&&e.p<=blocks.limit&&e.a&&e.b&&e.p/2%e.a==0&&e.p/2%e.b==0);
            U c=gcd(e.a,e.b),D=(e.p/2)/c,H=e.p/2/min(e.a,e.b),k=fit(B(e.a/c)*(e.b/c));
            chk(D>300001&&D%H==0&&k&&D%k==0&&B(D/H)*(D/H)<=D);
            if(mode!=2&&c<=U(mode))return;
            seen++;
            if(lastq!=e.q&&!a.empty())finish();
            lastq=e.q;
            a.emplace_back(D,mode==2?16*(D/H):gamma16(D,k,H));
        });
        finish();
        chk(seen==total&&total<=all&&((mode!=0&&mode!=2)||all==total));
        cout.flush();
        rusage ru{};chk(getrusage(RUSAGE_SELF,&ru)==0);
        cerr<<"slice "<<s<<" labels "<<seen<<" cpu "<<clock()/1e6<<" KiB "<<ru.ru_maxrss<<endl;
    }
}
