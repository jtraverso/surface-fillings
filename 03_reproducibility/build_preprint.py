"""Rebuild the six preprint PDFs in isolated directories and refresh their reading copies."""
import hashlib, re, subprocess, json, tempfile
from pathlib import Path
import fitz

root=Path(__file__).resolve().parents[1]
out=root/'02_validation/v1.0'
def read(p):return p.read_text(encoding='utf-8')
def markdown(path,aux):
    s=read(path)
    es=path.stem.endswith('-es')
    lang=path.stem[-2:]
    t=re.search(r'\\hypersetup\{pdftitle=\{(.*?)\},pdflang=',s).group(1)
    labels=dict(re.findall(r'\\newlabel\{(.*?)\}\{\{([^}]+)\}',aux))
    cites=dict(re.findall(r'\\bibcite\{(.+?)\}\{(\d+)\}',aux))
    s=s.split(r'\maketitle',1)[1].split(r'\end{document}')[0]
    s=s.replace(r'\raggedright','').replace(r'\rm stop',r'\mathrm{stop}').replace('--','–')
    s=s.replace(r'\Needspace{7\baselineskip}','').replace(r'\par'+'\n','\n\n')
    # Keep counters for captions and unreferenced sections as well as labels.
    counts={'table':0,'figure':0}
    def caption(m):
        k=m[1]
        counts[k]+=1
        label={'table':'Tabla' if es else 'Table','figure':'Figura' if es else 'Figure'}[k]
        return m[0].replace(r'\caption{','\n**'+label+' '+str(counts[k])+'.** '+r'\caption{')
    s=re.sub(r'\\begin\{(figure|table)\}.*?\\caption\{[^\n]+',caption,s,flags=re.S)
    s=re.sub(r'\\(?:eq)?ref\{(.*?)\}',lambda m:('('+labels[m[1]]+')' if 'eqref' in m[0] else labels[m[1]]),s)
    s=re.sub(r'\\cite(?:\[([^]]+)\])?\{(.*?)\}',lambda m:'['+cites[m[2]]+(', '+m[1] if m[1] else '')+']',s)
    s=s.replace(r'\begin{abstract}', '## '+('Resumen' if es else 'Abstract')).replace(r'\end{abstract}','')
    s=re.sub(r'\\begin\{enumerate\}|\\end\{enumerate\}|\\begin\{description\}|\\end\{description\}|\\noindent|\\clearpage|\\small\b|\\begingroup|\\endgroup','',s)
    s=re.sub(r'\\item\[([^]]+)\]',r'- **\1** ',s).replace(r'\item ', '1. ')
    s=re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}',f'![{"Pared" if es else "Wall"}](wall-{lang}.png)',s,flags=re.S)
    s=re.sub(r'\\(?:begin|end)\{(?:table|figure)\}(\[.*?\])?|\\centering','',s)
    def table(m):
        rows=[l.strip().removesuffix('\\\\').strip() for l in m[1].splitlines() if '&' in l]
        rows=[l.replace('|',r'\vert ').replace('&','|') for l in rows]
        return '\n\n'+'\n'.join(['| '+rows[0]+' |','|'+' --- |'*(1+rows[0].count('|'))]+['| '+l+' |' for l in rows[1:]])+'\n'
    s=re.sub(r'\\begin\{tabular\}[^\n]*\n(.*?)\\end\{tabular\}',table,s,flags=re.S)
    s=re.sub(r'\\caption\{([^\n]*)\}',r'\1',s)
    s=re.sub(r'\\begin\{thebibliography\}\{\d+\}',r'## '+('Referencias' if es else 'References'),s).replace(r'\end{thebibliography}','')
    s=re.sub(r'\\bibitem\{(.*?)\}',lambda m:'**['+cites[m[1]]+']**',s)
    s=re.sub(r'\\href\{([^}]+)\}\{(.+)\}\.',lambda m:'['+m[2]+']('+m[1]+').',s)
    s=re.sub(r'\\href\{([^}]+)\}\{([^{}]+)\}',lambda m:'['+m[2]+']('+m[1]+')',s)
    for a,b in [('texttt',chr(96)),('textbf','**'),('emph','*')]:
        s=re.sub(r'\\'+a+r'\{([^}]*)\}',lambda m:b+m[1].replace(r'\_','_')+b,s)
    s=s.replace("\\'E.",'É.').replace("Verdi\\"+chr(96)+"ere",'Verdière')
    s=re.sub(r'\\paragraph\{([^}]+)\}',r'\n**\1**\n',s)
    section=subsection=0
    def sec(m):
        nonlocal section,subsection
        sub=m[1]=='subsection'
        number=''
        if not m[2]:
            if sub:subsection+=1
            else:section+=1;subsection=0
            number=str(section)+('.'+str(subsection) if sub else '')
            if m[4] and labels[m[4]]!=number:raise ValueError(m[4])
        return '\n'+('### ' if sub else '## ')+(number+' ' if number else '')+m[3]+'\n'
    s=re.sub(r'\\(section|subsection)(\*?)\{(.+?)\}(?:\\label\{([^}]+)\})?\s*\n',sec,s)
    terms=['theorem','lemma','corollary','proposition','definition','problem','proof','remark']
    names=['Teorema','Lema','Corolario','Proposición','Definición','Problema','Demostración','Observación'] if es else [x.title() for x in terms]
    for e,name in zip(terms,names):
        def title(m):
            return '\n**'+(('' if m[1] else name) if e=='proof' else name+' '+labels.get(m[2],('5.2' if e=='remark' else '10.1')))+(' · ' if m[1] and e!='proof' else '')+(m[1] or '')+'**\n'
        s=re.sub(r'\\begin\{'+e+r'\}(?:\[([^]]+)\])?(?:\\label\{([^}]+)\})?',title,s).replace('\\end{'+e+'}','\n\n□\n\n' if e=='proof' else '\n')
    s=re.sub(r'\\begin\{equation\}\\label\{(.*?)\}(.+?)\\end\{equation\}',lambda m:'\\['+m[2].rstrip()+r'\tag{'+labels[m[1]]+'}\n\\]',s,flags=re.S)
    s=s.replace(r'\begin{align*}',r'\[\begin{aligned}').replace(r'\end{align*}',r'\end{aligned}\]')
    s=re.sub(r'\\label\{[^}]+\}','',s)
    s=s.replace(r'\(','$').replace(r'\)','$').replace(r'\[','\n$$\n').replace(r'\]','\n$$\n')
    s=s.replace('~',' ').replace(r'\ceil m',r'\lceil m\rceil').replace(r'57K20. \quad','57K20.')
    s=s.replace(r'\toprule', '').replace(r'\midrule','').replace(r'\bottomrule','').replace('@{}','')
    for a,b in {'F':r'\mathbb{F}_2','cost':r'\mathcal{B}','tets':r'\mathcal T','X':r'\mathcal{X}','bb':r'\beta','eps':r'\varepsilon','sd':r'\operatorname{sd}'}.items():
        s=re.sub(r'\\'+a+r'(?![a-zA-Z])',lambda m:b,s)
    for a,left,right in [('ceil',r'\lceil',r'\rceil'),('floor',r'\lfloor',r'\rfloor'),('card',r'\lvert',r'\rvert')]:
        s=re.sub(r'\\'+a+r'\{((?:[^{}]|\{[^{}]*\})*)\}',lambda m:left+' '+m[1]+right+' ',s)
    s=re.sub(r'\$\$\n+','$$\n',s)
    s=re.sub(r'\n\n+\$\$\n','\n$$\n',s)
    s=re.sub(r'\n\s*\n\s*\n','\n\n',s)
    s=s.replace(chr(96)+r' \quad '+chr(96),chr(96)+' · '+chr(96))
    title=('# '+t+'\n\nJuan Pablo Traverso Gianini · Preprint 1.0 · '+('31 de diciembre de 2026' if es else 'December 31, 2026')+'\n\n')
    source=read(path)
    doi=re.search(r'\\href\{https://doi.org/(10\.5281/zenodo\.\d+)\}',source)
    if doi:
        value=doi[1]
        title+='[DOI '+value+'](https://doi.org/'+value+') · [GitHub](https://github.com/jtraverso/surface-fillings)\n\n'
    title+=('Investigador independiente, Santiago, Chile' if es else 'Independent researcher, Santiago, Chile')+' · [jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)\n\n'
    intro=('El PDF conserva la composición de las fórmulas y la numeración original.' if es else 'Use the PDF for the original typesetting and equation numbering.')
    if re.search(r'\\(?:X(?![a-zA-Z])|raggedright|rm\b|Needspace|ceil\b|floor\b|card\b)',s):
        raise ValueError('unexpanded macro in '+path.name)
    if path.stem.startswith('fillings'):
        if s.count('□')!=read(path).count(r'\end{proof}') or '## 10 ' not in s or counts!={'table':3,'figure':1}:
            raise ValueError('proof marks or counters in '+path.name)
    s=re.sub(r'[ \t]+\n','\n',s)
    base='https://github.com/jtraverso/surface-fillings/blob/main/'+path.parent.name+'/' if doi else ''
    path.with_suffix('.md').write_text(title+'[PDF]('+base+path.stem+'.pdf) · [LaTeX]('+base+path.name+') · '+intro+'\n\n'+s.strip()+'\n',encoding='utf-8')
