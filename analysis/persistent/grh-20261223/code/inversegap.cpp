// Here: bash code/inversegap.sh 40 101
#define BRIDGE_GENERATOR_ONLY
#define BRIDGE_44
#include "extend.cpp"
#include <vector>
struct Step{I r,k;};
static I inv(I n,I p){
    Word a=1,x=n%p;
    for(I b=p-2;b;b>>=1){
        if(b&1)a=a*x%p;
        x=x*x%p;
    }
    chk(a*n%p==1);return I(a);
}
int main(int argc,char **argv){
    chk(argc==3); (void)&generate_rows;
    unsigned j=stoul(argv[1]);
    Word c=stoul(argv[2]),c3=c*c*c;
    chk(j>=40&&j<=43&&101<=c&&c<=143&&c%2==1&&c3*c3<=(1ull<<j));
    Word l=max<Word>(10000*c3,((1ull<<(j-1))+c-1)/c)|1ull;
    Word h=c3*c*c-2;
    chk(l<=h&&l%2==1&&h%2==1);
    Word n=(h-l)/2+1,p0=2*c*l+1,stride=4*c;
    Word last=p0+(n-1)*stride;
    chk(last==(h*c*2+1)&&(p0>>j)==1&&(last>>j)==1);
    I cut=1u<<(j/2+1);
    chk(Word(cut)*cut>last);
    vector<unsigned char> small(cut);
    vector<Step> steps;
    for(I r=3;r<cut;r+=2)if(!small[r]){
        if(Word(r)*r<cut)for(I k=r*r;k<cut;k+=r*2)small[k]=1;
        if(c%r==0)continue;
        I k=(r-p0%r)*inv(stride,r)%r;
        chk((p0+stride*k)%r==0);
        steps.push_back({r,k});
    }
    cout<<"bounds "<<j<<' '<<c<<' '<<l<<' '<<h<<' '<<n<<' '<<p0<<' '<<last<<'\n';
    Word primes=0,first=0,both=0;
    constexpr I width=1u<<22;
    vector<unsigned char> ok(width);
    for(Word offset=0;offset<n;offset+=width){
        I end=min<Word>(width,n-offset);
        fill(ok.begin(),ok.begin()+end,1);
        for(auto& w:steps){
            I i=w.k;
            for(;i<end;i+=w.r)ok[i]=0;
            w.k=i-end;
        }
        for(I i=0;i<end;i++)if(ok[i]){
            Word d=l+2*(offset+i),p=2*d*c+1;
            Arithmetic z(p);
            primes++;
            if(!z.one(9,d))continue;
            first++;
            if(!z.one(25,d))continue;
            both++;cout<<p<<'\n';
        }
        if(offset&&offset%(width*128)==0)
            cerr<<offset<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    cout<<"total "<<primes<<' '<<first<<' '<<both<<endl;
    rusage ru{};chk(!getrusage(RUSAGE_SELF,&ru));
    cerr<<"CPU "<<double(clock())/CLOCKS_PER_SEC<<" RSS "<<ru.ru_maxrss<<endl;
}
