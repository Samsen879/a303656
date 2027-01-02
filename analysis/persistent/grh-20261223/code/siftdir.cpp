// Replay from here: TMPDIR="$PWD/.work" bash code/siftdir.sh
#define BRIDGESIFT_LIBRARY
#include "bridgesift.cpp"
namespace sd {
constexpr int modulus=15015,ticks=427;
void base(bool active){
    int n=ticks-length(C,ticks);
    Table<true> t(modulus,1,n);
    for(int a=0;a<modulus;a++)
        t.T[a]=((a%3==0)==active&&gcd(2*a+1,modulus)==1)?S:0;
    for(int p=3;p<=C;p+=2){
        bool ok=true;for(int s=3;s*s<=p;s+=2)if(p%s==0)ok=false;
        if(ok)t.small(p,length(p,ticks));
    }
    for(int g=1;g<=modulus;g++)if(modulus%g==0&&(active||g==1)){
        V row(n+1);
        for(int a=0;a<modulus;a++)if(gcd(a,modulus)==g)
            for(int i=0;i<=n;i++)row[i]=max(row[i],t.T[i*modulus+a]);
        cout<<active<<','<<g;
        for(int i=0;i<=n;i++){
            if(i)check(row[i]<=row[i-1]);
            cout<<','<<row[i];
        }
        cout<<endl;
    }
}
}
int main(){
    sd::base(true);sd::base(false);
}
