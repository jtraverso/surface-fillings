"""R326. Smallest integer coefficients for the dyadic summation scheme."""
from certo import LPSpec

def cost(n,step):
    return sum(min(53*i+2,108*(3*i-1).bit_length()) for i in range(step,n*step+1,step))

def spec():
    s=LPSpec(sense="min",title="R326 integer dyadic coefficients")
    for key in ["A","B","P"]:
        s.variable(key)
    s.objective(dict(A=1,B=1,P=1))
    for k,step,m,shift in [("A",1,7,2),("B",2,5,3)]:
        for j in range(1,m):
            n=2**(j+1)-2
            s.constraint({k:1},">=",-(-cost(n,step)//(n*j)),name=f"{k}{j}")
        s.constraint({k:m},">=",108*(m+shift),name=k+"base")
        s.constraint({k:1},">=",108,name=k+"tail")
    for n in range(1,7):
        price=(100*cost(n,2)+3600*n-3692)//9
        s.constraint(dict(P=n*((n+1).bit_length()-1)),">=",price,name=f"p{n}")
    s.constraint(dict(P=27,B=-300),">=",3600,name="pTail")
    return s
