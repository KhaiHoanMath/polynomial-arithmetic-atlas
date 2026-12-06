\\ PARI/GP 2.17.2 with pari-galdata. Run normally; set dump=1 for the full table.
\\ Each output line is a JSON array [n,m,k,A,B,C,L,cyclos,residuals,intersection].
\\ A residual record is [degree, type, char_discriminants], with type 1 for S_d,
\\ type 2 for the complete signed group on d/2 blocks.
default(parisizemax,250000000);
{
my(total=0, two=0, signed=0, irreducible=0);
for(n=3,11,for(m=2,n-1,for(k=1,m-1,
  if(gcd([n,m,k])!=1,next);
  forstep(A=-1,1,2,forstep(B=-1,1,2,forstep(C=-1,1,2,
    my(f=x^n+A*x^m+B*x^k+C,fs=factor(f),cycs=List(),rs=List(),chars=List(),L=1);
    my(coeff=[C,B,A,1],ex=[0,k,m,n],pairs=[[1,2,3,4],[1,3,2,4],[1,4,2,3]],cyclopol=1);
    for(j=1,3,
      my(p=pairs[j],i=p[1],h=p[2],i2=p[3],h2=p[4]);
      my(G=gcd(x^(ex[h]-ex[i])+coeff[i]*coeff[h],x^(ex[h2]-ex[i2])+coeff[i2]*coeff[h2]));
      cyclopol=lcm(cyclopol,G);
    );
    if((poldegree(cyclopol)==0)!=polisirreducible(f),error("irreducibility criterion",f));
    for(j=1,matsize(fs)[1],
      my(g=fs[j,1],c=poliscyclo(g),d=poldegree(g),ch=[],kind=1);
      if(c,
        L=lcm(L,c);listput(cycs,[c,fs[j,2]]);next;
      );
      if(fs[j,2]!=1 || d<=1,error("unexpected residual",g));
      my(gal=polgalois(g),ord=gal[1]);
      if(ord==d!,
        ch=[quaddisc(poldisc(g))];
      ,
        if(d%2 || ord!=2^(d/2)*(d/2)!,error("unexpected group",g));
        my(id=if(d==4,1,if(d==6,1,if(d==8,44,if(d==10,39,-1)))));
        if(gal[3]!=id,error("signed action identification",gal));
        my(fields=nfsubfields(g,d/2));
        if(#fields!=1,error("block subfield",g));
        ch=[quaddisc(poldisc(fields[1][1])),quaddisc(poldisc(g))];
        if(#Set(concat(ch,[1,quaddisc(prod(i=1,#ch,ch[i]))]))!=4,error("dependent signed characters"));
        kind=2;signed++;
      );
      listput(rs,[d,kind,ch]);
      for(i=1,#ch,listput(chars,ch[i]));
    );
    if(#rs>1,
      if(#rs!=2 || Vec(chars)!=[-23,-23],error("exception",f));
      my(gs=select(g->!poliscyclo(g),Vec(fs[,1])));
      if(subst(gs[1],x,-1/x)*x^3/gs[2]!=1 && subst(gs[1],x,-1/x)*x^3/gs[2]!=-1,error("linked opposed reciprocals"));
      chars=List([-23]);
      two++;
    );
    my(inside=List());
    for(mask=1,2^#chars-1,
      my(D=quaddisc(prod(i=1,#chars,if(bittest(mask,i-1),chars[i],1))));
      if(L%abs(D)==0,listput(inside,[mask,D]));
    );
    if(dump==1,print([n,m,k,A,B,C,L,Vec(cycs),Vec(rs),Vec(inside)]));
    total++;irreducible+=polisirreducible(f);
  )));
)));
print("Totals: ",[total,irreducible,signed,two]);
}
