\\ Run with PARI/GP 2.17 and pari-galdata installed: gp -q lt_independent.gp
\\ Independently factor the untransformed polynomial and compute small groups.
default(parisizemax, 500000000);
D(n) = polchebyshev(n,1,x/2)*2;
{
my(ncases=0, ntrace=0, nwhole=0);
for(b=2,45,
  for(a=1,b-1,
    if(gcd(a,b)>1,next);
    my(F=x^(2*b)-x^(b+a)-x^b-x^(b-a)+1, H=F, h=D(b)-D(a)-1);
    for(j=1,3,
      my(k=[6,10,12][j], C=[x-1,x^2-x-1,x^2-3][j]);
      if(F%polcyclo(k,x)==0,
        H=H/polcyclo(k,x);
        h=h/C;
      );
    );
    if(!polisirreducible(H) || !polisirreducible(h),error("factorization at ",[a,b]));
    my(m=poldegree(h));
    if(m<=11,
      my(order=if(m==1,1,polgalois(h)[1]));
      if(order!=m!,error("trace group at ",[a,b]));
      ntrace++;
    );
    if(2*m<=11,
      my(d=subst(h,x,2)*subst(h,x,-2));
      my(target=m!*2^(m-if(d==1,1,0)));
      if(polgalois(H)[1]!=target,error("reciprocal group at ",[a,b]));
      nwhole++;
    );
    ncases++;
  );
);
print([ncases,ntrace,nwhole]);
}
