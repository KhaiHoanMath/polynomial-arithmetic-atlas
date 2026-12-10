/* Complete proof for degree 8. No external databases. Run
   gp -f -q -s 100000000 octic.gp </dev/null
*/
verify(c,msg)={if(!c,error(msg))}
rec8(n)=sum(i=0,8,binomial(n,i)*x^(8-i));
checkslope(j,p,E,a)={
  my(q=8-j,C=valuation(binomial(8,j),p));
  verify(p^E>8 && C+valuation(q,p)==a && E>a,"slope parameters");
  for(i=0,7,if(i!=j,
     verify(q*(E-C+valuation(binomial(8,i),p)-valuation(i-j,p))>=(i-j)*(E-a),"coefficient bounds")));
}
coeffs8(k)={
  my(C=List(),hh=if(k==5,[4,2,1,1],[3,3,2,3]));
  forvec(v=vector(4,i,[0,hh[i]]),listput(C,prod(i=1,4,prime(i)^v[i])));
  Set(Vec(C))
}
residual8(k)={
  my(C=coeffs8(k),z=if(k==5,2,8),L=List(),A=List(),count=0);
  for(i=1,#C,for(j=1,#C,
    my(a=C[i],b=C[j]);
    if(a==b||gcd(a,b)>1,next);
    if(k==5 && a>b,next);
    fordiv(z,r,if(gcd(a*b,r)==1,listput(L,[a,b,r])))));
  L=Vec(L);print("k=",k," pairs before congruences: ",#L);
  my(mods=if(k==5,[11,25,31,41,61],[16,9,5,13,17,29]));
  for(t=1,#mods,my(p=mods[t],S=Set(vector(p,j,lift(Mod(j,p)^k))));
    L=select(d->setsearch(Set(concat(vector(#S,i,vector(#S,j,(d[1]*S[i]-d[2]*S[j])%p)))),d[3]%p),L));
  my(Q=Set(vector(#L,i,L[i][1..2])));
  print("k=",k," pairs after congruences: ",#L," forms: ",#Q);
  for(j=1,#Q,my(a=Q[j][1],b=Q[j][2],f=a*x^k-b,T=0);
     if(!polisirreducible(f),verify(k==4 && issquare(a) && issquare(b),"reducible form"),
         T=thueinit(f,1);count++);
     for(i=1,#L,if(L[i][1]!=a || L[i][2]!=b,next);
        my(r=L[i][3],W=List());
        if(type(T)=="t_INT",
           for(u=1,r,for(v=1,r,if(a*u^k-b*v^k==r,listput(W,[u,v])))),
           W=thue(T,r));
        for(h=1,#W,
           my(u=W[h][1],v=W[h][2]);
           verify(a*u^k-b*v^k==r,"Thue solution");
           if(k==4,u=abs(u);v=abs(v));
           if(u*v<=0,next);
           my(n=if(k==5,3,0)+z/r*if(u>0,a*u^k,-b*v^k));
           if(n>=10,listput(A,n)))));
  print("k=",k," irreducible forms: ",count);
  Set(Vec(A))
}
frobenius(n)={
  forprime(p=11,1000,my(Z=factormod(rec8(n),p,1));if(vecmax(Z[,2])>1,next);
    if(setsearch(Set(Vec(Z[,1])),5),return(p)));0
}
octic()={
  my(U=[[4,3],[3,0],[2,1],[2,1]],V=[[4,3],[4,0],[3,0],[8,0]]);
  for(i=1,4,checkslope(3,prime(i),U[i][1],U[i][2]);checkslope(0,prime(i),V[i][1],V[i][2]));
  my(A=residual8(5));print("5-cycle exceptions to inspect: ",A);
  my(B=vector(#A,i,frobenius(A[i])));print("primes: ",B);verify(vecmin(B)>0,"5-cycle");
  my(R=residual8(4));print("factorization cases: ",R);
  for(i=1,#R,verify(polisirreducible(rec8(R[i])),"irreducibility"));
  print("All octic checks passed.")
}
iferr(octic(),err,print(err);quit(1));
