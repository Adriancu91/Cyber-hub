import json,random,re,html,time,urllib.request,datetime,collections,sys
d=json.load(open('/tmp/proba-b5/peps.json'))
def yr(s):
    for f in ('%d-%b-%Y','%Y-%m-%d'):
        try: return datetime.datetime.strptime(s.strip(),f).year
        except: pass
    return None
ys=collections.Counter((yr(v['created']) or 0)<2023 for v in d.values()); print('create<2023:',ys)
pre=[k for k,v in d.items() if (yr(v['created']) or 9999)<2023]
random.seed(20261224); s=random.sample(pre,30)
out=collections.Counter(); tot=0
for k in s:
    u=d[k]['url']; req=urllib.request.Request(u,headers={'User-Agent':'biblioteca-kronos/0.1 (adriancu91@users.noreply.github.com)'})
    t=urllib.request.urlopen(req,timeout=20).read().decode('utf8','replace')
    m=re.search(r'<section id="copyright">(.*?)</section>',t,re.S)
    c=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',m.group(1)))).strip() if m else 'FARA SECTIUNE'
    body=re.search(r'<section id="pep-content">(.*)</main>',t,re.S); w=len(re.sub(r'<[^>]+>',' ',body.group(1)).split()) if body else 0
    tot+=w
    cat='PD/CC0' if re.search(r'public domain|CC0',c,re.I) else 'ALTA'
    out[cat]+=1; print(k, d[k]['status'], d[k]['created'], w, cat, c[:120]); time.sleep(1)
print(out, 'cuvinte in proba', tot)
