import re,json,collections
from pathlib import Path
from xml.etree import ElementTree as ET
pat=re.compile(r'(?:triangulat|simplicial|surface|manifold|bordis|cobordis|homolog|cycle|geometry|vertex degree|tetrahed).{0,130}(?:fillings?|fillab|bounds a|bounded geometry)|(?:fillings?|fillab|bounds a|bounded geometry).{0,130}(?:triangulat|simplicial|surface|manifold|bordis|cobordis|homolog|cycle|tetrahed)|(?:tree[ -]?width|separator).{0,120}(?:surfac|triangulat|manifold|complex|genus|random regular)|(?:surface|triangulat|manifold|genus).{0,120}tree[ -]?width|(?:pants decompos|cut graph|combinatorial systol|quantitative (?:PL|bord|homotop)|simplicial volume|bounded.degree triangul|bounded local complexity)',re.I)
c=collections.Counter();allids=set();hits={};broken=0
for f in sorted(Path('feeds/rss_data').glob('*/*.xml')):
 try:doc=ET.parse(f)
 except ET.ParseError:broken+=1;continue
 for it in doc.iter('item'):
  s=lambda k:it.findtext(k) or ''
  k=s('link').split('/')[-1];allids.add(k);c[f.parent.name]+=1
  title=s('title');a=s('description').replace('\n',' ')
  if pat.search(title+' '+a): hits[k]=[title,s('{http://purl.org/dc/elements/1.1/}creator'),a,str(f)]
from collections import Counter
import csv
from pathlib import Path
feed_ids=set(allids)
extra=json.loads(Path("daily/data/library.json").read_text(encoding="utf-8"))['papers']
for x in extra:
 k=x['id'];allids.add(k)
 if pat.search(x['title']+' '+x['abstract'].replace('\n',' ')):
    hits.setdefault(k,[x['title'],x['authors'],x['abstract'],'daily'])
specific=re.compile(r'(?:triangulat\w* (?:of (?:the )?)?(?:surface|sphere|2-sphere)|bounded (?:local )?(?:complexity|geometry|valence)|triangulated (?:3|three)-manifold|number of tetrahedra|quantitative (?:pl )?(?:co)?bordism|simplicial (?:fill|chain)|total (?:cut|pants) length|bounded.degree (?:triangul|fill)|(?:tree.?width|separator).{0,90}(?:manifold|triangulated surface|bounded.degree complex)|vertex load|homological filling|cobordism volume)',re.I)
with open('candidates.tsv','w',encoding='utf-8') as fh:
 w=csv.writer(fh,delimiter='\t',lineterminator='\n')
 w.writerow(['arXiv','screen','title'])
 for k,(t,b,a,f) in sorted(hits.items()):
    w.writerow([k,'close' if specific.search(t+' '+a) else 'wide',' '.join(t.split())])
Path('summary.json').write_text(json.dumps(dict(feeds=c,xml_files=len(list(Path('feeds/rss_data').glob('*/*.xml'))),unreadable=broken,unique_feed_ids=len(feed_ids),other_records=len(extra),union=len(allids),candidates=len(hits)),indent=2)+'\n',encoding='utf-8')
