"""Read-only validation of the sealed edition. No remote access is required."""
import argparse, hashlib, json, os, subprocess, sys, tempfile, zipfile
from pathlib import Path
if not __debug__: raise RuntimeError('Python assertions must be enabled')
os.environ.update(PYTHONDONTWRITEBYTECODE='1', PYTHONUTF8='1')
here=Path(__file__).resolve().parent
root=here.parent
v=root/'02_validation/v1.0'
f=root/'05_formalization/R326'
def sha(b): return hashlib.sha256(b).hexdigest()
def check_files(directory,rel):
    manifest=directory/rel
    expected={}
    for line in manifest.read_text(encoding='utf-8').splitlines():
        h,p=line.split('  ',1)
        assert p not in expected
        expected[p]=h
    actual={p.relative_to(directory).as_posix():sha(p.read_bytes())
            for p in directory.rglob('*') if p.is_file() and p!=manifest and '__pycache__' not in p.parts and '.git' not in p.parts}
    assert expected==actual,sorted(k for k in actual.keys()|expected.keys() if actual.get(k)!=expected.get(k))
    print('PASS',rel,len(actual),'files',flush=True)
def replay(script):
    data=subprocess.check_output([sys.executable,'-B',str(here/(script+'.py'))],cwd=root,text=True,encoding='utf-8')
    assert data==(v/(script+'.log')).read_text(encoding='utf-8'),script
    print('PASS',script,flush=True)
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--render',action='store_true',help='compare every page with the reference raster under pinned PyMuPDF')
    ap.add_argument('--certo',action='store_true',help='also replay all six exact certificates with Certo Math')
    ap.add_argument('--lean',action='store_true',help='also rebuild the local modules using the frozen replay script')
    opt=ap.parse_args()
    check_files(root,'04_integrity/SHA256SUMS')
    check_files(f,'SHA256SUMS')
    index=json.loads((root/'PUBLICATION_INDEX.json').read_text(encoding='utf-8'))
    assert index['status']==('DOI_RESERVED' if index.get('doi') else 'RELEASE_CANDIDATE')
    for path in index['files'].values():
        assert (root/path).is_file(),path
    z=f/'surface-fillings-lean-R326.zip'
    assert sha(z.read_bytes())==index['lean_sha256']=='9dc36b24ec4dd7850d8adf2bb8ac5d21a158b676c5e19bf8813210be787a9c72'
    subprocess.run([sys.executable,'-B',str(here/'verify_pl.py')],check=True)
    with tempfile.TemporaryDirectory() as work:
        with zipfile.ZipFile(z) as zipin:
            zipin.extractall(work)
        pkg=Path(work)/z.stem
        for p in f.rglob('*'):
            if p.is_file() and p.name not in (z.name,'SHA256SUMS','README.md'):
                assert p.read_bytes()==(pkg/p.relative_to(f)).read_bytes(),p
        subprocess.run([sys.executable,'-B','verify_freeze.py'],cwd=pkg,check=True)
        if opt.lean:
            subprocess.run(['bash','replay.sh'],cwd=f.parent/'R327',check=True)
    for name in ('sync','companion_map','exact','check_traces','resolution','pairs'):
        replay(name)
    subprocess.run([sys.executable,'-B',str(here/'qa.py'),'--check'],check=True)
    if opt.render:
        import fitz
        spec=json.loads((v/'RENDER.json').read_text(encoding='utf-8'))
        assert spec['engine']=='PyMuPDF '+fitz.VersionBind
        assert len(spec['files'])==6
        for name,item in spec['files'].items():
            p,=root.glob('0*/'+name+'.pdf')
            assert sha(p.read_bytes())==item['pdf']
            with fitz.open(p) as doc:
                m=fitz.Matrix(spec['scale'],spec['scale'])
                assert [[pg.number+1,sha(pg.get_pixmap(matrix=m).samples),len(pg.get_text())] for pg in doc]==item['pages'],name
        print('PASS full raster replay',flush=True)
    if opt.certo:
        subprocess.run(['bash',str(here/'certificates.sh')],cwd=root,check=True)
    print('PASS integrated edition')
if __name__=='__main__': main()
