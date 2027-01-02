// From here: bash code/conserve.sh 15015 251 24 4
#define SIFT_LIBRARY
#include "pairedsift.cpp"
// For n<R^2, the product n*recip fits 64 bits. Use one correction.
struct Mod {
    int R;
    U recip;
    Mod(int r):R(r),recip((1ull<<44)/r){check(r>1&&r<=255255);}
    int mul(int a,int b)const{
        U n=U(a)*b;
        U t=n-((n*recip)>>44)*R;
        return t>=U(R)?int(t)-R:int(t);
    }
};
static U total(const V& v){U t=0;for(U a:v)t=add(t,a);return t;}
int main(int argc,char** argv){
    check(argc==5||argc==6);
    int r=stoi(argv[1]),p=stoi(argv[2]),j=stoi(argv[3]),c=stoi(argv[4]);
    bool detail=argc>5;
    check(r>=15 && r%15==0 && 255255%r==0);
    check(37<=p && p<=5003 && 7<=j && j<=24 && p<(1<<j));
    check(c>=1&&c<=4&&(!detail||r<=105));
    Mod mod(r);
    Table tab(r,p,0,c,false);
    vector<int> units,inv(r);
    for(int a=1;a<r;a++)if(gcd(a,r)==1){
        units.push_back(a);mpz_class z,v=a,den=r;
        check(mpz_invert(z.get_mpz_t(),v.get_mpz_t(),den.get_mpz_t())!=0);
        inv[a]=z.get_ui();check(mod.mul(a,inv[a])==1);
    }
    V L(r);
    vector<bool> seen(1<<j);
    int pcnt=0;
    for(int l=3;l<(1<<j);l+=2)if(!seen[l]){
        pcnt++;
        if(l<=(1<<j)/l)for(int t=l*l;t<(1<<j);t+=2*l)seen[t]=true;
        if(l>p){
            L[l%r]=add(L[l%r],up(2*unit,l));
            continue;
        }
        for(int i=0;i<r;i++)tab.next[i]=int(U(i)*l%r);
        tab.threshold(l,1);tab.masses(l,1);
    }
    U s=total(L);check(s<3*unit);
    for(int a=0;a<r;a++)if(!inv[a])check(L[a]==0);
    cout<<"setup,"<<r<<','<<p<<','<<j<<','<<c<<','<<unit<<','<<units.size()<<','<<pcnt<<','<<s<<','<<total(tab.W)<<','<<wide(accumulate(tab.T.begin(),tab.T.end(),B(0)))<<'\n';
    auto conv=[&](const V& X,int d){
        // d>0 is the next exponential coefficient, d=0 unused.
        V out(r);
        for(int a:units){
            B t=0;
            for(int i:units)t+=B(L[i])*X[mod.mul(a,inv[i])];
            out[a]=upw(t,d*unit);
        }
        return out;
    };
    V A(r),K(r);
    K[1]=A[1]=unit;
    for(int d=1;d<=25;d++){
        check(total(A)<64*unit);
        A=conv(A,d);
        for(int a:units)K[a]=add(K[a],A[a]);
        if(d%5==0)cerr<<"power "<<d<<" cpu "<<clock()/1e6<<endl;
        cout<<"power,"<<d<<','<<total(A)<<','<<*max_element(A.begin(),A.end())<<'\n';
    }
    for(int a:units)K[a]=add(K[a],1);
    U mass=total(K);
    check(mass<32*unit&&total(tab.W)<4096*unit&&*max_element(tab.T.begin(),tab.T.end())<4096*unit);
    cerr<<"kernel "<<units.size()<<" cpu "<<clock()/1e6<<endl;
    V W(r),T(r),H(r);
    for(int a=0;a<r;a++){
        B w=0,y=0;
        for(int i:units){
            int k=mod.mul(a,i);
            w+=B(K[inv[i]])*tab.W[k];
            y+=B(K[i])*tab.T[k];
        }
        W[a]=upw(w,unit);
        T[a]=upw(y,unit);
        H[a]=upw(B(T[a])*T[a],unit);
        if(detail)cout<<"cell,"<<a<<','<<tab.W[a]<<','<<tab.T[a]<<','<<L[a]<<','<<K[a]<<','<<W[a]<<','<<T[a]<<','<<H[a]<<'\n';
    }
    U v=total(W);int win=-1;B high=0;
    for(int h:units){
        B t=0;
        for(int a=0;a<r;a++)t+=B(W[a])*H[mod.mul(a,h)];
        if(t>high){win=h;high=t;}
        if(detail)cout<<"test,"<<h<<','<<wide(t)<<'\n';
    }
    cout<<"paid,"<<mass<<','<<v<<','<<*max_element(T.begin(),T.end())<<','<<win<<','<<wide(high)<<'\n';
    cerr<<"shift "<<win<<" cpu "<<clock()/1e6<<endl;
}
