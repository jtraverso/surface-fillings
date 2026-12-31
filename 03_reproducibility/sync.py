"""Verify editorial changes against the exact two manuscript hashes of the R326 freeze."""
from pathlib import Path
import hashlib, csv, json, re
if not __debug__: raise RuntimeError("Assertions required")
root = Path(__file__).resolve().parents[1]
v = root/'02_validation/v1.0'
f = root/'05_formalization/R326'
def read(p): return p.read_text(encoding='utf-8')
def rows(p): return list(csv.DictReader(read(p).splitlines(),delimiter='\t'))
def sha(x): return hashlib.sha256(x.encode()).hexdigest()
patch = json.loads(read(v/'RESEARCH_LINES.json'))
protected = []
endpoints = rows(f/'endpoints.tsv')
expected = [(e['name'].removeprefix('Filling.'),e['module']+' '+e['line']) for e in endpoints]
assert len(expected)==99 and len(set(e['name'] for e in endpoints))==82
assert len(set((e['reference'],e['role']) for e in endpoints))==29
for row in rows(f/'manuscripts.tsv'):
    name = Path(row['path']).name
    lang = name[-6:-4]
    assert lang in ('en','es')
    text = (root/'01_manuscript'/name).read_bytes().decode()
    # DOI metadata, if present, lies on the date line. Reverse it before comparing prose.
    meta=json.loads(read(root/'PUBLICATION_INDEX.json'))
    if meta.get('doi'):
        suffix=r'\\\small\href{https://doi.org/'+meta['doi']+'}{DOI '+meta['doi']+r'}\\\href{'+meta['repository']+r'}{\nolinkurl{'+meta['repository']+'}}'
        assert text.count(suffix)==1
        text=text.replace(suffix,'')
    # Reverse only the reviewed PL insertions, retaining the earlier research comparison.
    lines = text.splitlines(keepends=True)
    for entry in reversed(json.loads(read(v/'PL_EDITS.json'))[name]):
        a,b=entry['start'],entry['stop']
        assert lines[a:b]==entry['replacement']
        lines[a:b]=entry['previous']
    text=''.join(lines)
    original=text.splitlines(keepends=True)
    for edit in reversed(patch[name]):
        a,b=edit['start'],edit['stop']
        assert sha(''.join(original[a:b]))==edit['edition_sha256'],(name,a,b)
        original[a:b]=edit['research']
    research=''.join(original)
    assert sha(research)==row['sha256'],name
    assert text.count(r'\section{')==research.count(r'\section{')==10
    # All numbered anchors keep their names. Check each original display,
    # allowing precisely the new notation and end punctuation.
    assert sorted(re.findall(r'\\label\{(.*?)\}',text))==sorted(re.findall(r'\\label\{(.*?)\}',research))
    def displays(t):
        t=re.sub(r"\\\\\[[0-9]+pt\]", "", t.split(r"\begin{document}",1)[1])
        return re.findall(r'\\\[.*?\\\]|\\begin\{equation\}.*?\\end\{equation\}',t,re.S)
    new=displays(text)
    original_displays=displays(research.replace('R(M,w)','E_1(M,w)').replace(" R=f'"," S=f'").replace(r"\alpha'R(i)=R(j)",r"\alpha'S(i)=S(j)").replace('floor{(M-109)/18}.','floor{(M-109)/18}').replace('691'+r'\,200J(g)'+'\n','691'+r'\,200J(g),'+ '\n'))
    assert sorted(new)==sorted(original_displays),name
    lean=read(f/'raw/statements.txt')
    for token in ('164794 * m + 326400','3312 * m + 6400','1196800','988768 * m','30192000','36 * g ≤ 167 * (L - 3 * g) + 7','16 * g ≤ 5 * L','S < 195 * L','g ≤ 6799 * Filling.Width.incidenceWidth','g < 3400 *'):
        assert token in lean,token
    for doc in (text,read(root/'05_formalization'/('companion-'+lang+'.tex'))):
        compact=doc.replace(r'\,','').replace(' ','')
        for token in ('164794','326400','1958400','9396','3312','6400','1196800','988768','30192000',r'36g\le167(L-3g)+7','S<195L','6799k','3400'):
            assert token in compact,(lang,token)
    assert 'R(M,w)' not in text
    for token in ('E_1(M,w)',r'\(6e\le E\)',r'\(4e<E+1\)',r'\(h\ge257\)',r'\(h\ge624\)','10.1016/j.ejc.2018.02.030'):
        assert token in text,token
    pattern=r'\\begin\{(theorem|lemma|proposition|definition|corollary|problem|remark|proof|equation|table|figure|thebibliography)\}.*?\\end\{\1\}|\\\[.*?\\\]'
    for j,m in enumerate(re.finditer(pattern,research,re.S)):
        protected.append((lang+str(j+1),m[1] or 'display',sha(m[0])))
    extra={r[4].removeprefix('Filling.'): r[1]+' '+r[2] for r in
           (line.split('\t') for line in read(f.parent/'R327/check/census.tsv').splitlines()) if r[0]=='DECL'}
    add=['Queue.Shell.history327','Queue.Shell.layers327','Handle.from_fixed_ball327',
         'Seams327.productChart','sheetChart327','fullSkin327','Triples.boundaryCopy327',
         'Triples.physical327','Final.direct327','Final.minima_and_width']
    targets=expected+[(n,extra[n]) for n in add]
    ledger = read(root/'06_proof_ledger'/('ledger-'+lang+'.tex'))
    entries = re.findall(r'\\texttt\{([^}]+)\} \\quad \\texttt\{([^}]+)\}',ledger.replace(r'\_','_'))
    assert entries==targets,(lang,len(entries))
    md = read(root/'06_proof_ledger'/('ledger-'+lang+'.md'))
    assert re.findall(r'\x60([^\x60]+)\x60 · \x60([^\x60]+)\x60',md)==targets,lang
    print('PASS',name,'recovered',row['sha256'],'and checked the displays, constants, editorial patch and 109 ledger entries.')
assert protected==[(e['id'],e['type'],e['sha256']) for e in rows(v/'protected.tsv')]
assert len(protected)==140
print('PASS. 140 protected blocks. Both ledgers follow the 29 groups of the R326 index and ten R327 locations.')
