"""Check all six PDFs and source pairs. Reports are regenerated locally."""
from pathlib import Path
import sys,re,json,hashlib,fitz,subprocess,yaml
root=Path(__file__).resolve().parents[1]
out=root/'02_validation/v1.0'
def put(f,data):
    if '--check' in sys.argv:
        check(json.loads((out/f).read_text(encoding='utf-8'))==data,f)
    else:
        (out/f).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def check(ok,description):
    if not ok: raise ValueError(description)
def math(s):
    core=s.split(r'\begin{document}',1)[1]
    inline=re.findall(r'\\\((.*?)\\\)',core,re.S)
    display=re.findall(r'\\\[(.*?)\\\]|\\begin\{(?:equation|align\*)\}(.*?)\\end\{(?:equation|align\*)\}',re.sub(r'\\\\\[[0-9]+pt\]','',core),re.S)
    return inline,[re.sub(r'\\text\{[^}]+\}',r'\\text{}',a+b) for a,b in display],re.findall(r'\\label\{(.*?)\}',core),re.findall(r'\\(?:ref|eqref)\{(.*?)\}',core),re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',core)
def main():
    qa={};bq={};external={}
    for stem in ['01_manuscript/fillings','05_formalization/companion','06_proof_ledger/ledger']:
        groups=[]
        for l in ('en','es'):
            path=root/(stem+'-'+l+'.tex')
            meta=json.loads((out/(path.stem+'.build.json')).read_text(encoding='utf-8'))
            tex=path.read_text(encoding='utf-8')
            p=path.with_suffix('.pdf')
            doc=fitz.open(p)
            for q in (path,p):
                check(hashlib.sha256(q.read_bytes()).hexdigest()==meta[q.suffix[1:]+'_sha256'],str(q))
            check(not meta['warnings'] and len(doc)==meta['pages'],meta)
            md=path.with_suffix('.md')
            check(hashlib.sha256(md.read_bytes()).hexdigest()==meta['markdown_sha256'],md)
            check(not re.search(r'\\[A-Za-z]+',re.sub(r'\$\$.*?\$\$|\$[^$]*?\$','',md.read_text(encoding='utf-8'),flags=re.S)),md)
            links=set(re.findall(r'\\href\{(.*?)\}',tex))
            uris={x['uri'] for page in doc for x in page.get_links() if 'uri' in x}
            check(links==uris,(p,links^uris))
            external[path.stem]=sorted(links)
            txt=subprocess.check_output(['pdftotext','-layout',str(p),'-']).decode()
            check('??' not in txt and '\ufffd' not in txt and 'Preprint 1.0' in txt and 'draft 0.3' not in txt,p)
            for pg in doc:
                check(len(pg.get_text().strip())>60,(p,pg.number))
                check(all(x[0]>=20 and x[2]<=pg.rect.width-20 and x[1]>=5 and x[3]<=pg.rect.height-5 for x in pg.get_text('blocks')),(p,pg.number))
            a=math(tex);groups.append(a)
            check(len(a[2])==len(set(a[2])) and set(a[3])<=set(a[2]),('references',p))
            check(set(a[4])==set(re.findall(r'\\bibitem\{(.*?)\}',tex)),('citations',p))
            qa[path.stem]=dict(pages=len(doc),labels=len(a[2]),cited=len(set(a[4])),warnings=meta['warnings'],link_targets=len(links),status='PASS')
        for k,(a,b) in enumerate(zip(*groups)):
            if a!=b:raise ValueError((stem,k,len(a),len(b),[(x[:86],y[:86]) for x,y in zip(a,b) if x!=y][:3]))
        bq[stem]=dict(status='PASS',checks=dict(zip(('inline_math','displays_excluding_text','labels','references','citations'),map(len,groups[0]))))
    link_count=0
    for p in sorted(root.rglob('*.md')):
        if '.lake' in p.parts:continue
        for link in re.findall(r'\]\(([^() ]+)\)',p.read_text(encoding='utf-8')):
            if '://' in link or link.startswith(('mailto:','#')): continue
            dest=(p.parent/link.split('#')[0]).resolve()
            check(dest.is_relative_to(root) and dest.exists(),(p,link))
            link_count+=1
    put('BILINGUAL_QA.json',bq)
    put('PDF_QA.json',qa)
    put('LINKS.json',dict(local_targets=link_count,status='PASS',scope='Local Markdown paths and equality of TeX and PDF URI sets. No network liveness claim.',pdf_targets=external))
    cff=yaml.safe_load((root/'CITATION.cff').read_text(encoding='utf-8'))
    z=json.loads((root/'.zenodo.json').read_text(encoding='utf-8'))
    check(cff['title']==cff['preferred-citation']['title']==z['title'] and cff['version']==z['version']=='1.0','citation')
    index=json.loads((root/'PUBLICATION_INDEX.json').read_text(encoding='utf-8'))
    doi=index['doi']
    repo=index['repository']
    check(index['title']==z['title'] and index['version']==z['version'],'edition')
    if doi:
        check(re.fullmatch(r'10\.5281/zenodo\.[1-9][0-9]*',doi),'DOI format')
        check(doi==cff['doi']==cff['preferred-citation']['doi']==z['doi'],'DOI')
        check(repo==cff['repository-code']==cff['preferred-citation']['url']==z['related_identifiers'][0]['identifier'],'repository')
        for name,links in external.items():
            check(repo in links and 'https://doi.org/'+doi in links,name)
            path,=root.glob('0*/'+name+'.md')
            text=path.read_text(encoding='utf-8')
            check(repo in text and 'https://doi.org/'+doi in text,name)
    else:
        check('doi' not in cff and 'doi' not in cff['preferred-citation'] and 'doi' not in z and z['access_right']=='closed','private')
    print('PASS.',sum(x['pages'] for x in qa.values()),'pages,',link_count,'relative links and bilingual source checks.')
if __name__=='__main__':main()
