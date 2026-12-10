/* Truncated binomial polynomials, degrees 7, 9 and 10.
   Run gp -f -q -s 300000000 higher.gp < /dev/null
   PARI/GP 2.17.2. Require the final success message. */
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

/* Seventh powers at degree seven. */
possible(n,p)={
  my(V=factormod(rec(n,7),p,1),U=1);
  for(j=1,matsize(V)[1],U*=(1+x^V[j,1])^V[j,2]);
  select(k->polcoef(U,k)!=0,[1,2,3])
}
smallslopes(a,b)={
  my(D=[1,2,3],e=valuation(a*b,2),h=valuation(a*b,3),j=valuation(a*b,5));
  if(e==5||h==3||h==5,D=setintersect(D,[1,3]));
  if(e==6||h==2||h==6,D=setintersect(D,[1]));
  if(j==2||j==3,D=setintersect(D,[2]));
  D
}
atseven(a,b,t,D)={
  my(U=[]);
  for(u=0,6,for(v=0,6,
    if((a*u^7-b*v^7-t)%49,next);
    if(t==7,
      U=setunion(U,possible((a*u^7)%49,7));next);
    my(m=(a*u^7)%49);
    if(m%7==0,if((a^7-a)%49,next),
      if(m%7==1,if((b^7-b)%49,next),
        if(subst(rec(7*m,7),x,-m)%49,next)));
    U=D));
  setintersect(U,D)
}
atq(L,q)={
  my(V=vector(q,j,possible(j-1,q)),W=Set(vector(q,j,lift(Mod(j,q)^7))),S=List());
  for(i=1,#L,
    my(a=L[i][1],b=L[i][2],t=L[i][3],D=L[i][4],U=[]);
    my(A=Mod(a/t,q),B=Mod(b/t,q));
    for(h=1,#W,
      my(m=A*W[h]);
      if(!setsearch(W,lift((m-1)/B)),next);
      if(m==0 && !setsearch(W,lift(A)),next);
      if(m==1 && !setsearch(W,lift(B)),next);
      U=setunion(U,V[lift(7*m)+1]));
    U=setintersect(U,D);
    if(#U,listput(S,[a,b,t,U])));
  Vec(S)
}
septicsieve()={
  my(C=vector(196,i,my(v=digits(i+342,7)[2..4]);2^v[3]*3^v[2]*5^v[1]));
  verify(#Set(C)==196,"septic coefficient list");
  my(L=List());
  for(i=1,#C,for(j=1,#C,
    my(a=C[i],b=C[j]);if(a>=b||gcd(a,b)!=1,next);
    forstep(t=1,7,6,
      my(D=atseven(a,b,t,smallslopes(a,b)));
      if(#D,listput(L,[a,b,t,D])))));
  L=Vec(L);print("After small slopes and 7 = ",#L);
  forprime(q=29,239,if(q%7==1,L=atq(L,q);print("After ",q," = ",#L)));
  verify(#L==18,"local tests for septics");
  print("Surviving triples with possible degrees = ",L);
  my(S=thueindices(vector(#L,i,L[i][1..3]),7,7,0));
  verify(S==[12,15],"septic exceptions");
  verify(polisirreducible(rec(12,7)*Mod(1,109)) && polisirreducible(rec(15,7)*Mod(1,31)),"septic witnesses")
}

/* Other cycle witnesses. Equal coefficients give no positive solutions,
   since 7 is the only positive gap <=9 between two positive cubes. */
cubeClasses=vector(81,i,my(v=digits(i+80,3)[2..5]);2^v[1]*3^v[2]*5^v[3]*7^v[4]);
fifthClasses=vector(60,i,my(v=i-1);2^(v%5)*3^((v\5)%3)*5^((v\15)%2)*7^(v\30));
testrow(r,j,p,t,h)={
  print("d = ",r,", j = ",j,", exponent = ",p,", cycle = ",t);
  my(R=forms(if(p==3,cubeClasses,fifthClasses),r,j),S=thueindices(R,p,r,j));
  verify(#S==h,"row length");
  my(L=vector(#S,i,witness(S[i],r,t)));
  print("Witness primes = ",L)
}

/* The square discriminant test in degree nine. */
validtriple(t,m)={
  my(v=vector(3,j,Set(vector(m,i,((t[j]*i^2-(j-1))%m)))));
  #setintersect(v[1],setintersect(v[2],v[3]))>0
}
canadd(w,c)={
  for(i=1,#w,if((#w+1-i)%gcd(w[i],c),return(0)));1
}
squareproof()={
  my(A=divisors(210),T=List());
  for(i=1,#A,for(j=1,#A,for(k=1,#A,
    my(w=[A[i],A[j],A[k]]);
    if(#Set(w)==3 && gcd(w[1],w[2])==1 && gcd(w[2],w[3])==1 && 2%gcd(w[1],w[3])==0,listput(T,w)))));
  T=Vec(T);verify(#T==266,"candidate triples");
  my(M=[64,9,25]);
  for(i=1,3,my(m=M[i]);T=select(w->validtriple(w,m),T);
    verify(#T==[50,29,23][i],"local triples"));
  my(W=T);
  for(h=4,8,
    my(L=List());
    for(i=1,#W,for(j=1,#T,
      my(w=W[i],t=T[j]);
      if(w[h-2..h-1]==t[1..2] && canadd(w,t[3]),listput(L,concat(w,t[3])))));
    W=Vec(L);
    verify(#W==25-h,"candidate strings"));
  W=select(w->issquare(70*prod(i=1,8,w[i])),W);
  verify(Set(W)==Set([[1,2,3,1,5,6,7,2],[2,3,1,5,6,7,2,1]]),"square patterns");
  print("Patterns = ",W)
}
higherproof()={
  squareproof();
  septicsieve();
  testrow(7,3,3,3,20);
  testrow(9,0,3,9,37);
  testrow(9,4,5,5,9);
  testrow(10,1,3,9,38);
  testrow(10,3,3,3,31);
  print("All checks passed for degrees 7, 9, 10.")
}
iferr(higherproof(),err,print(err);quit(1));
