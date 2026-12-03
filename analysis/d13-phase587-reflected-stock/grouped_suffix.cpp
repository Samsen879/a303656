int main() {
    Ring R;
    Z a,c;
    long n,q,w,m,d,s;
    if(!(std::cin>>R.modulus>>a>>c>>n>>q>>w>>m>>d>>s)
       || n<=q*w || m<=0 || s<=0 || d<2 || (d&(d-1))) return 2;
    std::vector<long> J(m), mus(s);
    for(auto &j:J) if(!(std::cin>>j) || j<0 || j>=w) return 2;
    for(auto &mu:mus) if(!(std::cin>>mu) || mu<0 || mu>=q) return 2;
    auto unique=[](std::vector<long> v){
        std::sort(v.begin(),v.end());
        return std::adjacent_find(v.begin(),v.end())==v.end();
    };
    if(!unique(J) || !unique(mus)) return 2;
    const long k=m*s;
    const long B=((n-1-w*(*std::max_element(mus.begin(),mus.end())))/q+1)/(d*w);
    if(B<=0) return 2;
    Z b=c*q;
    Vec small(m+1),val(k+1,1),ifac(k*(d/2)+1);
    Z f=1;
    for(size_t i=1;i<ifac.size();++i) f=R.mod(f*i);
    ifac.back()=R.inv(f);
    for(size_t i=ifac.size()-1;i>0;--i) ifac[i-1]=R.mod(ifac[i]*i);
    for(long x=0;x<=m;++x){
        small[x]=1;
        for(long j:J) small[x]=R.mod(small[x]*(a+b*(j+w*d*x)));
    }
    for(long mu:mus){
        Vec col;
        if(mu==0){
            col=small;
            Vec extra=shift(R,small,ifac,m+1,1,k-m);
            col.insert(col.end(),extra.begin(),extra.end());
        }else{
            col=shift(R,small,ifac,mu,q*d,k+1);
        }
        for(long x=0;x<=k;++x) val[x]=R.mod(val[x]*col[x]);
    }
    for(long h=1;h<d;h*=2){
        const long deg=h*k,out=(2*h==d)?B:2*deg+1;
        Vec right=shift(R,val,ifac,h,d,out);
        Vec extra=shift(R,val,ifac,deg+1,1,out>deg+1?out-deg-1:0),next(out);
        for(long x=0;x<out;++x)
            next[x]=R.mod((x<=deg?val[x]:extra[x-deg-1])*right[x]);
        val.swap(next);
    }
    Z v=1;
    long fringe=0;
    for(const Z &x:val) v=R.mod(v*x);
    for(long mu:mus){
        const long eta=w*mu,lo=-(eta/q),hi=(n-1-eta)/q;
        for(long j:J) if(j-w>=lo){
            v=R.mod(v*(a+c*(eta+q*(j-w))));
            ++fringe;
        }
        for(long i=B*d*w;i<=hi;i+=w) for(long j:J) if(i+j<=hi){
            v=R.mod(v*(a+c*(eta+q*(i+j))));
            ++fringe;
        }
    }
    std::cout<<B<<" "<<fringe<<" "<<R.gcd(v)<<" "<<v.get_str(16)<<"\n";
}
