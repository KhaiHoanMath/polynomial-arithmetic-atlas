"""Real-ball checks for the explicit N>=1000 inequalities in the proof."""
from fractions import Fraction
from bounds import arb, PRIMES, ONE, LN2, LN3

def q(s):
    f=Fraction(str(s))
    return arb(f.numerator)/f.denominator

def log(s):
    return q(s).log()

C1=log(4)
def phi(x):
    # Phi(x)<=x for all x; if the comparison is undecided use this bound.
    if not x>C1:return x
    return C1*(1+(x/C1).log())

def higher(a,b):
    """Bound H(a/b) by exact integer threshold choices and a prime tail."""
    T=1000
    total=arb(0);theta=arb(0)
    for p in PRIMES:
        if p>T:break
        k=1
        while a*p**(k+1)<=b:k+=1
        lp=arb(p).log()
        theta+=lp
        total+=lp*((k-1)*arb(a)/b+ONE/(p**k*(p-1)))
    return total+(2*C1-theta/T)/(T-1)

def test():
    margins={}
    def positive(name,m):
        if not m>0:raise ArithmeticError((name,m))
        margins[name]=str(m)
    eps=q('0.000001')
    for a,b,cap in ((1,2,'0.757'),(1,125,'0.223'),(27,10000,'0.130')):
        positive('higher_'+str(b),q(cap)-higher(a,b))
    positive('N_tail',eps-3000*arb(-1000).exp())
    positive('norm_error',q('2.2')-log(9)-eps)
    positive('minus_bound',q('2.2')-2*LN3)
    positive('log_four',log(4)-q('1.25'))
    positive('log_nine',q(9)-1-arb(2).exp())
    positive('head_cost',q('2.243')-q('2.2')-q('.048')*LN2-q('3.5')*q('.048')**2-eps)
    positive('head_z8',q('.928')*8-q('2.243')-phi(q(12))-q('.757'))
    positive('long_cost',q('3.423')-q('2.2')-LN2/2-q('3.5')/4-eps)
    positive('head_z48',12-q('3.423')-phi(q(72))-q('.757'))
    positive('slope8',q('.928')-C1/8)
    positive('slope48',q('.25')-C1/48)
    positive('budget_scale',q('1.022')-1-(q('20.4')+q('1.1'))/1000)
    positive('radius_plus',q('4.32')-(arb(197)/3).log()/q('.97'))
    positive('D_correction',log('6.52')-q('6.52')/2+q('1.39'))
    positive('entropy',log('.0291')+q('3.54'))
    positive('balanced_trace',ONE-2*(q('4.32')*q('.008')).sinh())
    positive('balanced_budget',50-2*q('20.4')-(q('20.4')/LN2).log())
    positive('balanced_average',q('.90')-q('1.77')*q('.008')-(q('.008')+eps)*q('20.4')-q('.004')*q('4.32')-q('.695')-eps)
    positive('balanced_z',q('3.5')-q('.90')-phi(q('.55')*q('3.5'))-q('.223'))
    positive('integer_lower',-log('.01512')-q('.01512')-q('4.17'))
    positive('balanced_h',q('4.17')-(q('.0035')+2*eps)*q('20.4')-q('1.39')-eps-q('2.70'))
    positive('balanced_upper',q('2.70')-phi(q('.55')*q('3.5'))-q('.223'))
    positive('gamma',log('.97')+q('.031'))
    positive('small_M',q('1.032')-(1+LN2/1000)/q('.97'))
    positive('small_U',1-q('.031')/1000-q('.008')*q('1.032')-q('.004')*q('1.007')-q('.03')*q('1.032')-q('.956'))
    positive('small_z',q('.956')*q('2.7')-eps-phi(q('1.022')*q('2.7'))-q('.223'))
    positive('small_slope',q('.956')-C1/q('2.7'))
    positive('small_endpoint',q('2.79')-q('2.7')*q('1.032'))
    positive('small_integer',q('-2.79').exp()-q('.06'))
    positive('small_exponent',q('.97')*q('.06')/q('.0027')-LN2-q('20.8'))
    tiny=q('0.000000001')
    positive('beta_tiny',tiny-q('-20.8').exp())
    positive('last_z',q('.0019')-q('2.79')*tiny-q('.0027')*LN2)
    positive('last_U',q('.014')-q('.0019')-q('.0027')*(q('.031')+q('2.79'))-q('2.7')*q('.0027')*q('1.007')/2-tiny*q('2.79')-eps)
    positive('last_B',q('.039')-q('.0027')*(log(4)+4*q('2.79')+(8/(3*LN3)*(q('2.79')-LN2+2*tiny*q('2.2'))).log()))
    for u in (2,3,4,5,6):positive('gap_'+str(u),log(u+1)-phi(log(u))-q('.198'))
    positive('final_gap',q('.198')-q('.014')-q('.039')-q('.130'))
    positive('gap_derivative',6*log(6)-7*C1)
    positive('bridge',log(14000)-q('9.5'))
    positive('outer_t',LN2-q('.6875'))
    return margins

if __name__=='__main__':
    print('Strict interval comparisons certified:',len(test()))
