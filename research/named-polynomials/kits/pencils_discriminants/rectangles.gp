default(parisize,16000000);
default(parisizemax,250000000);
f(n,r)=sum(j=0,n,(-1)^j*j!*binomial(n,j)*binomial(n+r,j)*x^(2*(n-j)));
for(n=1,5,for(r=0,1,P=f(n,r); if(polisirreducible(P),print([n,r,polgalois(P)]),print([n,r,factor(P)]))));
