/* Sextic binomial sections over Q. Standalone PARI/GP certificate.
   Run with gp -f -q -s 100000000 sextic.gp < /dev/null
   Tested with PARI/GP 2.17.2. No precomputed databases are needed.
   Results are valid only after every assertion and the final message. */

/* Matchings, pentads and integral resolvent checks. */
verify(c,title) = { if(!c,error("Check failed: ",title)) }
rec(n) = sum(j=0,6,binomial(n,j)*x^(6-j));
syns() = {
  my(L=List());
  forperm(6,r,
    if(r[1]==1 && r[3]<r[4] && r[5]<r[6] && r[3]<r[5],
      listput(L,vector(3,i,10*r[2*i-1]+r[2*i]))));
  verify(#L==15,"matchings"); Vec(L)
}
pens(S) = {
  my(L=List());
  forsubset([15,5],r,if(#Set(concat(vector(5,j,S[r[j]])))==15,listput(L,r)));
  verify(#L==6,"pentads"); Vec(L)
}
rval(S,T,X) = {
  my(H=vector(15,i,prod(j=1,3,my(d=S[i][j]);(X[d\10]-X[d%10])^2)));
  prod(i=1,6,y-sum(j=1,5,H[T[i][j]]))
}
ff(m,r) = (m-4)*(m-1)^2*r^6-15*m*(m-4)*(m-1)*r^4+15/2*m*(m-4)*(m-1)*r^3+225/4*m^2*(m-4)*r^2-135/4*m^2*(m-6)*r-675/16*m^3;
res(n) = {
  my(m=(n-3)^2,d=(m-9)*(m-4)*(m-1));
  (d/180)^6*ff(m,10+180*y/d)/((m-4)*(m-1)^2)
}
rscheck(n,S,T) = {
  my(f=rec(n),R=res(n),A=1+vecmax(abs(Vec(f))),H=(1+5*(2*A)^6)^6,p=0);
  verify(denominator(R)==1 && vecmax(abs(Vec(R)))<=H,"candidate bound");
  forprime(q=7,200000,if(#polrootsmod(f,q)==6,p=q;break));
  verify(p>0,"split prime");
  my(k=1+logint(2*H,p),M=p^k,W=polrootspadic(f,p,k),X=vector(6,i,Mod(lift(W[i]),M)));
  verify(#Set(vector(6,i,lift(X[i])%p))==6,"distinct roots");
  for(i=1,6,verify(subst(f,x,X[i])==0,"lift"));
  verify(rval(S,T,X)==R*Mod(1,M),"pentad identity"); p
}
matchproof() = {
  my(S=syns(),T=pens(S));
  print("Resolvent checks, primes = ",vector(19,i,rscheck(i+6,S,T)));
  verify(subst(res(8),y,-336)==0 && subst(res(10),y,-6480)==0,"two roots");
  verify(subst(deriv(res(8),y),y,-336)!=0 && subst(deriv(res(10),y),y,-6480)!=0,"simple roots")
}

/* Map to the genus-two curve. */
identities()={
  my(m='x,r='y,t=r^2*(1-1/m),u=4*t/15-1,w=((2*t-15)*r+15)/(15*u));
  my(H=5*u^2*w-4*u*w^3-5*u*w+8*w^2-5*w+1);
  verify(16*ff(m,r)*(2*t-15)*r/m^3==10125*u^2*H,"quartic substitution");
  my(F=16*ff(m,r)/m^3);
  verify(subst(F,x,r^2/(r^2-15/4))==-675*(r-2)^2*(r+2)/r,"exception u=0");
  verify(subst(F,x,r^2/(r^2-15/2))==-675*(r-4)/r,"exception u=1");
  verify((4+5*x^2)^2-20*x^4*(8/x-5+x)==g,"discriminant")
}

/* Presence of a 5-cycle, with certified quintic Thue computations. */
thueok(ab,S,p) = {
  my(t=Mod(1/ab[1],p));
  for(i=1,#S,if(setsearch(S,lift((4+ab[2]*S[i])*t)),return(1))); 0
}
fifthproof() = {
  my(C=vector(125,j,my(v=digits(j+124,5)[2..4]);2^v[1]*3^v[2]*5^v[3]),L=List());
  for(i=1,#C,for(j=1,#C,my(a=C[i],b=C[j]);if(a!=b && 4%gcd(a,b)==0,listput(L,[a,b]))));
  L=Vec(L);verify(#L==1698,"fifth-power pairs");
  forprime(p=7,61,if(p%5==1,
    my(S=Set(vector(p,i,lift(Mod(i,p)^5))));
    L=select(ab->thueok(ab,S,p),L)));
  verify(#L==978,"fifth-power congruences");
  my(F=Set(vector(#L,i,my(a=L[i][1],b=L[i][2],d=gcd(a,b));[min(a,b)/d,max(a,b)/d,4/d])));
  my(Q=Set(vector(#F,i,F[i][1..2])),A=List());
  verify(#F==489 && #Q==300,"Thue inputs");
  for(j=1,#Q,
    my(a=Q[j][1],b=Q[j][2],f=a*x^5-b);
    verify(polisirreducible(f),"irreducible Thue form");
    my(V=thueinit(f,1));
    for(i=1,#F,
      if(F[i][1]!=a || F[i][2]!=b,next);
      my(r=F[i][3],W=thue(V,r),d=4/r);
      for(k=1,#W,
        my(u=W[k][1],v=W[k][2]);
        verify(a*u^5-b*v^5==r,"Thue solution");
        if(u*v<=0,next);
        my(n=if(u>0,1+d*a*u^5,1-d*b*v^5));
        if(n>=8,listput(A,n)))));
  A=Set(Vec(A));
  print("After certified quintic Thue enumeration: ",A);
  verify(A==[9,10,11,13,17,21,25,37,41,55,65,101,325],"Thue list");
  my(P=[13,13,13,23,41,13,17,13,53,31,23,13,37]);
  for(i=1,#A,
    my(V=factormod(rec(A[i]),P[i],1));
    verify(isprime(P[i]) && V==[1,1;5,1],"Frobenius type (1,5)"))
}

/* Number field, square classes, and map to five elliptic curves. */
g=-20*x^5+125*x^4-160*x^3+40*x^2+16;
G=z^5-5*z^3+10*z-4;
B=nfinit(G);
alpha=Mod((27*z^4+18*z^3-123*z^2-82*z+242)/40,G);
Q=x^2+Mod((z^4-6*z^3+z^2+54*z-104)/40,G)*x+Mod((z^4+2*z^3-15*z^2-2*z+24)/20,G);
R=g/(-20*(x-alpha)*Q);
units=vector(7,j,Mod([(-3*z^4+17*z^2+4*z-34)/2,z-1,(z^4-5*z^2+8)/2,z^4+z^3-4*z^2-4*z+5,-z^3+2*z^2+z-3,z^3-z^2-2*z+1,-1][j],G));
sc(k)=prod(i=1,7,units[i]^bittest(k,7-i));
reps=vector(128,i,sc(i-1));
normK(t)=nfeltnorm(B,t);
integral(t)=denominator(nfalgtobasis(B,t))==1;
pr(i)={
  my(V=idealprimedec(B,if(i==4,5,2)));
  for(j=1,#V,if(nfeltval(B,units[i],V[j])==1,return(V[j])));
  error("prime not found")
}
places=vector(4,i,pr(i));
ks=[0,5,7,101,103];
ds=[0,7,2,52,49];
fibres=[[-1,1],[2,-14/9],[0,4,4/5],[-2],[6/5,-2/9]];
fieldcheck()={
  verify(polisirreducible(g) && polisirreducible(G) && poldisc(g)==2^34*5^6,"quintics");
  verify(B.disc==250000 && B.sign==[1,2],"number field");
  verify(type(R)=="t_POL" && poldegree(R)==2 && pollead(R)==1,"quadratic factor");
  verify(g==-20*(x-alpha)*Q*R && #nffactor(B,g)[,1]==3,"factorization");
  verify(vector(4,i,[places[i][3],places[i][4]])==[[2,1],[2,1],[1,1],[5,1]],"ramification");
  verify(matrix(4,7,i,j,nfeltval(B,units[j],places[i]))==matid(7)[1..4,],"valuations of generators");
  verify(vector(7,i,normK(units[i]))==[-2,-2,2,5,-1,1,-1],"norms");
  for(i=1,7,verify(integral(units[i]) && !nfeltissquare(B,sc(i)),"unit or prime generator"));
  my(L=List());
  forprime(p=2,31,my(J=idealprimedec(B,p));for(j=1,#J,if(p^J[j][4]<=31,listput(L,p^J[j][4]))));
  verify(Vec(L)==[2,2,2,5,11,13,17,19,31],"Minkowski list");
  my(H=[-z^2-z+1,-2*z^4-z^3+9*z^2+4*z-17,z^3-3*z+1,-z^2+z+1,2*z^4+2*z^3-7*z^2-5*z+13]);
  for(i=1,#H,my(w=Mod(H[i],G));verify(integral(w) && abs(normK(w))==L[i+4],"principal primes"));
  verify(vector(3,i,nfeltval(B,alpha,places[i]))==[2,2,-2],"dyadic valuations")
}
localsq(t,j)=nfislocalpower(B,places[j],t,2);
dyadic(k,t)={
  for(j=1,3,my(v=places[j]);
    if(nfeltval(B,t-alpha,v)<v[3] && !localsq(-20*(t-alpha)*reps[k+1],j),return(0)));
  1
}
reduceclasses()={
  my(C=select(k->issquare(normK(sc(k))),[0..127]),S=Set());
  verify(#C==16,"norm-square candidates");
  verify(select(k->vecmin(vector(3,j,localsq(sc(k),j))),C)==[0],"dyadic tail");
  for(h=0,127,S=setunion(S,select(k->dyadic(k,h/16),C)));
  verify(S==ks,"dyadic candidates");
  print("Classes at 2 = ",S);
  my(T=Mod(x,R),j=subst(lift(modreverse(alpha)),z,T));
  verify(subst(G,z,j)==0 && subst(lift(alpha),z,j)==T,"conjugate embedding");
  for(i=1,5,
    my(w=liftpol(subst(lift(sc(ks[i])),z,j)),d=polresultant(R,w,x));
    verify(nfeltissquare(B,d/sc(ds[i])),"norm down from quadratic factor");
    for(h=1,#fibres[i],
      my(s=fibres[i][h]);
      verify(issquare(subst(g,x,s)) && nfeltissquare(B,-20*(s-alpha)/sc(ks[i])),"known square class")))
}
tw(i)=-20*sc(ds[i]);
curve(i)={my(c=tw(i));[c*(2*alpha+polcoef(Q,1)),c^2*subst(Q,x,alpha)]}
dual(E)=[-2*E[1],E[1]^2-4*E[2]];
rhs(E,t)=t*(t^2+E[1]*t+E[2]);

/* Local descent on each isogenous pair. */
witnesses(i)={
  my(H=[
  [[[1,0,13],[1,0,41],[1,2,3]],  [[1,6,5],[1,8,19],[2,9,11]],   [[1,0,13],[2,0,5]], []],
  [[[1,0,15],[1,0,63],[1,1,3]],  [[1,6,9],[1,8,15],[1,9,11]],   [[2,0,5],[2,5,1]],  []],
  [[[1,0,57],[1,0,109],[1,3,3]], [[1,6,9],[1,8,7],[1,9,29]],    [[1,0,5],[2,0,5]],  []],
  [[[1,0,27],[1,0,79],[2,0,31]], [[1,6,13],[1,10,39],[1,11,7]], [[1,1,11],[2,3,7]], []],
  [[[1,0,57],[1,0,77],[2,0,21]], [[1,6,13],[1,10,43],[2,10,15]],[[1,1,39],[2,3,11]],[]]]);
  H[i]
}
represents(L,d,j)={for(h=1,#L,if(localsq(d*L[h],j),return(1))); 0}
adjoin(L,d,j)={if(represents(L,d,j),L,concat(L,vector(#L,h,L[h]*d)))}
rankbound(i)={
  my(E=curve(i),A=[E,dual(E)],W=witnesses(i),K=[select(k->normK(reps[k+1])>0,[0..127]),[0..127]]);
  for(s=1,2,
    my(n=abs(normK(A[s][2])));
    verify(integral(A[s][1]) && integral(A[s][2]) && n>0,"integral models");
    verify(n==2^valuation(n,2)*5^valuation(n,5),"support"));
  verify(normK(A[2][2])<0 && normK(A[1][2])>0,"real sign");
  for(j=1,4,
    my(V=vector(2,h,adjoin([1],A[h][2],j)),p=places[j][1],pi0=units[j]);
    for(k=1,#W[j],
      my(w=W[j][k],s=w[1],d=Vecrev(digits(w[3],p)),X=pi0^w[2]*sum(h=1,#d,d[h]*pi0^(h-1)));
      verify(X!=0 && rhs(A[s],X)!=0 && localsq(rhs(A[s],X),j),"local image witness");
      V[s]=adjoin(V[s],X,j));
    verify(#V[1]*#V[2]==[16,16,8,4][j],"complete local descent");
    for(s=1,2,my(L=V[s]);K[s]=select(k->represents(L,reps[k+1],j),K[s])));
  my(r=[2,2,3,2,3][i]);
  verify(#K[1]*#K[2]==2^(r+2),"upper rank");
  print("k = ",ks[i],", descent sets = ",K,", rank bound = ",r); r
}

/* Reduction at the inert prime 47 and recovery of the index. */
p0=47;
N0=229348004;
moduloK(t,m)=Mod(lift(t)*Mod(1,m),G);
ring(t)=moduloK(t,p0^2);
residue(t)=moduloK(liftall(t),p0);
coeffs(t)=vector(5,j,polcoef(lift(t),j-1))~;
col(t)=coeffs(residue(t));
inv2(t)={
  my(h=ring(liftall(1/residue(t))),w=h*(2-t*h));
  verify(t*w==1,"unit inversion"); w
}
sq2(t)={
  my(h=t^((p0^5+1)/4),s=h+(t-h^2)*inv2(2*h));
  verify(s^2==t,"lifted square root"); s
}
psiPoly(n)={
  my(u,m=n\2);
  if(mapisdefined(cache,n,&u),return(u));
  if(n%2,
    u=psiPoly(m+2)*psiPoly(m)^3-psiPoly(m-1)*psiPoly(m+1)^3,
    u=psiPoly(m)*inv2Y*(psiPoly(m+2)*psiPoly(m-1)^2-psiPoly(m-2)*psiPoly(m+1)^2));
  mapput(cache,n,u); u
}
digit(E,X,Y)={
  local(cache=Map(),inv2Y=inv2(2*Y));
  my(a=E[1],b=E[2]);
  verify(Y^2==rhs(E,X),"point for formal parameter");
  mapput(cache,0,0);mapput(cache,1,1);mapput(cache,2,2*Y);
  mapput(cache,3,3*X^4+4*a*X^3+6*b*X^2-b^2);
  mapput(cache,4,4*Y*(X^6+2*a*X^5+5*b*X^4-5*b^2*X^2-2*a*b^2*X-b^3));
  my(h=psiPoly(N0),j=psiPoly(N0+1),k=psiPoly(N0-1),l=psiPoly(N0+2),m=psiPoly(N0-2));
  my(t=-(X*h^2-j*k)*h*4*Y*inv2(k^2*l-m*j^2));
  verify(residue(t)==0,"reduction to origin");
  (lift(coeffs(t))/p0)*Mod(1,p0)
}
abscissas(i)={
  my(T=vector(#fibres[i],j,tw(i)*(fibres[i][j]-alpha)));
  if(i==4,T=concat(T,[Mod((295*z^4+90*z^3-2535*z^2+3110*z-470)/2,G)]));
  if(i==5,T=concat(T,[Mod((391*z^4-646*z^3+793*z^2-3002*z+3338)/32,G)]));
  T
}
knowndigit(E,X)={
  my(Y);
  verify(nfeltissquare(B,rhs(E,X),&Y),"exact K-point");
  Y=nfbasistoalg(B,Y);
  verify(Y^2==rhs(E,X),"exact coordinates");
  digit(apply(ring,E),ring(X),ring(Y))
}
chabauty(i,r)={
  my(E=curve(i),F=ffgen(G*Mod(1,p0)),a0=subst(lift(E[1]),z,F),b0=subst(lift(E[2]),z,F));
  verify(ellcard(ellinit([0,a0,0,b0,0]))==N0 && N0%p0!=0,"order");
  my(A=abscissas(i),L=Mat(vector(#A,j,knowndigit(E,A[j]))));
  verify(#A==r && matrank(L)==r,"independent first digits");
  my(direction=col(inv2(sq2(ring(sc(ds[i]))))));
  verify(matrank(concat(L,direction))==r+1,"infinity");
  my(t=ring(tw(i)),a=ring(alpha),H=apply(ring,E),S=List());
  for(u=0,p0-1,
    my(w=Mod(subst(g,x,u),p0));
    verify(w!=0,"unramified fibre");
    if(!issquare(w),next);
    my(X=t*(u-a),Y=sq2(rhs(H,X)),D=col(t*inv2(2*Y)),M=concat(L,D));
    my(b=digit(H,X,Y),s=matrank(M));
    if(matrank(concat(M,b))==s,
      verify(s==r+1,"transversality");
      listput(S,u)));
  my(A0=Set(vector(#fibres[i],j,lift(Mod(fibres[i][j],p0)))));
  verify(Vec(S)==A0 && #S==#fibres[i],"residue disks");
  print("k = ",ks[i],", all admissible residues = ",Vec(S))
}
finalcheck()={
  my(S=List());
  for(i=1,5,for(j=1,#fibres[i],
    my(s=fibres[i][j],b);
    if(s==0,next);
    verify(issquare(subst(g,x,s),&b),"rational square root");
    forstep(h=-1,1,2,
      my(u=(4+5*s^2+h*b)/(10*s^2));
      if(u==0 || u==1 || u==-1,next);
      my(A=16*(u/s-1)^2,D=A-15*(u+1)*(u-1)^2);
      if(A==0 || D==0,next);
      listput(S,A/D))));
  S=Set(Vec(S));
  print("Finite nonzero reconstructed m = ",S);
  verify(select(t->t>=25,S)==[25,49],"final list")
}

sexticproof()={
  matchproof();
  identities();
  fifthproof();
  fieldcheck();
  reduceclasses();
  verify(polisirreducible(G*Mod(1,p0)) && polisirreducible(g*Mod(1,p0)),"inert 47");
  for(i=1,5,chabauty(i,rankbound(i)));
  finalcheck();
  print("All sextic checks passed.")
}
iferr(sexticproof(),err,print(err);quit(1));
