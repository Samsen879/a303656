// Here: bash code/twoprice.sh 0 1 10500000
#define DUALROW_TYPES
#include "dualrows.cpp"
#include <gmpxx.h>
U rootfloor(unsigned x,unsigned r){
    mpz_class w=mpz_class(1)<<x;mpz_root(w.get_mpz_t(),w.get_mpz_t(),r);
    chk(w.fits_ulong_p());return w.get_ui();
}
struct Edge{
    U Z,T,V,Y;
    void init(unsigned j){
        unsigned L=32-__builtin_clz(j-1);
        Z=rootfloor(3*j,4);T=rootfloor(3*j,2);
        V=rootfloor((3*L+2)*j,2*L);
        Y=rootfloor(j,L);
        chk(Y<=100&&T<V);
    }
};
struct Cost{
    B n=0,t=0,aux=0,left=0,right=0;
    void put(U r,U m,B price,U error=0,U secondary=0){
        if(!r)return;
        chk(price>0&&r>=secondary&&B(-1)/(m+1)>price+error);
        B z=(m+1)*(price+error);
        chk(left+price*m>left&&right+z>right);
        n++;t+=r;aux+=secondary;left+=price*m;right+=z;
    }
    void dump()const{cout<<' '<<wide(n)<<' '<<wide(t)<<' '<<wide(aux)<<' '<<wide(left)<<' '<<wide(right);}
};
struct PriceTable{
    U n=0;
    Acc all,common;
    Cost now,then,high,alter;
    void take(const Entry&e,int j,const Edge&b,const vector<unsigned>&pr){
        U C=gcd(e.a,e.b),X=U(1)<<j;
        B H=B(e.a)*e.b;
        n++;
        auto big=[&](B v){return v>=1000000||20000*v*v>X;};
        auto flag=[&](U a){return a>=128||a*a*a*a*a*a>X;};
        if(!big(H)&&!flag(C))return;
        U M=e.p/2,m=(B(X)<<32)/e.p;
        chk(M%e.a==0&&M%e.b==0&&m>=(U(1)<<31)&&m<(U(1)<<32));
        if(flag(C)){
            U total=0,terms=0,t1=0,t2=0,a1=0,a2=0;
            B v1=0,v2=0;
            for(U u:SplitRows::divs(C))if(flag(u)){
                total+=u;terms++;
                U D=M/u;chk(D<(1ull<<32));
                vector<pair<U,U>> d{{1,59049}};
                auto factor=[&](U t){
                    U l=d.size(),den=t<=31?3:1;
                    for(U i=0;i<l;i++){
                        chk(d[i].second%den==0);
                        d.emplace_back(d[i].first*t,d[i].second/den);
                    }
                    do{D/=t;}while(D%t==0);
                };
                for(U l:pr){
                    if(l*l>D)break;
                    if(D%l==0)factor(l);
                }
                if(D>1)factor(D);
                chk(D==1);
                U y=b.Z/u/u/u;
                for(auto [a,w]:d){
                    t1++;a1+=(a>1);
                    v1+=B(u)*w;
                    if(a>y){t2++;a2+=(a>1);v2+=B(u)*w*(y?2:1);}
                }
            }
            common.add(terms,B(total)*m,B(total)*(m+1));
            now.put(t1,m,v1,0,a1);then.put(t2,m,v2,0,a2);
        }
        if(big(H)){
            U z=0,h=0,t=0,s=0;
            B r=0,rh=0,rt=0;
            auto v=SplitRows::divs(e.b);
            for(U u:SplitRows::divs(e.a))for(U w:v){
                B P=B(u)*w;
                if(!big(P))continue;
                U y=PairCash::root(P<<40);
                r+=y;z++;
                U c=gcd(u,w),k=(u/c)*(w/c);
                U l=k*c;chk(l<=M&&M%l==0&&P==B(c)*l);
                if(flag(c)&&k<1000000&&32*B(c)*k*k<=X)continue;
                h++;rh+=y;
                B key=P*l;
                if(key>b.T){t++;rt+=y;}
                else if(!flag(c)){
                    U L=M/l;
                    vector<U>d{1};
                    for(U p:pr){
                        if(p>b.Y||p>L)break;
                        if(L%p)continue;
                        U count=d.size(),a=1;
                        do{
                            L/=p;a*=p;
                            for(U i=0;i<count;i++)d.push_back(d[i]*a);
                        }while(L%p==0);
                    }
                    for(U a:d)if(key*a>b.T&&key*a<=b.V){s++;t++;rt+=y;}
                }
            }
            chk(r+z<=B(-1)/(m+1));
            all.add(z,r*m,(r+z)*(m+1));
            high.put(h,m,rh,h);alter.put(t,m,rt,t,s);
        }
    }
};
int main(int argc,char**argv){
    chk(argc==4);
    unsigned a=stoul(argv[1]),b=stoul(argv[2]);
    U limit=stoull(argv[3]);
    chk(a<b&&b<=256&&(!limit||(a==0&&b==1&&10000000<limit&&limit<=(1u<<24))));
    vector<unsigned> primes;
    vector<bool> composite(65537);
    for(unsigned k=3;k<=65536;k+=2)if(!composite[k]){
        primes.push_back(k);
        if(k<=256)for(unsigned i=k*k;i<=65536;i+=k*2)composite[i]=true;
    }
    auto start=chrono::steady_clock::now();
    PriceTable data[39]{};
    Edge edges[39]{};
    for(int j=23;j<=38;j++)edges[j].init(j);
    for(unsigned i=a;i<b;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                Entry e=f.next();
                if(limit&&e.p>limit)continue;
                int j=63-__builtin_clzll(e.p);chk(23<=j&&j<=38);
                data[j].take(e,j,edges[j],primes);
            }
        }
        if(i%8==7)cerr<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    for(int j=23;j<=38;j++)if(data[j].n){
        auto&r=data[j];cout<<j<<" "<<r.n;
        r.common.save();r.all.save();r.now.dump();r.then.dump();r.high.dump();r.alter.dump();cout<<"\n";
    }
    rusage mem{};getrusage(RUSAGE_SELF,&mem);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<" RSS "<<mem.ru_maxrss<<endl;
}
