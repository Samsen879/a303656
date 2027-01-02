// From here: bash code/weightmark.sh 52 4 250 8
// One importance-weighted divisor. k=1 receives an adaptive probability.
#define MARK_TABLES
#include "twomarks.cpp"
#include <map>
using Choice=vector<int8_t>;
map<int,V> prices;
int bucket,depth;
U ops=0;
int shade(int beta){return bucket?beta/bucket*bucket:beta;}
void singlejump(const V& in,V& out,const Group& g,U mx,Choice& plan,bool first){
    check(mx<LIM);ops++;
    const int p=g.lo,q=g.hi;
    int K=1; B z=p;
    while(B(2*(K+2))*mx>z*512){z*=p;K++;check(K<24);}
    const U cf=ceilw(B(q-1)*T,q);
    // Two options after a simple jump: stay, move.
    for(int m=0;m<=M;m++)for(int i=0;i<L;i++){
        int s=m*L+i,d=min(N,i+g.b)-i;
        auto onejump=[&](int left,int right,int j){
            const U a=in[left],b=in[min(left+L,M*L+left%L)];
            U avg=b;
            if(j>1){
                const U k=(U(1)<<(j-1))-1;
                avg=a<=b?a+((b-a+k)>>(j-1)):a-((a-b)>>(j-1));
            }
            return avg+in[right+L*min(j,M-m)];
        };
        U best;
        if(first){
            best=onejump(s,s+d,1);
            int action=1;
            for(int j=2;j<=depth;j++){
                U a=onejump(s,s+d,j),b=onejump(s+d,s,j);
                if(a<best){best=a;action=j;}
                if(b<best){best=b;action=-j;}
            }
            plan[s]=action;
        }else{
            int a=plan[s];best=a>0?onejump(s,s+d,a):onejump(s+d,s,-a);
        }
        out[s]=512+grouped(cf,best);
    }
    B pow=p;
    for(int k=2;k<=K;k++,pow*=p){
        int dm=floorlog(k+1);
        U num=(2<<dm)-(k+1),den=k+1;
        B div=pow*q*den;
        auto coeff=[&](U f){return U((B(q-1)*T*f+div-1)/div);};
        U a=coeff(num),c=coeff(den-num);
        for(int m=0;m<=M;m++){
            int x=min(M,m+dm),y=min(x+1,M);
            const U* f=in.data()+x*L,*h=in.data()+y*L;
            U* to=out.data()+m*L;
            for(int j=0;j<=k;j++){
                int off=min(N,g.b*j);
                for(int i=0;i<L;i++){
                    int l=min(N,i+off);
                    to[i]+=U((B(a)*f[l]+B(c)*h[l]+T-1)>>C);
                }
            }
        }
    }
}
void solo(const vector<Group>& groups,int beta){
    Choice plan((M+1)*L);
    for(int m=0;m<=M;m++){
        U y=S>>(35+2);
        y*=m==M?(U(8)*Q):min(U(5)<<m,U(8)*Q);
        fill(W.begin()+m*L,W.begin()+(m+1)*L,y);
    }
    for(auto it=groups.rbegin();it!=groups.rend();it++){
        const auto&g=*it;int p=g.lo,b=g.b;
        U maxw=*max_element(W.begin(),W.end());
        singlejump(W,H1,g,maxw,plan,true);
        F w=wgt(p),sig=sigma(p),lam=sig/(1+w*sig);
        int K=(N+b-1)/b;
        vector<F> y(K,F(0));
        if(p>97){y[0]=frac(p,p-1);for(int i=1;i<K;i++)y[i]=y[i-1]/p;}
        U mx=0;
        vector<Fee> fee(K);
        for(int m=0;m<=M;m++){
            U t=U(1)<<m;
            U cost=m==M?0:lower(p*lam/t,S/(one*one));check(cost<=S);
            F a=w*t/p;
            auto phi0=[&](F z)->F{
                if(m==M)return 2*z;
                if(z*a<=1)return z*z*a;
                return 2*z-1/a;
            };
            for(int e=0;e<K;e++){
                F e0=phi0(y[e]);
                if(!e&&p>97)e0-=phi0(F(1))*rate(p)*beta/1000000;
                check(e0>=0&&e0<=3);
                fee[e]={upper(e0,S),int(min(U(one/2),upper(a*y[e],one)))};
            }
            for(int i=0;i<L;i++){
                int pos=m*L+i;
                auto [reward,h]=fee[max(0,(N-i+b-1)/b-1)];
                U a0=H1[pos],z=W[pos],d=a0>z?a0-z:0;
                check(d<4096*S);
                U r=g.lo<=31?ceilq(4*d,3):gain(d,cost,h);
                U step=grouped(g.sum,reward+r);
                G[pos]=step;W[pos]+=step;mx=max(mx,step);
            }
        }
        for(int k=2;k<=g.count;k++){
            if(mx<=1024){for(auto&x:W)x+=64;break;}
            check(k<=16);
            singlejump(G,H1,g,mx,plan,false);
            mx=0;
            U s=ceilq(2*g.sum,k);
            for(size_t i=0;i<W.size();i++){
                U v=grouped(s,H1[i]);
                G[i]=v;W[i]+=v;mx=max(mx,v);
            }
        }
        U peak=*max_element(W.begin(),W.end());
        check(peak<LIM);
        if(tiny||p==17){
            for(int m:{0,3,8,16,21,23})for(int i:{0,N,N/2,N/4})
                cout<<"cell "<<beta<<" "<<p<<" "<<g.hi<<" "<<m<<" "<<i<<" "<<W[m*L+i]<<"\n";
        }
    }
    prices[beta]=W;
    cerr<<"beta "<<beta<<" ops "<<ops<<" peak "<<*max_element(W.begin(),W.end())<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}

