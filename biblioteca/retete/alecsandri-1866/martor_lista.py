"""Martorul care scrie `alecsandri_1866.jsonl` (sesiunea biblioteca, 26 dec 2026; licența MIT). Doar Python standard.
Regula (rafturi/wikisource-ro.md §9): din arhiva rowikisource-20261201, pagina „Autor:Vasile Alecsandri”, secțiunea de
nivel 2 „Poezii populare ale românilor (1866)” (până la următorul titlu de nivel 2): țintele legăturilor [[…]] (fără ce e
după | sau #). O țintă care e pagină de dezambiguizare ({{dezambig}}) se înlocuiește cu intrările ei care scriu
„de [[Autor:Vasile Alecsandri”. Din tv/texte.jsonl (rețeta wikisource-ro, pasul 2) se iau rândurile cu titlul printre
ținte și regula_70 = neclar (orice motiv: 192 sunt „fără nume și fără an”, unul are drept „autor” nota „culeasă din
popor”); cele care intră deja sunt pe raft.
Folosire: python3 -I martor_lista.py <arhiva.xml.bz2> <tv/texte.jsonl> > alecsandri_1866.jsonl"""
import bz2, json, re, sys
import xml.etree.ElementTree as ET

def pagini(arhiva, titluri):
    out = {}
    for _, el in ET.iterparse(bz2.open(arhiva), events=('end',)):
        if el.tag.split('}')[-1] == 'page':
            t = el.find('{*}title').text
            if titluri is None or t in titluri:
                out[t] = el.find('{*}revision/{*}text').text or ''
            el.clear()
    return out

def tinte(wt):
    return [x.split('|')[0].split('#')[0].strip() for x in re.findall(r'\[\[([^\]]+)\]\]', wt)]

arhiva, texte = sys.argv[1], sys.argv[2]
toate = pagini(arhiva, None)
a = toate['Autor:Vasile Alecsandri']
i = a.index('==Poezii populare ale românilor (1866)==')
rest = a[i + 2:]
m = re.search(r'^==[^=]', rest, re.M)
sec = rest[:m.start()] if m else rest
ts = []
for t in tinte(sec):
    w = toate.get(t, '')
    if '{{dezambig' in w:
        for linie in w.splitlines():
            if 'de [[Autor:Vasile Alecsandri' in linie:
                ts.extend(tinte(linie)[:1])
    else:
        ts.append(t)
ts = set(ts)
for l in open(texte, encoding='utf-8'):
    o = json.loads(l)
    if o['title'] in ts and o['regula_70'] == 'neclar':
        print(json.dumps({'id': o['id'], 'title': o['title'], 'an_tiparire': 1866,
                          'sursa': 'Autor:Vasile Alecsandri, §Poezii populare ale românilor (1866)'}, ensure_ascii=False))
