// From here: bash code/signvar.sh 15015 251 12 1000000
// Included inside Small, after admitting all primes through K.
void correct(){
    const int limit=SIGNVAR;
    check(K<=limit&&limit<=10000000);
    vector<int> primes;
    for(int p=3;p<=K;p+=2){
        bool ok=true;
        for(int d:primes)if(p%d==0)ok=false;
        if(ok)primes.push_back(p);
    }
    const int total=int(primes.size());
    vector<int> factors(R);
    for(int a=1;a<R;a++)for(int p:primes)
        if(a%p==0&&R%p==0)factors[a]++;
    for(int p:primes)if(R%p==0)factors[0]++;
    vector<bool> ok(R);
    for(int a=0;a<R;a++)ok[a]=gcd(2*a+1,R)==1;
    vector<int> step(total);
    for(int i=0;i<total;i++){
        Z v=power(primes[i],u);
        step[i]=int(mpz_sizeinbase(v.get_mpz_t(),2));
    }
    // A downward bound on (4/3)^t (1-(m/K)^(1/k)) / l^(1+1/k).
    auto credit=[](int l,int t,int k,int m){
        Z b=power(Z(unit)*power(4,t),k),c=power(3,t*k)*power(l,k+1);
        Z z=b/c;
        Z a0;mpz_root(a0.get_mpz_t(),z.get_mpz_t(),k);
        Z a1=rt(up(b*m,c*K),k);
        if(a0<=a1)return U(0);
        return narrow(a0-a1);
    };
    V other(z.size());
    fill(z.begin(),z.end(),0);
    vector<int> num(R);
    int count=0;
    const int slots=total+1;
    vector<U> c2(slots),c4(slots);
    auto visit=[&](auto&& self,int l,int from,int degree,int many)->void{
        int m=K;
#ifdef HALF_INDEX
        m=1;
        for(int a=1;a<=K;a+=2)if(l%a==0)
            for(int b=1;a*b<=K;b+=2)if(l%b==0)m=max(m,a*b);
#else
        while(l%m)m-=2;
#endif
        if(m<K){
            ++count;
            check(0<=many&&many<slots);
            for(int t=0;t<=many;t++){
                c2[t]=credit(l,t,2,m);c4[t]=credit(l,t,4,m);
            }
            int pos=min(N,degree)*R,common=gcd(l,R),x=l%R;
            for(int j=0;j<common;j++)num[j]=many-factors[gcd(common,j)%R];
            int a=0,j=0;
            for(int i=0;i<R;i++){
                if(ok[a]){
                    int t=num[j];check(0<=t&&t<=many);
                    z[pos+i]=add(z[pos+i],c2[t]);
                    other[pos+i]=add(other[pos+i],c4[t]);
                }
                a+=x;if(a>=R)a-=R;
                if(++j==common)j=0;
            }
        }
        for(int i=from;i<total&&l<=limit/primes[i];i++)
            self(self,l*primes[i],i,degree+step[i],many+(l%primes[i]!=0));
    };
    visit(visit,1,0,0,0);
    for(int h=N;h>=0;--h)for(int a=0;a<R;a++){
        int i=h*R+a;
        if(h<N){z[i]=add(z[i],z[i+R]);other[i]=add(other[i],other[i+R]);}
        check(x[2][i]>=z[i]&&x[3][i]>=other[i]);
        if(testonly)cout<<"rebate,"<<h<<','<<a<<','<<z[i]<<','<<other[i]<<'\n';
        x[2][i]-=z[i];x[3][i]-=other[i];
    }
    cerr<<"rebate "<<limit<<" count "<<count<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
