"""Prepare an offline copy for a DOI already reserved by the author. Never publish."""
from pathlib import Path
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile
import fitz, yaml

root = Path(__file__).resolve().parents[1]
os.environ.update(PYTHONDONTWRITEBYTECODE='1', PYTHONUTF8='1')

def read(path):
    return path.read_text(encoding='utf-8')

def write(path, s):
    path.write_text(s, encoding='utf-8', newline='\n')

def dump(path, obj):
    write(path, json.dumps(obj, ensure_ascii=False, indent=2)+'\n')

def sha(data):
    return hashlib.sha256(data).hexdigest()

def seal(directory):
    """Refresh derived inventories. The frozen Lean archive has its own inventory."""
    a = directory/'03_reproducibility'
    v = directory/'02_validation/v1.0'
    subprocess.run([sys.executable,'-B',a/'qa.py'],cwd=directory,check=True)
    write(v/'sync.log',subprocess.check_output([sys.executable,'-B',a/'sync.py'],cwd=directory,encoding='utf-8'))
    spec = json.loads(read(v/'RENDER.json'))
    if spec['engine'] != 'PyMuPDF '+fitz.VersionBind:
        raise RuntimeError('Use the pinned PyMuPDF release')
    spec['files']={}
    for p in sorted(directory.glob('0*/*.pdf')):
        with fitz.open(p) as pdf:
            m=fitz.Matrix(spec['scale'],spec['scale'])
            pages=[[pg.number+1,sha(pg.get_pixmap(matrix=m).samples),len(pg.get_text())] for pg in pdf]
            spec['files'][p.stem]={'pdf':sha(p.read_bytes()),'pages':pages}
    if len(spec['files'])!=6:
        raise RuntimeError('Expected six PDFs')
    dump(v/'RENDER.json',spec)
    sums=directory/'04_integrity/SHA256SUMS'
    lines=[sha(p.read_bytes())+'  '+p.relative_to(directory).as_posix()+'\n'
           for p in sorted(directory.rglob('*')) if p.is_file() and p!=sums
           and '.git' not in p.parts and '__pycache__' not in p.parts]
    write(sums,''.join(lines))

def stamp(d, doi):
    index=d/'PUBLICATION_INDEX.json'
    meta=json.loads(read(index))
    if meta['doi'] or meta['status']!='RELEASE_CANDIDATE':
        raise ValueError('Start with the unnumbered release candidate')
    repo=meta['repository']
    meta.update(doi=doi,status='DOI_RESERVED')
    dump(index,meta)
    suffix=r'\\\small\href{https://doi.org/'+doi+'}{DOI '+doi+r'}\\\href{'+repo+r'}{\nolinkurl{'+repo+'}}'
    for p in d.glob('0*/*.tex'):
        text,n=re.subn(r'(?m)^(\\date\{.*)\}$',lambda m:m[1]+suffix+'}',read(p))
        if n!=1:
            raise ValueError(p)
        write(p,text)
    p=d/'CITATION.cff'
    c=yaml.safe_load(read(p))
    c.update(doi=doi,message='Please cite the preprint using the DOI below.')
    c['repository-code']=repo
    c['preferred-citation'].update(doi=doi,url=repo)
    write(p,yaml.safe_dump(c,sort_keys=False,allow_unicode=True))
    p=d/'.zenodo.json'
    z=json.loads(read(p))
    z.pop('access_right',None)
    z.update(doi=doi,related_identifiers=[dict(identifier=repo,relation='isSupplementedBy',scheme='url')])
    dump(p,z)
    p=d/'README.md'
    text=re.sub(r'(?m)^\*\*Release candidate\.\*\* .*$', '', read(p))
    write(p,text.replace('· Preprint 1.0**','· Preprint 1.0**\n\n[DOI '+doi+'](https://doi.org/'+doi+') · [GitHub]('+repo+')'))
    p=d/'COPYRIGHT.md'
    write(p,read(p).replace(' This is a private review copy. The author retains the release decision.','')
          .replace('For the planned public edition, the manuscripts','The manuscripts')
          .replace('The planned license','The license'))
    p=d/'02_validation/v1.0/EDITORIAL_AUDIT.md'
    write(p,read(p)+'\n## DOI preparation\n\nThe review above describes the unnumbered edition. The reserved identifier is '+doi+'. The current build, layout and page counts are recorded in [PDF QA](PDF_QA.json). The preparation script checks consistency, not DOI registration or public availability.\n')

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--doi',required=True,help='Reserved Zenodo version DOI for this record, without URL')
    ap.add_argument('--output',required=True,type=Path,help='New directory outside the source edition')
    opt=ap.parse_args()
    dest=opt.output.resolve()
    if not re.fullmatch(r'10\.5281/zenodo\.[1-9][0-9]*',opt.doi):
        ap.error('Expected a reserved Zenodo DOI')
    if dest.exists() or dest.is_relative_to(root):
        ap.error('Choose an unused destination outside this edition')
    def run(d,script,*args):
        subprocess.run([sys.executable,'-B',d/'03_reproducibility'/script,*args],cwd=d,check=True)
    run(root,'verify_edition.py')
    dest.parent.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        d=Path(temp)/'edition'
        shutil.copytree(root,d,ignore=shutil.ignore_patterns('.git','__pycache__'))
        stamp(d,opt.doi)
        run(d,'build_preprint.py')
        seal(d)
        run(d,'verify_edition.py','--render','--certo')
        d.rename(dest)
    print('Prepared offline copy at',dest)

if __name__=='__main__':
    main()
