from pathlib import Path
import re
from fractions import Fraction as Q
from math import ceil
root=Path(__file__).resolve().parent
assert 2**17 == 512**2//2
for z,a,b,r,e,B,F,q,k,j in [
    (1916,958,512,1,1,1780,1404,9,0,744),
    (64,32,16,1,1,60,48,4,0,768),
    (1704,852,280,280,35,1658,1424,0,3,923)]:
    assert a*B+(2*b+r+e)*z<=z*z
    assert a*B+b*F+(b+r+e)*z<=z*B
    assert a*B+(b+r+e)*z<=z*F
    assert r*2**q==e*2**(q+k)==b
    assert a*z<=b*b*32 and (z*z)**256<=2**j*(a*b)**256
assert (23*1032-9*775)*4>=15360
assert (23*2305-9*751)*4>=15360
assert 5839<=3*1947 and 64268<=3*1947*109
assert 775+257==1032 and 2*(1947+257)==4408
assert 751+257==1008 and 2305-1008==1297
assert min(797-775,776-751,1967-1947)==20
assert 257*72 > 256*(Q(39,2)+3) and 257*102 > 256*(Q(39,2)+3+Q(77,2))
for residue in range(3):
    u=(residue+2)//3
    assert 96*residue-2*u>286*(u-1)
assert 96*3-2==286
for j in range(3):
    assert 18*(256*j+255)**2 <= 2**(j+22)
assert (256*3+255)**2 <= 2*(256*2+255)**2
for t,b,l,c,k,v,j in [(2,39,388,507,1238,512,1245),(1,Q(41,2),195,255,620,257,624)]:
    base=b+Q(1,40)
    assert ceil(t*(1947*72+4408*Q(537,167))/256+base)==j
    assert ceil(t*Q(1947*72+4408*3,256)+base)==k
    assert ceil(t*Q(5022*236-3*1285*72,3840)+base)==v
    assert ceil(t*Q(5022*78-1285*72,1280)+base)==c
    assert l>Q(j*167,537-Q(7,2**17))
    assert l>Q(4408*t*(j+1),256*(j-base)-1947*72*t)>0
    assert 257*t*72>=256*(base+1)
    assert 77+t*Q(max(1947*30+4408,1008*32-257*30),256) <= 2144
print("PASS. Three prices, rounding, ratios and eight sufficient exponents.")
from zipfile import ZipFile
from tempfile import TemporaryDirectory
base=root.parent/'05_formalization/R326'
temp=TemporaryDirectory()
lean=Path(temp.name)
with ZipFile(base/'surface-fillings-lean-R326.zip') as z:
    for n in z.namelist():
        if n.endswith('326.lean') and '/src/' in n:
            (lean/Path(n).name).write_bytes(z.read(n))
queries=(lean/'Audit326.lean').read_text().splitlines()
names=[x.split()[-1] for x in queries if x.startswith('#print axioms')]
logs=(base/'raw/Audit326.txt').read_text().splitlines()
assert len(names)==len(set(names))==len(logs)==62
for name,line in zip(names,logs):
    assert line.startswith(repr(name)+' ')
    if line.endswith('does not depend on any axioms'): continue
    assert set(line.split('depends on axioms: [')[1].rstrip(']').split(', ')) <= {'propext','Classical.choice','Quot.sound'}
for file in lean.glob('*.lean'):
    assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide)\b', file.read_text())
for lang in ['en','es']:
    s=(root.parent/'01_manuscript'/f'fillings-{lang}.tex').read_text(encoding='utf-8')
    stack=[]
    for tag,env in re.findall(r'\\(begin|end)\{([^}]+)\}',s):
        if tag=='begin': stack.append(env)
        else: assert stack.pop()==env, env
    assert not stack
    for tok in ["388L","195L","258p","129p","507&1238&512&1245","255&620&257&624","39g+6h+77",r"20g+\ceil{g/2}+3h+38","16g+26","k+16g+27","1947m+4408L","5022p-1285m","29M/10","3737X/5","780u_B-1",r"E(\rho^2j)=\rho y","2^{r-2k}","5833M","64256","21d","744M/256","923M/256","1658&1424","9M/512","257r/256","4992g","39g/2","1549M","1297V"]:
        assert tok in s,tok
    assert not re.search(r'393L|197L|2402p|1201tp|1201p|407r/256|4754L|4M\+3-w|E\(fj\)=f\^2y|2439p|3\^\{M-r\}',s)
    assert s.count('{')==s.count('}')
    for x,y in [(r'\(',r'\)'),(r'\[',r'\]')]:
        assert len(re.findall(r'(?<!\\)'+re.escape(x),s))==len(re.findall(r'(?<!\\)'+re.escape(y),s))
    assert not set(re.findall(r'\\(?:eqref|ref)\{([^}]+)',s))-set(re.findall(r'\\label\{([^}]+)',s))
