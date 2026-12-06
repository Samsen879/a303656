int main() {
    Ring R;
    Z a,b;
    unsigned long n,w,m,d;
    if (!(std::cin>>R.modulus>>a>>b>>n>>w>>m>>d)
        || !m || !w || d<2 || (d&(d-1))) return 2;
    std::vector<unsigned long> J(m);
    for (auto &j:J) if (!(std::cin>>j) || j>=w) return 2;
    if (!std::is_sorted(J.begin(),J.end()) ||
        std::adjacent_find(J.begin(),J.end())!=J.end()) return 2;
    const auto blocks=n/w/d;
    if (!blocks) return 2;
    Vec ifac(m*(d/2)+1), val(m+1);
    Z fac=1;
    for (size_t j=1;j<ifac.size();++j) fac=R.mod(fac*j);
    ifac.back()=R.inv(fac);
    for (size_t j=ifac.size()-1;j>0;--j) ifac[j-1]=R.mod(ifac[j]*j);
    for (size_t x=0;x<val.size();++x) {
        val[x]=1;
        for (auto j:J) val[x]=R.mod(val[x]*(a+b*(x*d*w+j)));
    }
    for (unsigned long h=1;h<d;h*=2) {
        const auto k=h*m, out=(2*h==d)?blocks:2*k+1;
        Vec right=shift(R,val,ifac,h,d,out);
        Vec left=shift(R,val,ifac,k+1,1,out>k+1?out-k-1:0);
        Vec next(out);
        for (size_t x=0;x<out;++x)
            next[x]=R.mod((x<=k?val[x]:left[x-k-1])*right[x]);
        val.swap(next);
    }
    Z result=1;
    for (const Z &z:val) result=R.mod(result*z);
    unsigned long tail=0;
    for (auto i=blocks*d*w;i<n;i+=w)
        for (auto j:J) if (j<n-i) {
            result=R.mod(result*(a+b*(i+j)));
            ++tail;
        }
    std::cout<<blocks<<" "<<tail<<" "<<R.gcd(result)
             <<" "<<result.get_str(16)<<"\n";
}
