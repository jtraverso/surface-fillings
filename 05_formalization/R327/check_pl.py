"""Verify the private PL extension against the actual R326 build. No stubs."""
from pathlib import Path
import hashlib, json, os, re, shutil, subprocess, sys, time

root = Path(__file__).resolve().parent
work = root.parent
base = work / 'proof' / 'surface-fillings-lean-R326'
out = root / 'check'
out.mkdir(exist_ok=True)
allowed = {'Classical.choice', 'propext', 'Quot.sound'}
order = ['SeamWalk', 'RelativeCost', 'RouteMin', 'SeamOrientation',
         'MarkedBall', 'Direct327', 'Relative327', 'JointCosts', 'AuditPL']
def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()

def need(ok, message):
    if not ok:
        raise SystemExit(message)

def check_source(f):
    source = f.read_text(encoding='utf-8')
    need(not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|implemented_by|extern)\b',source),
         f'forbidden token in {f.name}')
    return source

def census(log, src):
    requests = re.findall(r'^#print axioms (\S+)',src,re.M)
    got = {}
    for name, deps in re.findall(
            r"'([^']+)' (?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])",log):
        terms = {s.strip() for s in deps.split(',') if s.strip()}
        need(terms <= allowed, f'{name}: {terms - allowed}')
        got[name] = sorted(terms)
    need(set(requests) == set(got), f'axiom query mismatch: {set(requests)^set(got)}')
    return got

def verify_base():
    import zipfile
    archive = work/'portable'/'05_formalization'/'R326'/'surface-fillings-lean-R326.zip'
    need(sha(archive)=='9dc36b24ec4dd7850d8adf2bb8ac5d21a158b676c5e19bf8813210be787a9c72',
         'unexpected R326 archive')
    with zipfile.ZipFile(archive) as z:
        files = {f.split('src/',1)[1]:f for f in z.namelist()
                 if 'src/' in f and f.endswith('.lean')}
        need(len(files)==1145, 'unexpected archive layout')
        for rel, tag in files.items():
            p = base/'src'/rel
            need(p.read_bytes()==z.read(tag), f'source drift: {rel}')
            mark = (base/'build'/rel).with_suffix('.passed')
            need(mark.exists() and mark.read_text().strip()==sha(p)
                 and mark.with_suffix('.olean').exists(), f'missing R326 build: {rel}')

def main():
    early = '--core' in sys.argv
    modules = order[:4] if early else order
    result = out/('core.json' if early else 'full.json')
    result.write_text(json.dumps({'state':'PENDING'}))
    if '--follow' in sys.argv:
        while True:
            lines = (work/'build327.log').read_text(encoding='utf-8',errors='replace')
            if 'PASS 1145' in lines:
                break
            need('Traceback' not in lines and 'RuntimeError' not in lines,'R326 build stopped')
            time.sleep(60)
    if not early:
        verify_base()
    lean = os.environ.get('PL_LEAN') or shutil.which('lean')
    version = subprocess.check_output([lean,'--version'],text=True)
    need('470d5ce1400764999581fd26d5d72b00d990b0f4' in version,'wrong toolchain')
    env = os.environ.copy()
    ext = env.get('EXTERNAL_LEAN_PATH') or (work/'external327.txt').read_text().strip()
    env['LEAN_PATH'] = os.pathsep.join([str(out),str(base/'build'),ext])
    data = {'state':'PENDING','version':version.strip(),'modules':{},'queries':{}}
    for mod in modules:
        file = root/(mod+'.lean')
        code = check_source(file)
        logfile = out/(mod+'.log')
        with logfile.open('wb') as stream:
            proc = subprocess.run([lean,'-j1','-DwarningAsError=true','-o',str(out/(mod+'.olean')),file.name],
                                  cwd=root,env=env,stdout=stream,stderr=subprocess.STDOUT)
        log = logfile.read_text(encoding='utf-8')
        need(proc.returncode==0 and 'error:' not in log, f'FAIL {mod}: {log[-1400:]}')
        data['queries'].update(census(log,code))
        data['modules'][mod] = {'source':sha(file),'output':sha(logfile)}
        result.write_text(json.dumps(data,indent=2))
        print('PASS',mod,flush=True)
    data['state']='PASS'
    result.write_text(json.dumps(data,indent=2))
    print(result, len(data['queries']), 'distinct axiom checks')

if __name__=='__main__':
    main()