def pdf_count_check(tmp,key,output):
    return output.count(b'This is XeTeX')
def build(path):
    key=path.stem
    with tempfile.TemporaryDirectory() as tmp:
        run=subprocess.run(['latexmk','-xelatex','-halt-on-error','-interaction=nonstopmode','-outdir='+tmp,path.name],cwd=path.parent,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if run.returncode:raise ValueError(run.stdout[-1600:])
        tmp=Path(tmp)
        log=read(tmp/(key+'.log'))
        if not re.search(r'Output written on (?:[^ ]*/)?'+re.escape(key)+r'\.(?:pdf|xdv)',log) or pdf_count_check(tmp,key,run.stdout)<2: raise ValueError(key+' compilation record')
        if re.search(r'Overfull|LaTeX Warning:|Missing character|undefined references|undefined citations|multiply defined|Package .* Warning:',log):raise ValueError(key+' TeX warning '+str([l for l in log.splitlines() if 'Warning' in l or 'Overfull' in l or 'Missing character' in l]))
        pdf=tmp/(key+'.pdf')
        doc=fitz.open(pdf)
        aux=read(tmp/(key+'.aux'))
        if key.startswith('fillings-'):
            es=key.endswith('-es')
            for page in doc:
                l=page.search_for('fila inferior, cinco' if es else 'lower row, five')
                h=page.search_for('lado superior, tres' if es else 'upper side, three')
                if l and h:
                    page.get_pixmap(matrix=fitz.Matrix(3,3),clip=fitz.Rect(120,h[0].y0-5,480,l[0].y1+6)).save(path.parent/('wall-'+key[-2:]+'.png'))
                    break
            else: raise ValueError(key+' wall')
        markdown(path,aux)
        path.with_suffix('.pdf').write_bytes(pdf.read_bytes())
        record=dict(stem=key,pages=len(doc),labels=re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}',aux),engine='XeLaTeX',passes=pdf_count_check(tmp,key,run.stdout),log_output=key+'.pdf',log_sha256=hashlib.sha256((tmp/(key+'.log')).read_bytes()).hexdigest(),markdown_sha256=hashlib.sha256(path.with_suffix('.md').read_bytes()).hexdigest(),tex_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),warnings=[])
        (out/(key+'.build.json')).write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
        print('PASS',key,len(doc),'pages',flush=True)
if __name__=='__main__':
    for f in sorted(root.glob('0*/*.tex')):build(f)
