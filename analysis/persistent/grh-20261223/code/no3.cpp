// Here: bash code/no3.sh 256 2 20
#define BRIDGE_SHARED_ONLY
#include "cost39.cpp"
int main(int argc,char **argv){
    chk(argc==4);
    int n=stoi(argv[1]),lo=stoi(argv[2]),hi=stoi(argv[3]);
    chk(1<=n&&n<=256&&2<=lo&&lo<hi&&hi<=20);
    init();Blocks blocks(n,".work/p");Work w(20);
    vector<Entry> data;
    cout<<"slice,total,groups,labels,ordered,peak,visits,unique,G"<<endl;
    for(int s=lo;s<hi;s++){
        w.stat=Stats{};
        auto flush=[&](){
            if(data.empty())return;
            w.round(data.data(),data.data()+data.size(),0);
            data.clear();
        };
        U total=blocks.range(s,s+1,[&](int,const Entry& x){
            if(x.p%12!=7)return;
            U C=gcd(x.a,x.b),D=x.p/2/C;
            if(D%3==0)return;
            chk(C%3==0&&D%x.q==0&&x.p==2*D*C+1);
            if(!data.empty()&&x.q!=data.back().q)flush();
            chk(data.size()<1600000);
            // Compute the Gram column with coefficient I(r)/D.
            data.push_back({x.q,x.p,C,C});
        });
        flush();
        auto&t=w.stat;
        chk(!t.old&&!t.outer&&!t.large&&t.sum[1][0].str()==t.sum[2][0].str());
        cout<<s<<","<<total<<","<<t.groups<<","<<t.fresh<<","<<t.inner<<","<<t.peak<<","<<t.visits
             <<","<<t.unique<<","<<t.sum[2][0].str()<<endl;
        rusage ru{};getrusage(RUSAGE_SELF,&ru);
        cerr<<"slice "<<s<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" peak KiB "<<ru.ru_maxrss<<endl;
    }
}
