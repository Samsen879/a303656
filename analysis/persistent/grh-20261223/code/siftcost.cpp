// Replay from here: TMPDIR="$PWD/.work" bash code/siftcost.sh
#define BRIDGESIFT_LIBRARY
#include "bridgesift.cpp"
int main(){
    constexpr int mod=15015,ticks=427;
    int n=4*ticks-length(C,ticks);
    Table<true> x(mod,1,n);
    for(int a=0;a<mod;a++)x.T[a]=gcd(2*a+1,mod)==1?S:0;
    for(int p=3;p<=C;p+=2){
        bool ok=true;
        for(int s=3;s*s<=p;s+=2)if(p%s==0)ok=false;
        if(ok)x.small(p,length(p,ticks));
    }
    for(int g=1;g<=mod;g++)if(mod%g==0){
        V row(n+1);
        for(int a=0;a<mod;a++)if(gcd(a,mod)==g)
            for(int i=0;i<=n;i++)row[i]=max(row[i],x.T[i*mod+a]);
        cout<<g;
        for(int i=0;i<=n;i++){
            if(i)check(row[i]<=row[i-1]);
            cout<<','<<row[i];
        }
        cout<<endl;
    }
}
