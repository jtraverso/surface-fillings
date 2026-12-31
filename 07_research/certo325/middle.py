"""R325. Six-symbol count for the middle scale."""
from certo import LPSpec

def spec():
    s=LPSpec(sense="max",title="R325 middle prefix potential")
    z,a,b,r,e=64,32,16,1,1
    for v in ("B","F"):
        s.variable(v)
    s.objective(dict(B=1))
    s.constraint(dict(B=a),"<=",z*z-(2*b+r+e)*z,name="normal")
    s.constraint(dict(B=z-a,F=-b),">=",(b+r+e)*z,name="afterD")
    s.constraint(dict(F=z,B=-a),">=",(b+r+e)*z,name="afterDO")
    return s
