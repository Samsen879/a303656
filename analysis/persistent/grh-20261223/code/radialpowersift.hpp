// Here after radialextra.sh: bash code/radialpowersift.sh 2 (also 1 and 3).
// One saturated length shift S for a prime p; solve H = S(X+H)/d.
struct PowerSift{
    Table& t;
    V h,upper,lower;
    PowerSift(Table& table):t(table),h(t.W.size()),upper(h.size()),lower(h.size()){}
    template<bool ceil> void apply(const V& x,V& y,int b,U d,U tot){
        fill(y.begin(),y.end(),0);
        U R=t.R,N=t.N;
        auto div=[&](U a){return ceil?up(a,d):a/d;};
        for(U i=0;i<N;i++){
            U u=min<U>(i+b,N)*R;
            for(U a=0;a<R;a++){
                U j=i*R+a,l=u+t.next[a];
                y[j]=div(y[j]);
                y[l]=add(y[l],add(y[j],x[j]));
            }
        }
        V z(R,ceil?up(tot,d-1):0),v(R);
        for(int k=0;k<40;k++){
            copy(y.begin()+N*R,y.end(),v.begin());
            for(U a=0;a<R;a++){
                int dst=t.next[a];v[dst]=add(v[dst],add(z[a],x[N*R+a]));
            }
            for(U a=0;a<R;a++)z[a]=div(v[a]);
        }
        copy(z.begin(),z.end(),y.begin()+N*R);
    }
    // Add one degree of the old table, preserving both p and p^2 denominators.
    void step(V& x,V& marked,int b,int p){
        U tot=0;for(U z:x)tot=add(tot,z);
        if(tot==0)return;
        apply<true>(x,h,b,p,tot);
        apply<true>(x,upper,b,p*p,tot);
        apply<false>(x,lower,b,p*p,tot);
        U n=p<=31?4:2,d=p<=31?3:1;
        U den=d*d*p*p*(p+1),z0=p<=31?n*(2*p*d-n*(p+1)):0;
        U z1=n*(p*d-n)*(p+1)-z0,r=n*d*(p-1);
        if(extra_prime(p,t.R)){
            U f=(p-1)*(p-1);z0*=f;z1*=f;r*=f;den*=(p-2)*(p-2);
        }
        check(den>0&&den<(U(1)<<40)&&z0+z1+(p+1)*r<(U(1)<<40));
        int R=t.R,N=t.N;
        V end(x.begin()+N*R,x.end());
        for(int i=N;i>=0;i--){
            const U* row=i==N?end.data():x.data()+i*R;
            int k=min(i+b,N)*R;
            for(int a=0;a<R;a++){
                int j=i*R+a,l=k+t.next[a];
                B h1=B(p+1)*h[j];
                check(lower[j]<=upper[j]&&lower[j]<=h1);
                U y0=upw(B(z0)*row[a]+B(r)*upper[j],den);
                U y1=upw(B(z1)*row[a]+B(r)*(h1-lower[j]),den);
                x[l]=add(x[l],y0);marked[l]=add(marked[l],y1);
            }
        }
    }
};
