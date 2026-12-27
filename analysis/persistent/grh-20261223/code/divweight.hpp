// Here: bash code/divweight.sh 9 1000000
// Exact support of the small factors, bounding sqrt(max {i | l, i<=B}/B).
void reduce_col(Table& t,int Bmax,int lim,bool testonly){
    int R=t.R,N=t.N,u=t.u;
    check(Bmax>=3&&Bmax<=97&&Bmax%2==1&&Bmax<=lim&&lim<=10000000&&t.parity==4);
    vector<int> primes,steps0;
    for(int p=3;p<=Bmax;p+=2){
        bool ok=true;
        for(int z:primes)if(p%z==0)ok=false;
        if(ok){
            Z v;mpz_ui_pow_ui(v.get_mpz_t(),p,u);
            primes.push_back(p);steps0.push_back(mpz_sizeinbase(v.get_mpz_t(),2));
        }
    }
    int n=int(primes.size()),count=0;
    vector<int> common(R+1);
    for(int a=1;a<=R;++a)for(int l:primes)if(a%l==0)++common[a];
    V& discount=t.H;
    fill(discount.begin(),discount.end(),0);
    vector<bool> keep(R);
    for(int a=0;a<R;a++)keep[a]=gcd(2*a+1,R)==1;
    vector<int> left(R);
    V price(n+1);
    auto rec=[&](auto&& self,int l,int start,int j,int omega)->void{
        int g=Bmax;
        while(l%g)g-=2;
        if(g<Bmax){
            ++count;
            Z a=unit,b=l;
            for(int k=0;k<=omega;k++){
                Z lo=a/b,hi=root(ceilz(a*a*g,b*b*Bmax),2);
                Z v=lo-hi;if(v<0)v=0;
                check(v>=0&&mpz_fits_ulong_p(v.get_mpz_t()));
                price[k]=v.get_ui();
                a*=4;b*=3;
            }
            int shift=l%R,d=gcd(shift,R),off=min(j,N)*R;
            for(int i=0;i<d;i++){
                left[i]=omega-common[gcd(i,d)];
                check(0<=left[i]&&left[i]<=omega);
            }
            for(int x=0,y=0,z=0;x<R;++x){
                if(keep[y])discount[off+x]=add(discount[off+x],price[left[z]]);
                y+=shift;if(y>=R)y-=R;
                if(++z==d)z=0;
            }
        }
        for(int i=start;i<n&&l<=lim/primes[i];++i)
            self(self,l*primes[i],i,j+steps0[i],omega+(l%primes[i]!=0));
    };
    rec(rec,1,0,0,0);
    for(int j=N;j>=0;j--)for(int a=0;a<R;a++){
        int i=j*R+a;
        if(j<N)discount[i]=add(discount[i],discount[i+R]);
        check(t.T[i]>=discount[i]);
        t.T[i]-=discount[i];
        if(testonly)cout<<"less,"<<j<<','<<a<<','<<discount[i]<<'\n';
    }
    cerr<<"discount "<<Bmax<<' '<<lim<<" count "<<count<<" cpu "<<clock()/1e6<<endl;
}
