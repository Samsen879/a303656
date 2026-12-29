// Here: bash code/colorrows.sh 0 1 10500000
#define DUALROW_TYPES
#include "dualrows.cpp"
constexpr U S3=19683;
struct More {
    U incl=0,available=0,lifts=0,single=0,gap=0;
    Acc a;
    void save()const{
        cout<<" "<<incl<<" "<<available<<" "<<lifts<<" "<<single<<" "<<gap;a.save();
    }
};
vector<U> primes;
void prepare(){
    vector<bool> comp(1<<20);
    for(U p=3;p<comp.size();p+=2)if(!comp[p]){
        primes.push_back(p);
        for(U j=p*p;j<comp.size();j+=2*p)comp[j]=true;
    }
}
vector<pair<U,U>> parts(U r,bool weighted){
    vector<pair<U,U>> v{{1,S3}};
    for(auto q:primes){
        if(q*q>r)break;
        if(r%q)continue;
        U m=v.size();
        for(U t=q;;t*=q){
            r/=q;
            for(U i=0;i<m;i++){
                auto [u,w]=v[i];
                if(weighted&&q>31){chk(w%3==0);w=w/3*4;}
                v.emplace_back(u*t,w);
            }
            if(r%q)break;
        }
    }
    if(r>1){
        U m=v.size();
        for(U i=0;i<m;i++){
            auto [u,w]=v[i];
            if(weighted&&r>31){chk(w%3==0);w=w/3*4;}
            v.emplace_back(u*r,w);
        }
    }
    return v;
}
struct ColorRecord {
    U n=0;
    More a,b;
    void accept(const Entry&e,int j){
        n++;
        U X=1ull<<j,C=gcd(e.a,e.b),M=e.p/2;
        B P=B(e.a)*e.b;
        auto big=[&](B v){return v>=1000000||20000*v*v>X;};
        auto high=[&](U v){return v>=128||v*v*v*v*v*v>X;};
        if(!high(C)&&!big(P))return;
        U w=(B(X)<<32)/e.p;
        chk((1ull<<31)<=w&&w<(1ull<<32));
        B T=B(X)*j/16;
        if(high(C)){
            B sum=0;
            U count=0;
            for(U u:SplitRows::divs(C))if(high(u)){
                a.incl++;
                if(u>X/300001)continue;
                U d=M/u;
                a.available++;U before=count;
                for(auto [t,f]:parts(d,true)){
                    if(t==d||B(u)*u*u*t<=T)continue;
                    chk(t*u<=X/3);
                    ++count;sum+=B(f)*u;
                    if(t==1)++a.single;
                }
                if(count==before)a.gap++;
                else a.lifts++;
            }
            chk(sum<=B(-1)/(w+1));
            a.a.add(count,sum*w,sum*(w+1));
        }
        if(big(P)){
            U count=0;
            B sum=0;
            auto v=SplitRows::divs(e.b);
            for(U u:SplitRows::divs(e.a))for(U y:v)if(big(B(u)*y)){
                b.incl++;
                B l=B(u)*y;
                U m=l/gcd(u,y),d=M/m;
                chk(m*d==M);
                U num=0;b.available++;
                if(l*m>T){b.single++;num=1;}
                else{
                    for(auto [t,f]:parts(d,false)){
                        if(t==d||l*m*t<=T)continue;
                        chk(t*m<=X/3&&t!=1&&f==S3);
                        num++;
                    }
                }
                if(!num)b.gap++;
                else{
                    b.lifts++;
                    count+=num;
                    sum+=B(PairCash::root(l<<40))*num;
                }
            }
            chk(sum+count>=sum&&sum+count<=B(-1)/(w+1));
            b.a.add(count,sum*w,(sum+count)*(w+1));
        }
    }
};
int main(int argc,char**argv){
    chk(argc==4);
    unsigned a=stoul(argv[1]),b=stoul(argv[2]);
    U limit=stoull(argv[3]);
    chk(a<b&&b<=256&&(!limit||(a==0&&b==1&&10000000<limit&&limit<=(1u<<24))));
    auto start=chrono::steady_clock::now();
    ColorRecord data[39]{};
    prepare();
    for(unsigned i=a;i<b;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                Entry e=f.next();
                if(limit&&e.p>limit)continue;
                int j=63-__builtin_clzll(e.p);
                chk(23<=j&&j<=38);
                data[j].accept(e,j);
            }
        }
        if(i%4==3)cerr<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<'\n';
    }
    for(int j=23;j<=38;j++)if(data[j].n){
        auto&r=data[j];
        cout<<j<<" "<<r.n;r.a.save();r.b.save();cout<<"\n";
    }
    rusage mem{};getrusage(RUSAGE_SELF,&mem);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<" RSS "<<mem.ru_maxrss<<endl;
}
