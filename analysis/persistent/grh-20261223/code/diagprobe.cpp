// Here: bash code/diagprobe.sh 0 3
// HEURISTIC. Replay the exact old random streams for the diagonal only.
#define DIAGPROBE
#include "rangeprobe.cpp"
struct Counters {
    U n=0,k=0;
    long double unit=0,val=0,peak=0;
    Z p=0;
    void add(const Hit&h,const Z&D,long double w){
        n++;
        if(h.value>1)k++;
        unit+=w*h.m;
        long double x=w*h.value*h.value*h.m;
        val+=x;
        if(x>peak){
            peak=x;
            p=2*h.c*D+1;
        }
    }
    void write(U size)const{
        cout<<n<<" "<<k<<" "<<unit/size<<" "<<val/size<<" "<<peak/size<<" "<<p<<"\n";
    }
};
int main(int argc,char**argv){
    insist(argc==3);
    int first=stoi(argv[1]),last=stoi(argv[2]);
    insist(0<=first&&first<=last&&last<=8);
    I Q=last==8?100000000:last==7?10000000:1000000;
    vector<I> ps;vector<bool> composite(Q+1);
    for(I l=3;l<=Q;l+=2)if(!composite[l]){
        ps.push_back(l);
        if(l<=Q/l)for(I i=l*l;i<=Q;i+=2*l)composite[i]=true;
        if(l<=47)sieveprod*=l;
    }
    insist(sieveprod==307444891294245705ull);
    ofstream null;
    null.setstate(ios::badbit);
    const int sizes[]={1,4,5,7,3,1,1,1,1};
    cout<<setprecision(18);
    for(int k=first;k<=last;k++){
        Dist f(k,false,ps);U n=sizes[k]*45000;
        cout<<"scale "<<k<<" "<<n<<" "<<f.power<<" "<<f.tops.back()<<"\n";
        for(int i=0;i<32;i++){
            gen.seed(3094132+1000*i+2*k);
            Draw x;Hit a[NSLOT];Collect m;
            Counters sums[NCUT][8];
            for(U j=0;j<n;j++){
                x.sample(f);
                if(x.n[0]<=300001)continue;
                int b=m.side(x,0,a,null);
                if(!b)continue;
                long double w=f.tops.back()*expl(-static_cast<long double>(f.power)*x.logs);
                for(int t=0;t<b;t++){
                    int h=a[t].bin;
                    if(2<=h&&h<=7)sums[a[t].step][h].add(a[t],x.n[0],w);
                }
            }
            for(int c=0;c<NCUT;c++)for(int j=2;j<=7;j++){
                cout<<k<<" "<<i<<" "<<c<<" "<<j<<" ";
                sums[c][j].write(n);
            }
        }
        cout.flush();
        cerr<<"band "<<k<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<"\n";
    }
}
