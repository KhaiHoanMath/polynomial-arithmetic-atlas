\\ PARI/GP 2.17.2. All class groups and unit groups used by thue are certified.
\\ Run: gp -q verify_kishi_yamada.gp
default(parisizemax, 500000000);
D(t)=12*t^5-30*t^4+55*t^3-15*t^2-15*t+9;
B(t)=-2-25*t^2*(t-1)^2/D(t);
R(t)=5*(t-3)*(2*t-1)*(3*t+1)*(2*t^2+3*t+3)*(3*t^2-3*t+2)*(16*t^2-21*t+9)/D(t)^2;
Y1(b,X)={my(a=25*(2*b+5)*(6*b^2+15*b+10)); return(X^5+a*b*X^3+a^2*X+a^3*12*(b+2)/125)};
Y2(b,X)={my(a=5*(3*b-10)*(b^2+b-1)); return(X^5+a*b*X^3+a^2*X+b*(b-2)*(3*b+5)*(3*b-10)^3*(b^2+b-1)^2)};
{
if(Y1(B(x),R(x))!=0,error("parametrization identity"));
if(gcd(D(x),25*x^2*(x-1)^2)!=1,error("degree of parameter map"));
my(init=thueinit(D(x),1), hits=Set([]));
for(i=0,4,for(j=0,2,for(k=0,2,forstep(sign=-1,1,2,
  my(m=sign*2^i*3^j*5^k,sol=thue(init,m));
  for(l=1,#sol,
    my(u=sol[l][1],v=sol[l][2]); if(gcd(u,v)!=1,next);
    my(b=-2-25*u^2*(u-v)^2*v/m);
    if(denominator(b)==1,hits=setunion(hits,[[b,if(v==0,"infinity",u/v)]]));
  );
))));
if(hits!=[[-2,0],[-2,1],[-2,"infinity"]],error("first family"));
print("First family: ",hits);
}
{
my(phi=Mod(z,z^2-z-1),candidates=Set([]),count=0);
for(u=0,4,for(e=0,1,for(i=0,4,for(side=0,if(i==0,0,1),
  my(k=phi^u*(2*phi-1)^e*if(side,4-phi,3+phi)^i);
  my(pol=k*(x+phi)^5,F=sum(j=0,5,polcoef(lift(polcoef(pol,j,x)),1,z)*x^j));
  my(sol);
  if(poldegree(F)==5,
    sol=thue(thueinit(F,1),1);
  ,
    \\ The binary quintic has a factor y, so y must be 1 or -1.
    sol=List();
    forstep(y=-1,1,2,
      my(roots=nfroots(,y^5*subst(F,x,x/y)-1));
      for(j=1,#roots,if(denominator(roots[j])==1,listput(sol,[roots[j],y])));
    );
    sol=Vec(sol);
  );
  for(j=1,#sol,
    my(v=sol[j],b0=lift(k*(v[1]+v[2]*phi)^5));
    if(polcoef(b0,1,z)!=1,error("quadratic coordinate"));
    candidates=setunion(candidates,[polcoef(b0,0,z)]);
  );
  count++;
))));
if(count!=90 || candidates!=[-37,-8,-4,-3,-2,-1,0,1,2,3,7,36],error("second family"));
my(reducible=select(b->!polisirreducible(Y2(b,x)),candidates));
if(reducible!=[0,2],error("factorization"));
print("Second family: ",count," twists; candidates ",candidates,"; reducible ",reducible);
}
