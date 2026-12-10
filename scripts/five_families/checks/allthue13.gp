A=[[1, 12, 13], [1, 14, 13], [1, 330, 13], [1, 3645, 13], [1, 9311791104, 13], [2, 11, 13], [2, 62004635, 13], [3, 10, 13], [4, 9, 13], [5, 8, 13], [5, 756, 13], [5, 11757312, 13], [6, 7, 13], [7, 8, 1], [7, 5111040, 13], [8, 24057, 13], [11, 24, 13], [11, 160, 13], [11, 3240, 13], [11, 15000, 13], [11, 466560, 13], [11, 3732480, 13], [11, 4408992, 13], [11, 88179840, 13], [11, 317447424, 13], [11, 25395793920, 13], [14, 27, 13], [22, 35, 13], [22, 1701, 13], [55, 419904, 13], [75, 88, 13], [256, 649539, 13], [320, 8019, 1], [385, 22674816, 13], [539, 1280, 13], [625, 54432, 13], [1280, 131769, 13], [2187, 394240, 13], [2560, 168399, 13], [3645, 11264, 13]];
/* PARI/GP 2.17.2, run with gp -f -q -s 500000000 allthue13.gp
   Unit candidates from bnfinit are tested directly. No requirement
   that the class group or a fundamental system be certified.
   Columns in the power basis of F_q[x]/(g) represent local digits.
   Set regenerate13=1 to regenerate the candidates instead of reading
   the cached polynomial expressions in units13.gp. Regeneration
   may require gp -f -q -s 1900000000 allthue13.gp. */
/* The six triples below are handled separately by brandt.py.
   Indexation in units13.gp refers to the complete list A. */
FREY13=[[7, 5111040, 13], [11, 88179840, 13], [11, 25395793920, 13], [385, 22674816, 13], [2187, 394240, 13], [2560, 168399, 13]];
regenerate13=0;
if(!regenerate13,read("units13.gp"));
verify13(c,msg)={if(!c,error("Check failed: ",msg))}
v13(x0,q)=vector(13,j,polcoef(x0,j-1)*Mod(1,q))~;
lf13(x0,g,q)={
  my(u=Mod(x0*Mod(1,q^2),g),v=liftall(u^(q^13-1)-1));
  verify13(denominator(v/q)==1,"Fermat quotient");
  v13(v/q,q)
}
res13(g,D,M,U,q,wanted)={
  if(M%q==0 || !polisirreducible(g*Mod(1,q)),return(0));
  my(V=Mat(vector(6,j,lf13(U[j],g,q))));
  if(matrank(V)!=6,return(0));
  my(H=concat(V,v13(1,q)),L=List());
  verify13(matrank(H)==7,"rational direction");
  /* k=q denotes infinity. The chart derivative there is -x. */
  for(k=0,q,
    my(n=if(k==q,1,k^13-D),r=Mod(M/n,q));
    if(r^((q-1)/13)!=1,next);
    my(z0=if(k==q,1,k-x),d=if(k==q,-x,liftall(1/Mod(z0*Mod(1,q),g))));
    my(W=concat(H,v13(d,q)),l=lf13(z0,g,q),s=matrank(W));
    if(matrank(concat(W,l))==s,
       if(s!=8,return(0));
       listput(L,k)));
  my(target=if(wanted==[],[],if(wanted==[oo],[q],[wanted[1]%q])));
  if(Vec(L)!=target,return(0));1
}
proof13(i)={
  my(a=A[i][1],b=A[i][2],t=A[i][3]);
  print("Starting ",[i,a,b,t]);
  my(P=factor(a)[,1],L=prod(j=1,#P,P[j]),c=L^13/a,D=b*c,g=x^13-D,M=c*t);
  verify13(denominator(c)==1 && polisirreducible(g),"monic model");
  P=factor(M)[,1];
  for(j=1,#P,
    my(p=P[j]);
    verify13(valuation(D,p)%13 || (p==13 && valuation(D^13-D,p)==1),"total ramification"));
  my(U=if(regenerate13,lift(bnfinit(g,1).fu),CACHED13[i]));
  for(j=1,6,
    my(R=charpoly(Mod(U[j],g)));
    verify13(denominator(R)==1&&abs(polcoef(R,0))==1,"integral unit"));
  my(S=if(a+b==t,[1,-1],if(b-a==t,[-1,-1],if(a==t,[1,0],[]))),T=[]);
  if(#S,
    verify13(a*S[1]^13-b*S[2]^13==t,"explicit solution");
    T=[if(S[2],L*S[1]/S[2],oo)]);
  forprime(q=53,5000,if(q%13==1&&res13(g,D,M,U,q,T),print("Passed ",[i,q,S]);return([q,S])));
  error("missing obstruction")
}
allthue13()={
  verify13(#Set(A)==40 && #A==40,"list length");
  verify13(Set(FREY13)==FREY13 && #FREY13==6 && #setminus(FREY13,Set(A))==0,"modular subset");
  setrand(1);
  my(D=vector(#A,i,if(setsearch(FREY13,A[i]),[0,[]],proof13(i))),J=List(),L=[59,11,47,181,167]);
  for(i=1,#D,
    my(S=D[i][2]);
    if(#S && S[1]*S[2]>0,
      my(n=13/A[i][3]*if(S[1]>0,A[i][1]*S[1]^13,-A[i][2]*S[2]^13));
      if(n>=15,listput(J,n))));
  J=Set(Vec(J));
  print("Inert primes ",setminus(Set(vector(#D,i,D[i][1])),[0]));
  print("Solutions ",sum(i=1,#D,#D[i][2]>0));
  print("Admissible indices ",J);
  verify13(sum(i=1,#D,#D[i][2]>0)==12,"solution count");
  verify13(J==[24,27,35,88,104],"indices");
  for(i=1,#J,
    my(f=sum(j=0,13,binomial(J[i],j)*x^(13-j)));
    verify13(polisirreducible(f*Mod(1,L[i])),"irreducible reduction"));
  print("Witness primes ",L);
  print("All 34 degree-thirteen unit tests passed.");
  print("Also run brandt.py for ",FREY13);
  D
}
iferr(WIT13=allthue13(),why,print(why);quit(1));
