// Here: bash code/quarterrows.sh 0 1 10500000
#define DUALROW_TYPES
#include "dualrows.cpp"
#include <map>
vector<U> basis;
void prepare(){
    vector<bool> comp(1<<20);
    for(U p=3;p<comp.size();p+=2)if(!comp[p]){
        basis.push_back(p);
        for(U x=p*p;x<comp.size();x+=2*p)comp[x]=true;
    }
}
constexpr U S3=19683,S5=97656250000000000ull; // 3^9 and 50^10
struct Part{U d,v,w;};
vector<Part> parts(U d){
    vector<Part> r{{1,S3,S5}};
    auto step=[&](U q){
        U n=r.size(),t=1;
        do{
            t*=q;d/=q;
            for(U i=0;i<n;i++){
                auto a=r[i];a.d*=t;
                if(q>31){
                    chk(a.v%3==0&&a.w<=U(-1)/2);
                    a.v=a.v/3*4;a.w*=2;
                }else{
                    chk(a.w%50==0&&a.w/50<=U(-1)/53);
                    a.w=a.w/50*53;
                }
                r.push_back(a);
            }
        }while(d%q==0);
    };
    for(auto q:basis){
        if(q*q>d)break;
        if(d%q==0)step(q);
    }
    if(d>1)step(d);
    chk(d==1);
    return r;
}
struct Quarter {
    Acc old;
    map<U,Acc> now;
    U n=0;
    void see(const Entry& e,int j){
        ++n;
        U X=1ull<<j,C=gcd(e.a,e.b);
        auto high=[&](U u){return u>=128||u*u*u*u*u*u>X;};
        if(!high(C))return;
        U w=(B(X)<<32)/e.p;
        U M=e.p/2;B T=B(X)*j/16;
        B sum=0;
        U count=0;
        for(U u:SplitRows::divs(C))if(high(u)&&u<=X/300001){
            bool first=u<256&&u*u*u*u*u<=X;
            U d=M/u;B cost=0;U k=0;
            for(auto a:parts(d)){
                if(a.d==d||B(u)*u*u*a.d<=T)continue;
                ++k;
                cost+=first?B(a.w):B(a.v)*u;
                sum+=B(a.v)*u;
            }
            chk(cost<=B(-1)/(w+1));
            count+=k;
            if(k)now[first?u:0].add(k,cost*w,cost*(w+1));
        }
        chk(sum<=B(-1)/(w+1));
        old.add(count,sum*w,sum*(w+1));
    }
    void print(int j)const{
        cout<<j<<" "<<-1<<" "<<n;old.save();cout<<"\n";
        for(const auto& l:now){
            cout<<j<<" "<<l.first<<" 0";l.second.save();cout<<"\n";
        }
    }
};
int main(int argc,char**argv){
    chk(argc==4);
    int a=stoi(argv[1]),b=stoi(argv[2]);U limit=stoull(argv[3]);
    chk(0<=a&&a<b&&b<=256&&(!limit||(a==0&&b==1&&limit==10500000)));
    auto start=chrono::steady_clock::now();
    prepare();Quarter sums[39];
    for(int i=a;i<b;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                auto e=f.next();
                if(limit&&e.p>limit)continue;
                int j=63-__builtin_clzll(e.p);
                chk(23<=j&&j<=38);
                sums[j].see(e,j);
            }
        }
        if(i%8==7)cerr<<i+1<<" cpu "<<clock()/double(CLOCKS_PER_SEC)<<endl;
    }
    for(int j=23;j<=38;j++)if(sums[j].n)sums[j].print(j);
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<clock()/double(CLOCKS_PER_SEC)<<" RSS "<<r.ru_maxrss<<endl;
}
