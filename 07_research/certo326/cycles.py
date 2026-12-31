"""R326. Price per unit of b+2, including the affine tail certificate."""
from certo import LPSpec

def toll(a):
    return min(53*a+2,108*(3*a-1).bit_length()) if a else 0

def spec():
    s=LPSpec(sense="min",title="R326 component price")
    s.variable("C")
    s.objective(dict(C=1))
    for b in range(20):
        v=326400*(toll(b)+toll(b-1))+1958400*b+9396*(b%2) if b else 0
        s.constraint(dict(C=b+2),">=",v,name=f"rank{b}")
    # b >= 20, two summands each at most 108*(b/4+3)
    slope=326400*54+1958400
    s.constraint(dict(C=22),">=",20*slope+326400*648+9396,name="at20")
    s.constraint(dict(C=1),">=",slope,name="slope")
    return s
