// Here: bash code/radialmean.sh 6 (also 4,5,7).
#include <fstream>
using ExtraCells=vector<uint32_t>;
ExtraCells load_extra(int s,bool small,int N){
    ifstream f(".work/radialextra_"+to_string(s)+(small?".test.bin":".bin"),ios::binary);
    uint32_t endian=1;
    check(bool(f)&&*reinterpret_cast<uint8_t*>(&endian)==1);
    ExtraCells v(R*(N+1));f.read(reinterpret_cast<char*>(v.data()),4*v.size());
    check(bool(f)&&f.peek()==EOF);
    return v;
}
// Index i in the fine table loses every bad term whose auxiliary length
// exceeds the maximum possible below i. This is a finite unbounded knapsack.
void subtract_extra(Block& a,int s,int u,bool small){
    int N=small?48:320,v=small?4:8,P=small?23:97;
    check(a.W==R&&a.cells==R);
    vector<int> r(a.n+1);
    for(int i=1;i<=a.n;i++){
        r[i]=1;
        for(int p=3;p<=P;p+=2){
            bool prime=true;
            for(int h=3;h<=p/h;h+=2)if(p%h==0)prime=false;
            int k=bits(p,u);
            if(prime&&k<i)r[i]=max(r[i],bits(p,v)+r[i-k]);
        }
    }
    auto all=load_extra(4,small,N);
    auto active=s>4?load_extra(s-4,small,N):ExtraCells(all.size());
    D discount=0,gain=0;int last=0;
    for(int i=0;i<=a.n;i++){
        if(r[i]<=N)last=i;
        for(int j=0;j<R;j++){
            U& x=a.t[i*R+j];
            if(r[i]<=N){
                int y=r[i]*R+j;
                D w=D(2501)*all[y]+D(2499)*active[y];
                D z=(w<<24)/5000;
                check(z<=x);
                discount+=z;
                x-=U(z);
            }
            if(i&&x>a.t[(i-1)*R+j]){
                gain+=x-a.t[(i-1)*R+j];
                x=a.t[(i-1)*R+j];
            }
        }
    }
    cerr<<"filter "<<a.n<<' '<<last<<' '<<r[last]<<' '<<r.back()<<' '<<show(discount)<<' '<<show(gain)<<'\n';
}
