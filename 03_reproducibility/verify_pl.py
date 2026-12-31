"""Validate the combined proof distribution and audit outputs without executing Lean."""
from pathlib import Path
import csv,hashlib,json,re,zipfile
if not __debug__: raise RuntimeError("Assertions required")
root=Path(__file__).resolve().parents[1]
base=root/'05_formalization'
pl=base/'R327'
data=pl/'check'
def read(p): return p.read_text(encoding='utf8')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
index=json.loads(read(root/'PUBLICATION_INDEX.json'))
z=root/index['files']['lean_combined']
assert sha(z)==index['combined_sha256']
with zipfile.ZipFile(z) as arc:
    files=[base/'R326/surface-fillings-lean-R326.zip']+[p for p in pl.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
    assert sorted(arc.namelist())==sorted(p.relative_to(base).as_posix() for p in files)
    for p in files:
        assert arc.read(p.relative_to(base).as_posix())==p.read_bytes(),p
report=json.loads(read(data/'full.json'))
assert report['state']=='PASS' and '470d5ce1400764999581fd26d5d72b00d990b0f4' in report['version']
assert list(report['modules'])==read(pl/'modules.txt').splitlines() and len(report['modules'])==9
for name,info in report['modules'].items():
    src=pl/(name+'.lean')
    log=data/(name+'.log')
    assert sha(src)==info['source'] and sha(log)==info['output']
    assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|implemented_by|extern)\b',read(src))
    assert 'error:' not in read(log)
def deps(s): return set() if s=='none' else set(filter(None,s.split(',')))
base_table={r['name']:deps(r['axioms']) for r in csv.DictReader(read(base/'R326/audit/declarations.tsv').splitlines(),delimiter='\t')}
base_names=set(base_table)
dep={}
allowed={'propext','Classical.choice','Quot.sound'}
mods={}
for l in read(data/'census.tsv').splitlines():
    t=l.split('\t')
    if t[0]=='MODULE':
        mods[t[1]]=int(t[2])
        continue
    assert len(t)==6 and t[0]=='DECL' and t[3]!='axiom'
    assert t[4] not in dep and t[4] not in base_names
    dep[t[4]]=set(filter(None,t[5].split(',')))
    assert dep[t[4]]<=allowed
    mods[t[1]]-=1
assert set(mods)==set(report['modules']) and not any(mods.values())
assert len(dep)==74 and len(base_names)==18003
requests=re.findall(r'^#print axioms (\S+)',read(pl/'AuditPL.lean'),re.M)
got={n:sorted(s.strip() for s in a.split(',') if s.strip()) for n,a in re.findall(
    r"'([^']+)' (?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",read(data/'AuditPL.log'))}
assert len(requests)==len(got)==34 and set(requests)==set(got) and got==report['queries']
for n,x in got.items():
    assert set(x)<=allowed and set(x)==(base_table[n] if n in base_names else dep[n])
assert sum(n in base_names for n in got)==5
assert all(x<=allowed for x in base_table.values())
assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|implemented_by|extern)\b',read(pl/'CheckSavings.lean'))
checks={n:deps(a.replace(' ','')) for n,a in re.findall(r"'([^']+)' depends on axioms: \[([^\]]+)\]",read(data/'savings.log'))}
assert checks=={'Filling.Final.oriented_savings':base_table['Filling.Final.oriented_savings'],
                'Filling.Final.direct327':dep['Filling.Final.direct327']}
assert 'cost + 1382400 ≤' in read(pl/'CheckSavings.lean')
print('PASS R327: 9 modules, 74 names, 34 queries, 18077 distinct names across both censuses.')
