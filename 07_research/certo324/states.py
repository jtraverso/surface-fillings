"""R324. Largest feasible D-state potential for weights X,D,O,C = 780,390,209,209."""
from certo import LPSpec
def spec():
    s=LPSpec(sense="max",title="Terminal prefix potentials, normal state = 780")
    for v in ("B","C"):
        s.variable(v)
    s.objective(dict(B=1))
    s.constraint(dict(B=390),"<=",780*780-418*780,name="normal")
    s.constraint(dict(B=390,C=-209),">=",209*780,name="afterD")
    s.constraint(dict(C=780,B=-390),">=",209*780,name="afterDO")
    return s
