int main(){
    Ring R;
    Z a,c;
    long n,q,w,m,d,phases;
    if(!(std::cin>>R.modulus>>a>>c>>n>>q>>w>>m>>d>>phases)
       || n<=q*w || m<=0 || d<2 || (d&(d-1))) return 2;
    std::vector<long> mask(m), mus(phases);
    for(auto &j:mask) std::cin>>j;
    for(auto &mu:mus) std::cin>>mu;
    Z b=c*q;
    Vec val(m+1),ifac(m*d+1);
    Z fac=1;
    for(long j=1;j<=m*d;++j) fac=R.mod(fac*j);
    ifac.back()=R.inv(fac);
    for(long j=m*d;j>0;--j) ifac[j-1]=R.mod(ifac[j]*j);
    for(long x=0;x<=m;++x){
        val[x]=1;
        for(long j:mask) val[x]=R.mod(val[x]*(a+b*(j+w*d*x)));
    }
    for(long h=1;h<d;h*=2){
        long k=h*m;
        Vec right=shift(R,val,ifac,h,d,2*k+1);
        Vec left=shift(R,val,ifac,k+1,1,k),next(2*k+1);
        for(long x=0;x<=2*k;++x)
            next[x]=R.mod((x<=k?val[x]:left[x-k-1])*right[x]);
        val.swap(next);
    }
    for(long mu:mus){
        if(mu<0 || mu>=q) return 2;
        const long eta=w*mu, lo=-(eta/q), hi=(n-1-eta)/q;
        const long blocks=(hi+1)/(d*w);
        if(blocks<=0 || (mu==0 && blocks>m*d+1)) return 2;
        Z z=1;
        Vec reads=mu==0?Vec(val.begin(),val.begin()+blocks)
                       :shift(R,val,ifac,mu,q*d,blocks);
        for(const Z &x:reads) z=R.mod(z*x);
        long fringe=0;
        for(long j:mask) if(j-w>=lo) {
            z=R.mod(z*(a+c*(eta+q*(j-w))));
            ++fringe;
        }
        for(long i=blocks*d*w;i<=hi;i+=w) for(long j:mask) if(i+j<=hi) {
            z=R.mod(z*(a+c*(eta+q*(i+j))));
            ++fringe;
        }
        std::cout<<mu<<" "<<blocks<<" "<<fringe<<" "<<R.gcd(z)
                 <<" "<<z.get_str(16)<<"\n";
    }
}
