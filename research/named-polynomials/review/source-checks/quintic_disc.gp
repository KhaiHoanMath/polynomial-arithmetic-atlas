default(parisizemax,800000000);
{
for(c=0,1,
my(a=if(c,6,1),b=if(c,5,30),x0=if(c,7,3),y0=c);
my(D=x^2+b,Y=y0*(x^2-b)-2*x0*x,Q=a*D^2-b*Y^2);
if(abs(polresultant(D,Y))!=1080 || !polisirreducible(Q),error("quartic or resultant"));
print("Q", Q, " resultant=",polresultant(D,Y)," irred=",polisirreducible(Q));
my(F=thueinit(Q,1),xs=Set([]));
fordiv(1080,g,
  my(sol=thue(F,g^2));
  for(i=1,#sol,
     my(m=sol[i][1],l=sol[i][2],D0=m^2+b*l^2,Y0=y0*(m^2-b*l^2)-2*x0*m*l,X0=x0*(b*l^2-m^2)-2*b*y0*m*l);
     if(gcd(m,l)!=1||gcd(D0,Y0)!=g||X0%g,next);
     my(X=abs(X0/g)); if(X%2 && X>=0,xs=setunion(xs,[X]));
  );
); if(xs!=[if(c,7,3)],error("unexpected Pell solution")); print("X=",xs);
)
}
quit
