// From here: bash code/again.sh 0 256 32 4096 32
#define BRIDGE_GENERATOR_ONLY
#include "extend.cpp"
#include <array>
#include <vector>
using U=Word;
struct Wheel{
    int l;
    vector<int> start;
    explicit Wheel(int p):l(p),start(p,-1){
        for(int d=1;d<p;d++){
            for(int i=0;i<p;i++)if(((4*i+2)*d+1)%p==0){
                chk(start[d]==-1);start[d]=i;
            }
            chk(start[d]>=0);
        }
    }
};
int main(int argc,char**argv){
    chk(argc==6);
    int begin=stoi(argv[1]),end=stoi(argv[2]),lo=stoi(argv[3]),hi=stoi(argv[4]),threshold=stoi(argv[5]);
    chk(begin>=0&&end>begin&&end<=256&&lo>=32&&hi>lo&&hi<=1048576&&lo%2==0&&hi%2==0);
    chk(threshold>=32&&threshold<=1048576);
    auto start=chrono::steady_clock::now();
    Reader in(".work/rare"+to_string(begin)+"_"+to_string(end)+".pack");
    chk(in.head.lo==border(begin)&&in.head.hi==border(end)&&in.head.rows[packed::count]<15000000);
    vector<U> ds;
    for(int j=0;j<packed::count;j++){
        in.start(j);
        while(in.left){
            auto x=in.next();U c=gcd(x.a,x.b),d=x.p/2/c;
            chk(c>31&&2*d*c+1==x.p);
            if(c>U(threshold))ds.push_back(d);
        }
    }
    sort(ds.begin(),ds.end());ds.erase(unique(ds.begin(),ds.end()),ds.end());
    vector<Wheel> wheel;
    for(int p=3;p<=113;p+=2){
        bool prime=true;for(int i=3;i*i<=p;i+=2)if(!(p%i))prime=false;
        if(prime)wheel.emplace_back(p);
    }
    vector<uint8_t> skip(hi/2);
    cout<<"range,"<<begin<<','<<end<<','<<lo<<','<<hi<<','<<threshold<<','<<ds.size()<<'\n';
    const U top=border(end);
    U total=0,sieved=0,first=0,both=0,done=0;
    auto report=[&](){
        cerr<<done<<" orders "<<total<<" candidates "<<sieved<<" after wheel "<<first<<','<<both<<" powers"
            <<" wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
            <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    };
    for(auto d:ds){
        if(++done%200000==0)report();
        int last=hi/2;
        U t=top/2/d;
        if(t>=U(hi-1))continue;
        int left=max(lo/2,int((t+1)/2));
        chk(left<last&&d*(4*left+2)+1>top&&(left==lo/2||d*(4*left-2)+1<=top));
        total+=last-left;
        fill(skip.begin()+left,skip.end(),0);
        for(auto &w:wheel){
            int i=w.start[d%w.l];
            if(i<0)continue;
            i+=max(0,(left-i+w.l-1)/w.l)*w.l;
            chk(i>=left&&i<left+w.l);
            for(;i<last;i+=w.l)skip[i]=1;
        }
        for(int i=left;i<last;i++)if(!skip[i]){
            U c=2*i+1,p=2*d*c+1;
            chk(top<p&&p<(U(1)<<54));
            sieved++;
            Arithmetic ring(p);
            if(!ring.one(9,d))continue;
            first++;
            if(!ring.one(25,d))continue;
            cout<<"check,"<<d<<','<<c<<','<<p<<'\n';
            both++;
        }
    }
    report();
    cout<<"sum,"<<total<<','<<sieved<<','<<first<<','<<both<<'\n';
}
