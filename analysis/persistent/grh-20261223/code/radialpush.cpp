// Here: bash code/radialpush.sh 2 (also 1 and 3). See RADIALPUSH.md.
#include <algorithm>
#include <array>
#include <ctime>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using U=uint64_t;
using D=unsigned __int128;
constexpr U unit=U(1)<<36;
constexpr U step=U(1)<<52;
constexpr int R=15015;
static string show(D n){
    string s;do{s+=char('0'+(n%10));n/=10;}while(n);
    reverse(s.begin(),s.end());return s;
}
static void check(bool x){if(!x)throw logic_error("radialpush range");}
static int bits(int p,int u){
    mpz_class v;mpz_ui_pow_ui(v.get_mpz_t(),p,u);
    return int(mpz_sizeinbase(v.get_mpz_t(),2));
}
static U up(D n,D d){D z=(n+d-1)/d;check(z<(D(1)<<63));return U(z);}
struct Block{
    int W,n;
    vector<int> perm;
    vector<U> t,g,h,y;
    Block(int W,int n):W(W),n(n){
        t.resize((n+1)*W);g.resize(t.size());h.resize(t.size());
        perm.resize(W);y.resize(W);
    }
    void project(const Block& old,int ell){
        check(W*ell==old.W&&old.n>=n);
        for(int i=0;i<=n;i++)for(int j=0;j<old.W;j++)
            if(j%ell)t[i*W+j%W]=max(t[i*W+j%W],old.t[i*old.W+j]);
    }
    void refine(int p,int b,int height){
        check(0<=height&&height<=n&&height<=400);n=height;
        U m=*max_element(t.begin(),t.begin()+W);
        check(m<(U(1)<<60));
        for(int j=0;j<W;j++){
            perm[j]=U(p)*j%W;
            g[j]=(m+p-2)/(p-1);
            h[j]=(g[j]*p+p-2)/(p-1);
        }
        for(D c=1;c<(D(1)<<48);c*=p){
            for(int j=0;j<W;j++){
                int l=perm[j];
                y[j]=(t[l]+g[l]+p-1)/p;
            }
            copy(y.begin(),y.end(),g.begin());
        }
        for(D c=1;c<(D(1)<<48);c*=p){
            for(int j=0;j<W;j++)y[j]=g[j]+(h[perm[j]]+p-1)/p;
            copy(y.begin(),y.end(),h.begin());
        }
        for(int i=1;i<=min(n,b);i++){
            copy_n(g.begin(),W,g.begin()+i*W);copy_n(h.begin(),W,h.begin()+i*W);
        }
        for(int i=b+1;i<=n;i++){
            int I=i*W,J=(i-b)*W;
            for(int j=0;j<W;j++){
                int l=J+perm[j];
                g[I+j]=(t[l]+g[l]+p-1)/p;
                h[I+j]=g[I+j]+(h[l]+p-1)/p;
            }
        }
    }
    U top(int i,int b,int p)const{
        if(i<=b)return g[1];
        check(i-b<=n);
        int l=(i-b)*W+perm[1];
        return (t[l]+g[l]+p-1)/p;
    }
    void advance(int p,bool push){
        // m0=(B*(p-1)+A)/(B*(p-1)), ratio=m0/(p^2 m1)= (B*(p-1)+A)/(p*A*(2*p-1)).
        D A=p<=31?4:2,B=p<=31?3:1,S=p-1,N=B*S+A;
        D V=D(p)*A*(2*p-1),H=push?N:0;
        // Cancel V to keep products below 128 bits at p=2^24.
        // D0-1 = (A*V+B*S*H)/(B*S*(V-H)).
        U a=up((A*V+B*S*H)*step,B*S*(V-H));
        U c=up(A*p*step,B*S);
        U b=up(A*p*p*step,B*S*S);
        if(!push){b=c;c=up(A*step,B);}
        check(a<=2*step&&b<=3*step&&c<=3*step);
        for(int j=0;j<W;j++)check(g[j]<(U(1)<<60)&&h[j]<(U(1)<<61));
        for(int j=0;j<(n+1)*W;j++)
            t[j]+=U((D(a)*t[j]+D(b)*g[j]+D(c)*h[j]+step-1)>>52);
    }
};
int main(int argc,char**argv){
    check(argc==4);
    int s=stoi(argv[1]),small=stoi(argv[2]),push=stoi(argv[3]);
    check(1<=s&&s<=3&&(small==0||small==1)&&(push==0||push==1));
    int Q=small?137:1<<24,u=small?3:10,L=small?9:40;
    array<int,4> cuts=small?array<int,4>{13,17,23,31}:array<int,4>{500,14000,240000,1700000};
    array<int,4> lost{13,11,7,5};
    Block a(R,L*u);
    for(int x=0;x<R;x++){
        bool z=x%3==0,w=x%5==1||x%5==3;
        bool active=s==1?w:s==2?z:(w!=z);
        a.t[x]=(gcd(2*x+1,R)==1&&active?unit:0);
    }
    vector<bool> comp(Q+1);D sum=0;
    int stage=0,count=0,used=0;U ops=0;
    cout<<"# "<<s<<" "<<Q<<" "<<u<<" "<<L<<" "<<R<<" "<<unit<<" "<<push;
    for(int z:cuts)cout<<" "<<z;
    cout<<"\nq,count,used,ops,numerator,terminal\n";
    for(int p=3;p<=Q;p+=2)if(!comp[p]){
        if(p<=Q/p)for(int f=p*p;f<=Q;f+=2*p)comp[f]=true;
        int b=bits(p,u),h=max(0,L*u-b);
        while(stage<4&&p>cuts[stage]){
            cerr<<count<<" primes to "<<cuts[stage]<<" cells "<<a.W<<" ops "<<ops
                      <<" CPU "<<double(clock())/CLOCKS_PER_SEC<<"\n";
            int ell=lost[stage++];check(a.W%ell==0);
            Block next(a.W/ell,h);next.project(a,ell);a=move(next);
        }
        count++;ops+=U(h+1)*a.W;
        a.refine(p,b,h);
        if(p>97){
            used++;
            U x=a.top(L*u,b,p);
            D v=((D(x)<<36)+p-2)/(p-1);
            check(sum+v>=sum);sum+=v;
        }
        a.advance(p,push);
        if(small||count==24||used==10||used==100||used==1000||used==10000||used==100000||used==1000000)
            cout<<p<<","<<count<<","<<used<<","<<ops<<","<<show(sum)<<","<<*max_element(a.t.begin(),a.t.begin()+a.W)<<"\n";
    }
    U m=*max_element(a.t.begin(),a.t.begin()+a.W);
    check(m<(U(1)<<60));
    cerr<<"end "<<Q<<" cells "<<a.W<<" ops "<<ops<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<"\n";
    cout<<Q+1<<","<<count<<","<<used<<","<<ops<<","<<show(sum)<<","<<m<<"\n";
}
