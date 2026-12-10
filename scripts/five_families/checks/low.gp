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

runlow()={
 for(d=4,5,my(j=d-3,C=vector(3^(d-2),i,my(v=digits(i+3^(d-2)-1,3)[2..d-1]);prod(k=1,d-2,prime(k)^v[k])));
  my(R=forms(C,d,j),S=thueindices(R,3,d,j));
  print("d = ",d);
  for(i=1,#S,my(n=S[i]);if(n==7&&d==4,next);print([n,witness(n,d,3)])));
 forprime(p=2,250,my(U=factormod(rec(7,4),p,1));if(vecmax(U[,2])==1 && Vec(U[,1])==[1,1,2],print("transposition at ",p);break));
 my(T=thueinit(x^4-18*x^2+9,1));
 fordiv(12,h,if(h%2==0,forstep(s=-1,1,2,my(U=thue(T,s*h^2/2));
    for(i=1,#U,my(a=U[i][1],b=U[i][2]);
     if(gcd(a,b)==1 && (a^2+3*b^2)%h==0 && (2*a^2-6*b^2)%h==0 && (4*a*b)%h==0,
        print([h,s,abs(2*a^2-6*b^2)/h,(a^2+3*b^2)/h,abs(4*a*b)/h]))))));
 print("Small degrees passed.")
}
abc()={
  my(Y=-x^2-4*x+2,V=x^2-2*x-2,Z=x^2+2,f=2*V^2-Y^2,T=thueinit(f,1));
  print("second form ",f);
  fordiv(12,h,my(W=thue(T,h^2));
      for(i=1,#W,my(a=W[i][1],b=W[i][2],u=a^2-2*a*b-2*b^2,v=-a^2-4*a*b+2*b^2,w=a^2+2*b^2);
      if(gcd(a,b)==1 && gcd([u,v,w])==h,print([abs(u)/h,abs(v)/h,abs(w)/h]))));
}
iferr(runlow();abc();print("Low degree checks complete."),err,print(err);quit(1));
