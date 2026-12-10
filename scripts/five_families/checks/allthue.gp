A=[[3, 8, 11], [2, 9, 11], [16, 27, 11], [1, 13122, 11], [1, 12, 11], [1, 3359232, 11], [5, 16, 11], [5, 6561, 11], [500, 19683, 11], [40000, 59049, 11], [5, 6, 11], [25, 36, 11], [3125, 5038848, 11], [1, 10, 11], [162, 1953125, 11], [972, 78125, 11], [24, 1953125, 11], [27, 1562500, 1], [729, 10000, 11], [81, 2000000, 1], [19683, 400000, 11], [81, 4000000, 11], [243, 320000, 11], [27, 400000000, 11], [4, 15, 11], [4, 64072265625, 11], [8, 115330078125, 11], [32, 52734375, 11], [64, 1476225, 11], [128, 4100625, 11], [1, 1845281250, 11], [1, 45000, 11], [1, 1080, 1], [1, 10800, 11], [1, 3240000, 11], [1, 182250000000, 11], [1, 196830000000000, 11], [21, 32, 11], [70, 81, 11], [350, 729, 11], [14000, 19683, 11], [4375, 17496, 11], [109375, 30233088, 11], [28, 78125, 11], [63, 6250, 11], [189, 31250, 11], [1701, 156250, 11], [15309, 1250000000, 11], [147, 8000000, 11], [7, 29296875, 11], [14, 2278125, 11], [14, 4613203125, 11], [56, 2373046875, 11], [1792, 18984375, 11], [3584, 30375, 11], [3584, 759375, 11], [7168, 6328125, 11], [7, 136687500, 11], [7, 54000, 11], [7, 75582720, 11], [7, 16796160, 11], [4, 7, 11], [6075, 7168, 11], [80, 137781, 11], [625, 4536, 1], [625, 653184, 11], [78125, 5878656, 11], [5, 164602368, 11], [25, 5225472, 11], [9765625, 47029248, 11], [27, 13671875, 11], [108, 546875, 11], [48, 175, 11], [11664, 13671875, 11], [384, 4375, 11], [19683, 437500, 11], [27, 7000, 11], [27, 560, 11], [2187, 28000, 11], [3, 7000000000, 1], [729, 1400000000, 11], [1, 1640625, 11], [2, 448505859375, 11], [2, 32292421875, 11], [512, 269103515625, 11], [1024, 76545, 11], [1, 1476562500, 11], [1, 287043750000, 11], [1, 1913625000000, 11]];
/* PARI/GP 2.17.2, run with gp -f -q -s 500000000 allthue.gp
   Unit candidates from bnfinit are tested directly. No requirement
   that the class group or a fundamental system be certified.
   Columns in the power basis of F_q[x]/(g) represent local digits.
   Set regenerate11=1 to regenerate the candidates instead of reading
   the cached polynomial expressions in units11.gp. */
regenerate11=0;
if(!regenerate11,read("units11.gp"));
verify11(c,msg)={if(!c,error("Check failed: ",msg))}
v11(x0,q)=vector(11,j,polcoef(x0,j-1)*Mod(1,q))~;
lf11(x0,g,q)={
  my(u=Mod(x0*Mod(1,q^2),g),v=liftall(u^(q^11-1)-1));
  verify11(denominator(v/q)==1,"Fermat quotient");
  v11(v/q,q)
}
res11(g,D,M,U,q,wanted)={
  if(M%q==0 || !polisirreducible(g*Mod(1,q)),return(0));
  my(V=Mat(vector(5,j,lf11(U[j],g,q))));
  if(matrank(V)!=5,return(0));
  my(H=concat(V,v11(1,q)),L=List());
  verify11(matrank(H)==6,"rational direction");
  /* k=q denotes infinity. The chart derivative there is -x. */
  for(k=0,q,
    my(n=if(k==q,1,k^11-D),r=Mod(M/n,q));
    if(r^((q-1)/11)!=1,next);
    my(z0=if(k==q,1,k-x),d=if(k==q,-x,liftall(1/Mod(z0*Mod(1,q),g))));
    my(W=concat(H,v11(d,q)),l=lf11(z0,g,q),s=matrank(W));
    if(matrank(concat(W,l))==s,
       if(s!=7,return(0));
       listput(L,k)));
  my(target=if(wanted==[],[],if(wanted==[oo],[q],[wanted[1]%q])));
  if(Vec(L)!=target,return(0));1
}
proof11(i)={
  my(a=A[i][1],b=A[i][2],t=A[i][3]);
  print("Starting ",[i,a,b,t]);
  my(P=factor(a)[,1],L=prod(j=1,#P,P[j]),c=L^11/a,D=b*c,g=x^11-D,M=c*t);
  verify11(denominator(c)==1 && polisirreducible(g),"monic model");
  P=factor(M)[,1];
  for(j=1,#P,
    my(p=P[j]);
    verify11(valuation(D,p)%11 || (p==11 && valuation(D^11-D,p)==1),"total ramification"));
  my(U=if(regenerate11,lift(bnfinit(g,1).fu),CACHED11[i]));
  for(j=1,5,
    my(R=charpoly(Mod(U[j],g)));
    verify11(denominator(R)==1&&abs(polcoef(R,0))==1,"integral unit"));
  my(S=if(a+b==t,[1,-1],if(b-a==t,[-1,-1],if(a==t,[1,0],[]))),T=[]);
  if(#S,
    verify11(a*S[1]^11-b*S[2]^11==t,"explicit solution");
    T=[if(S[2],L*S[1]/S[2],oo)]);
  forprime(q=23,89,if(q%11==1&&res11(g,D,M,U,q,T),print("Passed ",[i,q,S]);return([q,S])));
  error("missing obstruction")
}
allthue11()={
  verify11(#Set(A)==89 && #A==89,"list length");
  setrand(1);
  my(D=vector(#A,i,proof11(i)),J=List(),L=[47,47,79,43,43,127]);
  for(i=1,#D,
    my(S=D[i][2]);
    if(#S && S[1]*S[2]>0,
      my(n=11/A[i][3]*if(S[1]>0,A[i][1]*S[1]^11,-A[i][2]*S[2]^11));
      if(n>=13,listput(J,n))));
  J=Set(Vec(J));
  print("Inert primes ",Set(vector(#D,i,D[i][1])));
  print("Solutions ",sum(i=1,#D,#D[i][2]>0));
  print("Admissible indices ",J);
  verify11(sum(i=1,#D,#D[i][2]>0)==13,"solution count");
  verify11(J==[15,16,27,32,36,81],"indices");
  for(i=1,#J,
    my(f=sum(j=0,11,binomial(J[i],j)*x^(11-j)));
    verify11(polisirreducible(f*Mod(1,L[i])),"irreducible reduction"));
  print("Witness primes ",L);
  print("All 89 degree-eleven unit tests passed.");
  D
}
iferr(WIT11=allthue11(),why,print(why);quit(1));
