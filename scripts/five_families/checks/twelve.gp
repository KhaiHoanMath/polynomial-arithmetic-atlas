/* Degree 12. Standard PARI/GP, no precomputed data. */
verify12(c,msg)={if(!c,error(msg))}
rec12(n)=sum(i=0,12,binomial(n,i)*x^(12-i));
slope12()={
  my(U=[[4,3],[3,2],[2,1],[2,0],[2,1]]);
  for(k=1,5,my(p=prime(k),e=U[k][1],a=U[k][2],c=valuation(binomial(12,7),p));
    verify12(p^e>12 && a==c+valuation(5,p) && e>a,"cutoffs");
    for(i=0,11,if(i!=7,
      verify12(5*(e-c+valuation(binomial(12,i),p)-valuation(i-7,p))>=(i-7)*(e-a),"slope"))))
}
quadruples12()={
  my(C=[[1,1,1,1]],J=[2,5,7,10],U=[[4,3],[3,2],[2,1],[2,0],[2,1]]);
  for(i=1,5,
    my(p=prime(i),W=List(),E=U[i][1],a=U[i][2]);
    for(j=1,4,for(e=0,9,
       my(v=vector(4,h,if(h==j,e,min(e,valuation(J[j]-J[h],p)))));
       if((v[2]>=E && (v[2]-a)%5)||(v[3]>=E && (v[3]-a)%5),next);
       listput(W,vector(4,h,p^(v[h]%5)))));
    W=Set(Vec(W));
    C=concat(vector(#W,j,vector(#C,k,vector(4,h,W[j][h]*C[k][h])))));
  print("Quadruples before tests ",#C);
  C=select(v->#Set(v)==4,C);
  my(Q=[31,41,61,71,101,131,151]);
  for(i=1,#Q,
    my(q=Q[i],H=vector(q,j,lift(Mod(j-1,q)^((q-1)/5))),Z=[660,3960,3960,660],B=List());
    for(n=0,q-1,listput(B,vector(4,h,if(n==J[h],H[Z[h]%q+1],H[(n-J[h])%q+1]))));
    B=Set(Vec(B)); C=select(v->setsearch(B,vector(4,h,H[v[h]%q+1])),C);
    print("Quadruples after ",q," = ",#C));
  my(L=List());
  for(i=1,#C,my(a=C[i][2],b=C[i][3],g=gcd(a,b));
    verify12(2%g==0,"middle gcd");
    listput(L,[min(a,b)/g,max(a,b)/g,2/g]));
  Set(Vec(L))
}
solve12(k)={
  my(hh=[2,2,2,2,2],C=List(),z=if(k==5,2,6),L=List(),A=List());
  if(k==3,
  forvec(v=vector(5,i,[0,hh[i]]),listput(C,prod(i=1,5,prime(i)^v[i])));
  C=Set(Vec(C));
  for(i=1,#C,for(j=i+1,#C,
    my(a=C[i],b=C[j]);if(gcd(a,b)>1,next);
    fordiv(z,r,if(gcd(a*b,r)==1,listput(L,[a,b,r])))));
  L=Vec(L), L=quadruples12());print("k=",k," pairs before congruences: ",#L);
  my(mods=if(k==5,[],[7,9,13,19]));
  for(t=1,#mods,my(p=mods[t],S=Set(vector(p,j,lift(Mod(j,p)^k))));
    L=select(d->setsearch(Set(concat(vector(#S,i,vector(#S,j,(d[1]*S[i]-d[2]*S[j])%p)))),d[3]%p),L));
  my(Q=Set(vector(#L,i,L[i][1..2])));
  print("k=",k," pairs after congruences: ",#L," forms: ",#Q);
  for(j=1,#Q,my(a=Q[j][1],b=Q[j][2],f=a*x^k-b);
     if(k==5,print("form ",j," ",[a,b]));
     verify12(polisirreducible(f),"irreducible");
     my(T=thueinit(f,1));
     for(i=1,#L,if(L[i][1]!=a || L[i][2]!=b,next);
        my(r=L[i][3],W=thue(T,r));
        for(h=1,#W,
           my(u=W[h][1],v=W[h][2]);
           verify12(a*u^k-b*v^k==r,"Thue solution");
           if(u*v<=0,next);
           my(n=k+z/r*if(u>0,a*u^k,-b*v^k));
           if(n>=14,listput(A,n)))));
  Set(Vec(A))
}
frob12(n,k)={
  forprime(p=13,5000,my(Z=factormod(rec12(n),p,1));if(vecmax(Z[,2])>1,next);
    if(k==5,if(sum(j=1,matsize(Z)[1],Z[j,1]==5)==1,return(p)),if(Vec(Z[,1])==[3,9],return(p))));0
}
twelve()={
  slope12();
  forstep(k=3,5,2,
    my(A=solve12(k));print("Cases: ",A);
    my(B=vector(#A,i,frob12(A[i],k)));print("Primes: ",B);verify12(vecmin(B)>0,"Frobenius witness"));
  print("All degree-12 checks passed.")
}
iferr(twelve(),err,print(err);quit(1));
