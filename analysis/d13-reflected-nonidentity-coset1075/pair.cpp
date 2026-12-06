int main() {
    Ring R;
    Z a,c,xi;
    long n,q,w,m,d,s;
    if(!(std::cin>>R.modulus>>a>>c>>n>>q>>w>>m>>d>>s>>xi)
       || n<=q*w || m<=0 || s<=0 || d!=12) return 2;
    std::vector<long> J(m), mus(s);
    for(auto &j:J) if(!(std::cin>>j) || j<0 || j>=w) return 2;
    for(auto &mu:mus) if(!(std::cin>>mu) || mu<0 || mu>=q) return 2;
    long k=2*m*s, nb=((n-1-w*(*std::max_element(mus.begin(),mus.end())))/q+1)/(d*w);
    if(nb<=0) return 2;
    Z b=c*q;
    Vec small(2*m+1),val(k+1,1),ifac(k*(d/2)+1);
    Z f=1;
    for(size_t j=1;j<ifac.size();++j) f=R.mod(f*j);
    ifac.back()=R.inv(f);
    for(size_t j=ifac.size()-1;j>0;--j) ifac[j-1]=R.mod(ifac[j]*j);
    for(long x=0;x<=2*m;++x){
        small[x]=1;
        for(long j:J){
            Z u=a+b*(j+w*d*x);
            small[x]=R.mod(R.mod(small[x]*u)*(xi-u));
        }
    }
    for(long mu:mus){
        Vec col;
        if(mu==0){
            col=small;
            Vec extra=shift(R,small,ifac,2*m+1,1,k-2*m);
            col.insert(col.end(),extra.begin(),extra.end());
        }else col=shift(R,small,ifac,mu,q*d,k+1);
        for(long x=0;x<=k;++x) val[x]=R.mod(val[x]*col[x]);
    }
    const Vec base=val;
    long h=1;
    for(long nh:{2L,3L,6L,12L}){
        long deg=h*k,out=(nh==d)?nb:nh*k+1;
        Vec right=shift(R,nh==2*h?val:base,ifac,h,d,out);
        Vec extra=shift(R,val,ifac,deg+1,1,out>deg+1?out-deg-1:0),next(out);
        for(long x=0;x<out;++x)
            next[x]=R.mod((x<=deg?val[x]:extra[x-deg-1])*right[x]);
        val.swap(next);
        h=nh;
    }
    Z v=1;
    long fringe=0;
    for(const Z &x:val) v=R.mod(v*x);
    auto add=[&](const Z &u){v=R.mod(R.mod(v*u)*(xi-u)); ++fringe;};
    for(long mu:mus){
        long eta=w*mu,lo=-(eta/q),hi=(n-1-eta)/q;
        for(long j:J) if(j-w>=lo) add(a+c*(eta+q*(j-w)));
        for(long i=nb*d*w;i<=hi;i+=w) for(long j:J) if(i+j<=hi)
            add(a+c*(eta+q*(i+j)));
    }
    std::cout<<nb<<" "<<fringe<<" "<<R.gcd(v)<<" "<<v.get_str(16)<<"\n";
}