#include <queue>
struct Option{
    const U* p;
    int m,ord;
    B key()const{return p[L*m]>=p[L*(m-1)]?B(p[L*m]-p[L*(m-1)])<<m:0;}
    bool operator<(const Option& other)const{
        B a=key(),b=other.key();
        if(a!=b)return a<b;
        return ord>other.ord;
    }
};
Z same[4];
U nops=0;
pair<B,B> mix(const vector<const U*>& val){
    int n=int(val.size());
    if(!n)return {};
    int m=floorlog(n);
    U a=(2<<m)-n,b=n-a;
    B baseline=0;
    for(auto p:val)baseline+=B(a)*p[m*L]+B(b)*p[(m+1)*L];
    // Greedy on dyadic probabilities using decreasing marginal savings.
    // All weights begin at 2^M. Spend the extra 2^M-n units in order.
    U left=(1<<M)-n;
    vector<Option> heap;heap.reserve(n);
    B sum=0;
    for(int i=0;i<n;i++){
        const U*p=val[i];sum+=p[M*L];heap.push_back({p,M,i});
    }
    make_heap(heap.begin(),heap.end());
    while(left&&!heap.empty()){
        pop_heap(heap.begin(),heap.end());
        auto top=heap.back();heap.pop_back();
        if(!top.key())break;
        nops++;
        int m=top.m;
        U d=top.p[m*L]-top.p[(m-1)*L],size=U(1)<<(M-m);
        if(left<size){
            sum-=(B(d)*left)>>(M-m);
            left=0;
        }else{
            sum-=d;left-=size;
            if(m>1){top.m--;heap.push_back(top);push_heap(heap.begin(),heap.end());}
        }
    }
    return {min(sum,(baseline+n-1)/n),baseline};
}
void primepower(int j,U n,U prod){
    if(j<5){
        int p=small[j];U t=n;
        for(int k=0;t<=(U(1)<<(tiny?22:52));k++,t*=p){
            powers[j]=k;primepower(j+1,t,prod*(k?4*(p-1):3*p-4));
        }
        return;
    }
    cases++;
    vector<Div> D={{1,1,0}};
    for(int i=0;i<5;i++){
        size_t size=D.size();U t=1;
        for(int k=1;k<=powers[i];k++){
            t*=small[i];
            for(size_t h=0;h<size;h++){
                U d=D[h].n*t;
                D.push_back({d,D[h].g*small[i],length(d)});
            }
        }
    }
    sort(D.begin(),D.end(),[](const Div& x,const Div& y){return x.n<y.n;});
    check(D.back().n==n&&D.size()<=(1<<13));
    visits+=D.size();peak=max(peak,U(D.size()));
    Z den=Z(243*R)*n;
    covered+=Y*prod*D.size()/den;
    for(int c=1;c<=3;c++){
        vector<const U*> val;
        for(auto&d:D)if(possible(c,d.g)){
            int b=shade(bet[d.g][c]);val.push_back(prices.at(b).data()+d.b);
        }
        if(val.empty())continue;
        auto [m,base]=mix(val);
        paid[c]+=ceilz(Y*wide(m)*prod,den*S);
        same[c]+=ceilz(Y*wide(base)*prod,den*val.size()*S);
    }
}
int main(int argc,char**argv){
    check(argc==5||argc==6);
    J=stoi(argv[1]);u=stoi(argv[2]);bucket=stoi(argv[3]);depth=stoi(argv[4]);
    start=101;tiny=argc==6;
    check(J>=24&&J<=80&&u>0&&u<=128&&J*u<=4096&&0<=bucket&&bucket<=1000&&depth<=20&&depth>=1);
    N=J*u;L=N+1;A=L;
    thresholds();load();auto ps=primes();
    cout<<"setup "<<J<<" "<<u<<" "<<start<<" "<<tiny<<" "<<M<<" "<<S<<" "<<T<<" "<<ps.size()<<"\n";
    cout<<"single "<<bucket<<" "<<depth<<"\n";
    testgain();
    W.resize(A*(M+1));G=H1=W;
    for(auto&g:ps)cout<<"group "<<g.lo<<" "<<g.hi<<" "<<g.b<<" "<<g.count<<" "<<g.sum<<"\n";
    prices[0]={};
    for(int g=1;g<=R;g++)if(R%g==0){
        for(int c=1;c<=3;c++)if(possible(c,g))prices[shade(bet[g][c])]={};
    }
    for(auto&[a,x]:prices)solo(ps,a);
    primepower(0,1,1);
    F total=1;
    for(auto p:small)total*=1+frac(4,3*(p-1));
    Z missing=ceilz(total.get_num()*Y,total.get_den())-covered;
    check(missing>0);
    U tail=0;
    for(const auto&[a,x]:prices)tail=max(tail,*max_element(x.begin(),x.end()));
    cout<<"initial "<<cases<<" "<<visits<<" "<<peak<<" "<<covered<<" "<<missing<<" "<<tail<<"\n";
    for(int c=1;c<=3;c++)cout<<"upper "<<c<<" "<<paid[c]<<" "<<(paid[c]+ceilz(missing*tail,S))<<" "<<same[c]<<"\n";
    cerr<<"selections "<<nops<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
