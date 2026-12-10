verify(c,title)={if(!c,error("Check failed: ",title))}
rec(n,r)=sum(j=0,r,binomial(n,j)*x^(r-j));

/* For an odd prime p, n-j and n-(r-j) are pth powers up to
   coefficients in C. Sort the coefficients after removing the gcd. */
forms(C,r,j)={
  my(L=List(),d=r-2*j);
  for(i=1,#C,for(k=1,#C,
    my(a=C[i],b=C[k],h=gcd(a,b));
    if(a>=b||d%h,next);
    listput(L,[a/h,b/h,d/h])));
  Set(Vec(L))
}
thueindices(R,p,r,j)={
  my(Q=Set(vector(#R,i,R[i][1..2])),S=List(),d=r-2*j);
  print("Forms = ",#Q,", targets = ",#R);
  for(z=1,#Q,
    my(a=Q[z][1],b=Q[z][2],f=a*x^p-b);
    verify(polisirreducible(f),"irreducible Thue form");
    my(T=thueinit(f,1));
    for(i=1,#R,
      if(R[i][1]!=a||R[i][2]!=b,next);
      my(t=R[i][3],W=thue(T,t));
      for(k=1,#W,
        my(u=W[k][1],v=W[k][2]);
        verify(a*u^p-b*v^p==t,"Thue solution");
        if(u*v<=0,next);
        my(n=j+if(u>0,d/t*a*u^p,-d/t*b*v^p));
        if(n>=r+2,listput(S,n)))));
  S=Set(Vec(S));print("Indices = ",S);S
}
witness(n,r,t)={
  my(f=rec(n,r));
  forprime(p=2,2000,
    my(V=factormod(f,p,1));
    if(vecmax(V[,2])>1,next);
    if(sum(i=1,matsize(V)[1],V[i,1]==t)!=1,next);
    if(sum(i=1,matsize(V)[1],gcd(V[i,1],t)>1)==1,return(p)));
  error("Missing cycle witness at ",[n,r,t])
}

cycle11()={
 my(C=vector(243,i,my(v=digits(i+242,3)[2..6]);prod(j=1,5,prime(j)^v[j])));
 verify(#Set(C)==243,"coefficient list");
 my(R=forms(C,11,3),S=thueindices(R,3,11,3),L=vector(#S,i,witness(S[i],11,3)));
 print("Primes = ",L);
 print("Count and largest prime ",[#S,vecmax(L)]);
 print("Degree 11 cycle check passed.")
}
iferr(cycle11(),err,print(err);quit(1));
