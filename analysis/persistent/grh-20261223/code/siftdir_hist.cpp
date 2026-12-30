// Replay from here: TMPDIR="$PWD/.work" bash code/siftdir_hist.sh
#define BRIDGESIFT_LIBRARY
#include "bridgesift.cpp"
namespace hist {
constexpr int mod=15015,n=427;
U plus(U x,U z,int p){
    return add(x,p<=31?divround<true>(B(4)*z,3):add(z,z));
}
constexpr int bits=48;
constexpr U unit=U(1)<<bits;
U power(int num,int den){
    check(bits*den+num>=0);
    Z x=Z(1)<<(bits*den+num),root;
    if(!mpz_root(root.get_mpz_t(),x.get_mpz_t(),den))++root;
    check(mpz_fits_ulong_p(root.get_mpz_t()));
    return root.get_ui();
}
U local(int f,int t,int r){
    Z den=f,num=min(t,f)*min(t,f);
    if(r==2)return divround<true>(B(unit)*num.get_ui(),den.get_ui());
    Z in=((num<<(2*bits))-1)/den,root;
    mpz_sqrt(root.get_mpz_t(),in.get_mpz_t());
    check(mpz_fits_ulong_p(root.get_mpz_t()));
    return root.get_ui()+1;
}
void exact(int omit){
    V a(mod*(n+1)),y(a.size());
    vector<int> perm(mod);
    for(int j=0;j<mod;j++)if(gcd(2*j+1,mod)==1)a[j]=S;
    for(int p=3;p<=C;p+=2){
        bool ok=true;for(int s=3;s*s<=p;s+=2)if(p%s==0)ok=false;
        if(!ok||p==omit)continue;
        int b=length(p,n);
        Divider<true> quo(p);
        for(int j=0;j<mod;j++)perm[j]=p*j%mod;
        fill(y.begin(),y.begin()+b*mod,0);
        for(int l=b;l<n;l++){
            U *o=y.data()+l*mod,*ay=y.data()+(l-b)*mod,*x=a.data()+(l-b)*mod;
            for(int j=0;j<mod;j++){int k=perm[j];o[j]=quo(add(x[k],ay[k]));}
        }
        V tail(mod),z(mod),v(mod);
        for(int l=n-b;l<=n;l++)
            for(int j=0;j<mod;j++){
                int i=l*mod+j;
                tail[j]=add(tail[j],add(a[i],l<n?y[i]:0));
            }
        fill(z.begin(),z.end(),divround<true>(*max_element(tail.begin(),tail.end()),p-1));
        for(int pass=0;pass<56;pass++){
            for(int j=0;j<mod;j++){int k=perm[j];v[j]=quo(add(tail[k],z[k]));}
            z.swap(v);
        }
        copy(z.begin(),z.end(),y.begin()+mod*n);
        for(int l=b;l<=n;l++)for(int j=0;j<mod;j++){
            int i=l*mod+j;
            if(mod%p==0&&j%p==0)a[i]=add(a[i],y[i]);
            else a[i]=plus(a[i],y[i],p);
        }
    }
    for(int s:{0,1,2,3,4,8,33,-33,35,-35,37,-37,39,-39,256,-256,1024,-1024,4096,-4096,16384,-16384}){
        V coeff(n+1);
        for(int j=0;j<=n;j++){
            if(s>=0&&s<=8)coeff[j]=power(-3*j*s,260);
            else if(abs(s)<40){
                int r=s>0?1:2,t=abs(s)-30;
                coeff[j]=power(-3*j*r,65)*(r==1?t:t*t);
                for(int f:{1,3,5,7})if(j==(f==1?0:length(f,n)))coeff[j]=local(f,t,r);
            }
            else{
                int k=__builtin_ctz(abs(s)),r=s>0?1:2;
                coeff[j]=min({power(min(20*j*r,427*10),427),power(k*r,4),
                             power(65*k*r-6*j*r,130)});
            }
        }
        for(int g=1;g<=mod;g++)if(mod%g==0){
            V row(n+1);
            for(int j=0;j<mod;j++)if(gcd(j,mod)==g){
                B total=0;
                for(int l=n;l>=0;l--){
                    B v=B(coeff[l])*a[l*mod+j];
                    check(!__builtin_add_overflow(total,v,&total));
                    row[l]=max(row[l],divround<true>(total,unit));
                }
            }
            cout<<g<<','<<s;
            for(auto x:row)cout<<','<<x;
            cout<<endl;
        }
    }
}
}
int main(int argc,char** argv){
    int omit=argc>1?stoi(argv[1]):0;
    check(argc<=2&&(omit==0||omit==3));
    hist::exact(omit);
}
