/* Optional independent checks of the square-class and elliptic computations.
   Run in the directory containing sextic.gp, with
   gp -f -q -s 100000000 sextic_crosscheck.gp < /dev/null
   The main program runs first. This file then replaces two routines.

   For v(t) even strip off the even power of the uniformizer. At a dyadic
   place (residue field F_2), it is enough to test the odd units modulo
   pi^(e+1), squaring them modulo pi^(2e+1). A change modulo pi^(e+1)
   leaves the square unchanged modulo pi^(2e+1), and Hensel lifts a root.
   At the remaining place the residue field is F_5.

   For the first formal digit compute R = [h-1]P, where h is the order
   of the reduction of P. R and P reduce to opposites, with 2Y a unit.
   The reciprocal slope (X(P)-X(R))/(Y(P)-Y(R)) is congruent to
   tau([h]P) modulo p^2 by the chord law. Multiply by N/h for tau([N]P).
   The large prime factor of h in one case per curve checks the group
   order by Hasse's bound, independently of ellcard.
*/
read("sextic.gp");
previous_digit=digit;
localsq(t,j)={
  my(PP=places[j],pi0=units[j],e=PP[3],p=PP[1],h=nfeltval(B,t,PP),X,b0);
  if(t==0,return(1));
  if(h%2,return(0));
  X=t/pi0^h;
  if(p==5,return(nfeltval(B,X-1,PP)>0 || nfeltval(B,X+1,PP)>0));
  for(k=0,2^e-1,b0=1+sum(j=1,e,bittest(k,j-1)*pi0^j);if(nfeltval(B,X-b0^2,PP)>=2*e+1,return(1))); 0
}
ringpoint(X)=subst(lift(residue(X)),z,ffgen(G*Mod(1,p0)));
plus(F,U,V)={
  my(X=U[1],Y=U[2],a=F[1],b=F[2],m,W);
  m=if(U==V,(3*X^2+2*a*X+b)*inv2(2*Y),(V[2]-Y)*inv2(V[1]-X));
  W=m^2-X-V[1]-a;
  [W,-Y-m*(W-X)]
}
digit(E,X,Y)={
  my(E0=ellinit([0,ringpoint(E[1]),0,ringpoint(E[2]),0]),P=[ringpoint(X),ringpoint(Y)],order0=ellorder(E0,P,N0));
  verify(order0>1 && ellmul(E0,P,order0)==[0],"finite order check");
  if(order0>4,verify(order0%57337001==0 && ellmul(E0,P,order0/57337001)!=[0],"large order witness");large=1);
  my(U=[X,Y],V=U,b=binary(order0-1));
  for(j=2,#b,V=plus(E,V,V);if(b[j],V=plus(E,V,U)));
  verify(residue(V[1]-X)==0 && residue(V[2]+Y)==0,"negative point");
  my(s=(X-V[1])*inv2(Y-V[2])*(N0/order0),d0=(lift(coeffs(s))/p0)*Mod(1,p0));
  verify(d0==previous_digit(E,X,Y),"digit via group addition");d0
}
crosscheck()={
  fieldcheck(); reduceclasses();
  verify(isprime(57337001) && N0==4*57337001,"large prime");
  verify((N0-1-p0^5)^2<=4*p0^5 && 57337001^2>16*p0^5,"Hasse interval");
  for(i=1,5,large=0;chabauty(i,rankbound(i));verify(large,"large order point"));
  print("Alternative local-square tests and elliptic digits agree.")
}
iferr(crosscheck(),err,print(err);quit(1));
