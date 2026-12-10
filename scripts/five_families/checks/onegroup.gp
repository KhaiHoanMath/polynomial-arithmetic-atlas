verify(c,msg)={if(!c,error(msg))}
f(m,e)=sum(i=0,m,(-1)^i*binomial(m+i+e,2*i+e)^2*(2*i+e)!*x^i);
check(m,e)={
 my(P=f(m,e),Q=subst(P,x,x^2),a=0,b=0,c=0,A=0);
 forprime(p=2*m+e+1,3000,
   my(R=factormod(P,p,1));if(vecmax(R[,2])>1,next);
   my(d=Vec(R[,1]),D=Set(d));
   if(!a && setsearch(D,m-1),a=p);
   if(!b && select(t->t%2==0,d)==[2],b=p);
   if(!A && #select(t->2*t>m && t<=m-3 && isprime(t),d)>0,A=p);
   if(!c,
      my(V=factormod(Q,p,1),M=lcm(d));verify(vecmax(V[,2])==1,"pullback");
      my(T=sum(i=1,matsize(V)[1],if(M%V[i,1],V[i,1],0)));
      if(T>0 && T<2*m,c=p));
   if(c && (A || (a && b)),return([a,b,c,A])));
 error("no witness: ",[m,e,a,b,c,A])
}
onegroups()={
 my(M=0);
 for(e=0,1,for(m=2,156,
    my(V=check(m,e));print(m," ",e," ",V);M=max(M,vecmax(V))));
 print("Order one checks passed, largest prime ",M)
}
iferr(onegroups(),err,print(err);quit(1));
