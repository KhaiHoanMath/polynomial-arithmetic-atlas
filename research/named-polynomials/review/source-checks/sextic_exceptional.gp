{
forstep(n=8,10,2,
  my(f=sum(k=0,6,binomial(n,k)*x^(6-k)), g=polgalois(f));
  if(!polisirreducible(f)||g[1]!=120||g[2]!=-1,error("unexpected small group"));
  print(n,"  ",g);
);
my(f=sum(k=0,6,binomial(17,k)*x^k));
if(!polisirreducible(Mod(1,5)*f)||poldisc(f)%5==0,error("unexpected ramification at 5"));
print("The n=17 sextic is irreducible modulo 5 with unit discriminant.");
}
quit
