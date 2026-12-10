\\ Independent low-degree checks. PARI/GP with the standard galdata package.
\\ Run from any directory with gp -f -q -s 256000000 pari_crosscheck.gp.
check(f,o)={my(g=polgalois(f));if(g[1]!=o,error("group order mismatch",[f,g,o]));g;}
G=[2,2,8,8,48,48,48,384,3840,3840];
H=[2,2,8,8,48,48,384,384,3840,3840];
C=vector(12);C[1]=1;C[2]=4*x;
for(j=1,10,C[j+2]=(2*(j+2)*x*C[j+1]-(j+3)*C[j])/(j+1));
for(n=4,13,f=((n-1)*(x^(n+1)-1)-(n+1)*(x^n-x))/((x-1)^3*(x+1)^(n%2));check(f,G[n-3]);check(C[n-1]/x^(n%2),H[n-3]));
print("Gutkin and Gegenbauer group orders for n=4..13 verified.");
print("Gutkin n=10 ",check((9*(x^11-1)-11*(x^10-x))/(x-1)^3,48));
for(n=2,11,check(sum(j=0,n,binomial(2*n-2*j,n-j)*binomial(n+j,j)*x^j),n!));
print("Boros-Moll S_n for n=2..11 verified.");
forprime(p=3,11,for(a=-3,3,check(x^p-2*(a*x-1)^2,if(a==0,p*(p-1),p!))));
print("Mignotte groups for p=3,5,7,11 and a=-3..3 verified.");
forprime(p=5,11,for(a=3,5,for(e=0,1,check(x^p+a*x^(p-1)+(-1)^e,p!))));
print("Perron groups for p=5,7,11, A=3,4,5 and both signs verified.");
for(n=2,11,forprime(p=3,7,check((1+p*x)^n+x,n!)));
print("Windmill groups for n=2..11 and p=3,5,7 verified.");
check((1+2499980317*x)^10+x,10!/2);
print("Alternating windmill example n=10, p=2499980317 verified.");
for(n=4,14,check(sum(j=0,n-3,binomial(n,j)*x^j),if(n==7,8,(n-3)!)));
print("Second derivative groups for n=4..14 verified.");
for(i=1,8,n=[2,3,4,5,6,8,9,10][i];check(sum(j=0,n,(-1)^j*binomial(n,j)*binomial(n+j,j)*x^j/j!),n!));
print("Bateman group orders in the three degree sequences through 10 verified.");
print("All optional PARI comparisons passed.");