print('PASS. Integer comparison and static checks on both manuscript sources.')
declared=[]
for src in sorted(lean.glob('*326.lean')):
    ns=[]
    for line in src.read_text(encoding='utf-8').splitlines():
        if line.startswith('namespace '):
            ns.append(line.split()[1])
        elif line.startswith('end ') and ns and ns[-1]==line.split()[1]:
            ns.pop()
        decl=re.match(r'^(?:(?:noncomputable|protected) )?(?:theorem|def|lemma|structure|abbrev|inductive) ([^\s({]+)',line)
        if decl:
            declared.append('.'.join(ns+[decl[1]]))
assert declared == names
temp.cleanup()
print('PASS. All 62 named declarations in the extension have corresponding audit entries.')

A,B,C=780,724,571
assert 390*B+418*A==780*A
assert 390*B+209*C+209*A==780*B-1
assert 390*B+209*A==780*C
assert Q(780**2,390*209)==Q(1560,209)
assert 1560**10<2**29*209**10
assert (Q(29,10)+Q(10,512))*1280==3737
assert 3737+1285==5022 and 5*776-3737==143
for m in range(20,500):
    bits=ceil(Q(29*m,10))+1
    assert bits<3*m
    assert 390*1560**m<=209**(m+1)*2**bits
    assert 1280*(11+m//512+10+9*m//512+bits-26)<=3737*m
print("PASS. Terminal potentials, exact tenth power, price and rounding checks.")

for lang in ['en','es']:
    source=(root.parent/'01_manuscript'/f'fillings-{lang}.tex').read_text()
    assert r'47\,663\,796b' in source
    assert all(t not in source for t in ['392L','196L','2108p','1054p','1033p','1967m','4448L','1258','R324 research draft'])
print("PASS. Six symbols and independent bounds retained in both languages.")

def toll(i):
    return min(53*i+2,108*(3*i-1).bit_length()) if i else 0
def total(i,k):
    return sum(toll(k*j) for j in range(1,i+1))
def installment(i):
    return Q((toll(i)+toll(max(0,i-1)))*326400+1958400*i+9396*(i%2),i+2)
assert max((installment(i),i) for i in range(20))==(30192000,12)
assert 326400*(54*20+648)+1958400*20+9396<=30192000*22
assert 326400*54+1958400<30192000
assert 988768+30192000//2==16084768
assert 326400*140+1958400+9396==47663796
assert 6400*187==1196800
assert 136**8<=2**57 and Q(1,18)+Q(89,25)+Q(4,11)+Q(2,1700)<4
assert Q(1,34)+Q(3,1700)<=Q(1,32)
for k,c,tab,shift in [(1,140,[163,1125,5454,16794,43146,102870],2),(2,187,[322,2238,7854,20922],3)]:
    for h,n0 in enumerate(tab,1):
        n=2**(h+1)-2
        assert total(n,k)==n0<=c*n*h
    j=len(tab)+1
    assert 108*(j+shift)<=c*j
for n in range(1,500):
    for v in range(2,2*n-1):
        d=2*(v+n-1)
        N=2**((3*n-1).bit_length())
        assert N*(108*n+2)<54*d*(N-v)
    x=total(n,2)
    assert (100*x+3600*n-3692)//9<=2238*n*((n+1).bit_length()-1)
    assert x+216<=108*(n*((n.bit_length()-1)+4)+1-2**n.bit_length())
assert 3*9*2238>=3*18700+3600
for t,b,credit in [(2,39,104),(1,Q(41,2),50)]:
    assert 257*72*t>=256*(b+1+credit+Q(1,40))
    assert 1032*t*78>256*(17+credit)
for lang in ['en','es']:
    s=(root.parent/'01_manuscript'/f'fillings-{lang}.tex').read_text()
    for key in [r'53a+2',r'30\,192\,000',r'16\,084\,768',r'1\,196\,800',r'9p+3692',r'187gu(g)',r'2238gu(g)',r'32(S+104g)',r'32(S+50g)',r'6799k',r'3400(k+1)',r'1700K',r'\ceil{57d/4}',r'638+585=1223']:
        assert key in s,key
    assert all(k not in s for k in ['7295','1824','3648','3600T','324T',r'50\,528\,600',r'26\,253\,068',r'72\,470\,196',r'2\,073\,600'])
    assert not re.search(r'\\end\{aligned\}\s*\n\s*\n\\end\{equation\}',s)
print('PASS. R326 cut prices, dyadic endpoints, width, finite ranges and bilingual constants.')
