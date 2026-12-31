"""Resolve the two companions' printed identifiers against the sealed Lean project."""
import csv
import re
import zipfile
from pathlib import Path

base = Path(__file__).resolve().parents[1] / '05_formalization'
frozen = base / 'R326'

def read(path):
    return path.read_text(encoding='utf-8')

def rows(name):
    return list(csv.DictReader(read(frozen / name).splitlines(), delimiter='\t'))

def handles(lang):
    tags = re.findall(r'\\texttt\{([^{}]+)\}', read(base / f'companion-{lang}.tex'))
    return [t.replace(r'\_', '_') for t in tags]

def ensure(condition, detail):
    if not condition:
        raise ValueError(detail)

def location(row):
    if row.get('extension'): return 'R327/'+row['module']+'.lean:'+row['line']
    return 'src/' + row['module'].replace('.', '/') + '.lean:' + row['line']

def main():
    ids = handles('en')
    ensure(ids == handles('es'), 'Companion identifiers differ between languages')
    for lang in ('en', 'es'):
        md = read(base / f'companion-{lang}.md').split('## 1 ', 1)[-1]
        ensure(re.findall(r'\x60([^\x60]+)\x60', md) == ids, 'Markdown mismatch: ' + lang)
    endpoints = rows('endpoints.tsv')
    table = re.findall(r'^\| \x60([^\x60]+)\x60 \| \x60([^\x60]+)\x60 \|$', read(base / 'INDEX.md'), re.M)
    ensure(table == [(e['name'], location(e)) for e in endpoints], 'Stale formalization index')
    names = {r['name']: r for r in rows('audit/declarations.tsv') if int(r['line'])}
    for e in endpoints:
        ensure(location(names[e['name']]) == location(e), e)
    path = frozen / 'surface-fillings-lean-R326.zip'
    with zipfile.ZipFile(path) as z:
        def archive(p):
            return z.read(path.stem + '/' + p).decode('utf-8')
        modules = set(archive('modules.txt').splitlines())
        visited = set()
        todo = ['Final326']
        while todo:
            mod = todo.pop()
            if mod in visited:
                continue
            visited.add(mod)
            src = archive('src/' + mod.replace('.', '/') + '.lean')
            deps = re.findall(r'^(?:public )?import\s+([\w.]+)', src, re.M)
            todo.extend(x for x in deps if x in modules)
        ensure('Audit326' not in visited, 'Audit root imported by theorem root')
        for e in endpoints:
            ensure(e['module'] in visited, e)
        ensure('c55e6e786f49' in archive('FREEZE.json'), 'Mathlib revision')
    for mod in read(base/'R327/modules.txt').splitlines():
        modules.add(mod)
    for line in read(base/'R327/check/census.tsv').splitlines():
        r=line.split('\t')
        if r[0]=='DECL' and int(r[2]):
            names[r[4]]=dict(name=r[4],module=r[1],line=r[2],extension=True)
    todo=['AuditPL']
    while todo:
        mod=todo.pop()
        if mod in visited: continue
        visited.add(mod)
        for dep in re.findall(r'^import\s+([\w.]+)', read(base/'R327'/(mod+'.lean')),re.M):
            if dep in modules and dep not in visited: todo.append(dep)
    ensure(all(m in visited for m in read(base/'R327/modules.txt').splitlines()),'AuditPL closure')
    # Explicitly recognize commands, metadata, syntax, and the namespace reference.
    other = {'Filling.', 'Quotient F.shape', 'FirstMesh', 'c55e6e786f49', 'propext',
             'Classical.choice', 'Quot.sound', 'python3 verify_freeze.py',
             'check/full.json', 'raw/statements.txt', 'bash replay.sh'}
    ensure(other <= set(ids), 'Update non-declaration references')
    declarations, files = [], []
    for tag in sorted(set(ids) - other):
        if tag in modules or 'Filling.' + tag in modules:
            files.append(tag if tag in modules else 'Filling.' + tag)
            continue
        matches = [n for n in names if n == tag or n.endswith('.' + tag)]
        ensure(len(matches) == 1, (tag, matches))
        row = names[matches[0]]
        ensure(row['module'] in visited, row)
        declarations.append((tag, row['name'], location(row)))
    print('PASS matching identifiers in both companions:', len(ids), 'occurrences each')
    print('PASS formalization index:', len(table), 'rows,', len(set(table)), 'distinct locations')
    print('PASS base endpoints through Final326 and extension through AuditPL')
    print('Module references:', ', '.join(files))
    print('Distinct declaration references:', len(declarations))
    print('printed\tLean name\tarchive location')
    for entry in declarations:
        print(*entry, sep='\t')

if __name__ == '__main__':
    main()

