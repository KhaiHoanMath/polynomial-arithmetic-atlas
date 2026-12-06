\\ PARI/GP 2.17.2. Certified unit lattices for all three splitting fields.
{
for(i=1,3,
  my(f=[x^3-x-1,x^3-x^2-1,x^3-x^2-x-1][i]);
  my(s=subst(nfsplitting(f),x,y),B=bnfinit(s,1),R=nfroots(B,f));
  if(!bnfcertify(B) || B.tu[1]!=2 || #B.fu!=2,error("unit certificate"));
  my(U=matrix(2,3,j,k,bnfisunit(B,R[k])[j]),ind=abs(matdet(U[,1..2])));
  if(ind!=[1,1,3][i] || U[,1]+U[,2]+U[,3]!=[0,0]~,error("root units"));
  for(k=1,3,if(gcd(Vec(U[,k]))!=1,error("nonprimitive coordinate")));
  for(d=1,3,
    my(infl=subst(f,x,x^d),M=d^2/if(ind==3 && d%3==0,3,1));
    if(!polisirreducible(infl) || polgalois(infl)[1]!=6*eulerphi(d)*M,error("small-degree independent check"));
  );
  print([f,s,U,ind]);
);
}
