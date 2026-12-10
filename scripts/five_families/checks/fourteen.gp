/* Degree 14. PARI/GP 2.17.2.
   gp -f -q -s 300000000 fourteen.gp < /dev/null */
check14(c,s)={if(!c,error(s))}
rec14(n)=sum(i=0,14,binomial(n,i)*x^(14-i));
edge14(j,p,E,a)={
  my(c=valuation(binomial(14,j),p),r=14-j);
  check14(p^E>14 && E>a && a==c+valuation(r,p),"slope parameters");
  for(i=0,13,if(i!=j,
    check14(r*(E-c+valuation(binomial(14,i),p)-valuation(i-j,p))>=(i-j)*(E-a),"slope condition")))
}
slopes14()={
  my(U=[[8,1],[7,0],[4,0],[2,1],[5,0],[14,0]],V=[[4,3],[8,1],[4,0],[2,1],[2,1],[2,1]]);
  for(i=1,6,
    edge14(0,prime(i),U[i][1],U[i][2]);
    edge14(7,prime(i),V[i][1],V[i][2]));
  forprime(p=7,13,edge14(5,p,2,1);edge14(9,p,2,1))
}
addprime14(p,u,v)={
  my(R=List([[1,1,1]]));
  for(i=1,u,listput(R,[p^i,1,1]);listput(R,[1,1,p^i]));
  for(i=1,v,listput(R,[1,p^i,1]));
  Vec(R)
}
triples14()={
  my(L=List(),P=[3,5,11],U=[6,3,4],V=[6,3,1]);
  for(i=0,3,listput(L,[1,2^i,1]));
  for(i=0,6,listput(L,[2,1,2^i]);if(i!=1,listput(L,[2^i,1,2])));
  L=Vec(L);
  for(j=1,3,
    my(W=addprime14(P[j],U[j],V[j]));
    L=concat(vector(#L,k,vector(#W,m,vector(3,h,L[k][h]*W[m][h])))));
  L
}
mask14(n,q)={
  my(M=factormod(rec14(n),q,1),U=prod(i=1,matsize(M)[1],(1+x^M[i,1])^M[i,2]));
  sum(i=1,3,2^(i-1)*(polcoef(U,2*i)!=0))
}
sieve14(L,q)={
  my(T=vector(q,i,lift(Mod(i-1,q)^((q-1)/7))),R=Set(T),I=vector(q,i,setsearch(R,T[i])-1));
  my(H=vector(343),C=List());
  for(n=0,q-1,
    my(k=1+sum(j=0,2,7^j*(I[(if(n==7*j,if(j==1,7*binomial(14,7),14),n-7*j))%q+1]-1)));
    H[k]=bitor(H[k],mask14(n,q)));
  if(q==29,
    my(W=addprime14(13,6,1),count=0);
    for(i=1,#L,for(j=1,#W,
      my(a=L[i][1]*W[j][1],b=L[i][2]*W[j][2],c=L[i][3]*W[j][3]);
      if(a>=c,next);
      forstep(d=1,7,6,
        count++;
        my(u=H[I[(d*a)%q+1]+7*(I[(d*b)%q+1]-1)+49*(I[(d*c)%q+1]-1)]);
        if(u,listput(C,[a,b,c,d,u])))));
    print("Starting triples ",count);check14(count==451640,"starting count"),
    for(i=1,#L,
      my(a=L[i][1],b=L[i][2],c=L[i][3],d=L[i][4]);
      my(u=bitand(L[i][5],H[I[(d*a)%q+1]+7*(I[(d*b)%q+1]-1)+49*(I[(d*c)%q+1]-1)]));
      if(u,listput(C,[a,b,c,d,u]))));
  Vec(C)
}
irreducible14()={
  slopes14();
  my(L=triples14(),cc=[29959,2494,341,75,22,13,8,7],k=0);
  forprime(q=29,239,if(q%7==1,
    L=sieve14(L,q);print("At ",q," ",#L);k++;check14(#L==cc[k],"local count")));
  L=Set(L);print("Surviving triples and masks ",L);
  check14(#L==7,"number of pairs");
  for(i=1,#L,
    my(a=L[i][1],b=L[i][2],c=L[i][3],d=L[i][4],f=a*x^7-c,g=content(f));
    check14(d==1 && ((a+c==14 && b==7-a) || [a,b,c]==[1,8,15]),"small forms");
    check14(polisirreducible(f/g) && 14%g==0,"septic");
    my(Z=thue(thueinit(f/g,1),14/g));
    print([a,c,Z]);
    check14(Z==if(a+c==14,[[1,-1]],[[-1,-1]]),"septic solutions"));
  print("Degree 14 irreducibility check passed.")
}
iferr(irreducible14(),err,print(err);quit(1));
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

cycle14()={
 my(C=List());
 forvec(v=[[0,2],[0,2],[0,2],[0,1],[0,1],[0,1]],listput(C,prod(i=1,6,prime(i)^v[i])));
 C=Set(Vec(C));
 verify(#C==216,"coefficient list");
 my(R=forms(C,14,5));
 print("Before sieve ",#R);
 forprime(q0=5,43,if(q0%3==1 || q0==5,my(q=if(q0==5,9,q0),V=Set(vector(q,j,(j^3)%q))); R=select(v->setsearch(Set(concat(vector(#V,i,vector(#V,j,(V[i]*v[1]-V[j]*v[2])%q)))),v[3]%q),R)));
 my(S=thueindices(R,3,14,5),L=vector(#S,i,witness(S[i],14,9)));
 print("Primes = ",L);
 print("Count and largest prime ",[#S,vecmax(L)]);verify(#S==72 && vecmax(L)==617,"witness bounds");
 print("Degree 14 cycle check passed.")
}
iferr(cycle14(),err,print(err);quit(1));
