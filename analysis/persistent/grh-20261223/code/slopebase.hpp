// Replay from here: bash code/slopecells.sh 226 6 0 6 24
// Strictly positive local lambda factors in the first Cauchy step.
// For i>0,j=0 use geom(r^-1 x). For i>0,j>=1 use
// geom(x)*(1+geom(r^-1 x)+r/(p-r)).
Vec init(){
    Vec r(64);
    vector<Vec> state(64,Vec(N+1)),price(64,Vec(R));
    for(int i=0;i<64;i++){
        r[i]=num();state[i][0]=r[i];
        for(auto&x:price[i])x=num();
    }
    int primes[]={3,5,7,11,13,17,19,23,29,31};
    for(int a=0;a<6;a++){
        int p=num(),k=num();assert(p==primes[a]);
        Scalar I=num();assert(num()==1);
        Scalar z=num(),x=num(),end=num(),v=num(),last=num();
        for(int i=0;i<64;i++){
            int j=i|(1<<a);if(j==i)continue;
            Vec& A=state[i];Vec& B=state[j];
            Vec U=geom(A,k,v,last),V=geom(B,k,x,end),H=geom(V,k,v,last);
            for(int l=0;l<=N;l++){
                A[l]+=I*z*B[l];B[l]=I*(U[l]+V[l]+H[l]+z*V[l]);
            }
        }
    }
    Vec W((N+1)*R);
    for(int a=0;a<64;a++)
        for(int j=0;j<=N;j++)for(int t=0;t<R;t++)
            W[j*R+t]+=state[a][j]*price[a][t];
    for(int a=6;a<10;a++){
        int p=num(),k=num();assert(p==primes[a]);
        Scalar I=num(),u=num(),z=num(),x=num(),end=num(),v=num(),last=num();
        for(int t=0;t<R;t++){
            Vec b(N+1);
            for(int j=0;j<=N;j++)b[j]=W[j*R+t];
            auto X=geom(b,k,x,end),V=geom(b,k,v,last),H=geom(X,k,v,last);
            for(int j=0;j<=N;j++)W[j*R+t]=b[j]+I*(z*b[j]+u*(V[j]+X[j]+H[j]+z*X[j]));
        }
    }
    return W;
}
