# Martor: alege N pagini de arhiva Reference desk (forma din RETETA-REFDESK A1, anul <= 2022), fara paginile date in
# fisierul de excluderi, cu o samanta data, si aduce bucata bz2 a fiecareia (Range ~4 MB, pauza 2 s). Pentru comparatia
# Rust <-> martor (nu e o proba de citit). Scris de sesiunea biblioteca, 25 dec 2026.
# Rulare: python3 -I refdesk_alege_paritate.py <dosar> <iesire.json> <samanta> <N> [excluderi.txt]
import re,random,bz2,urllib.request,json,time,sys
D=sys.argv[1].rstrip('/')+'/'; seed=int(sys.argv[3]); N=int(sys.argv[4])
EX=set(l.strip() for l in open(sys.argv[5])) if len(sys.argv)>5 else set()
MON='January February March April May June July August September October November December'.split()
A=re.compile(r'^Wikipedia:Reference desk/Archives/([^/]+)/(\d{4}) ([A-Z][a-z]+)( \d{1,2})?$')
arch=[]
for line in open(D+'refdesk_index.txt',encoding='utf-8'):
    f,rest=line.rstrip('\n').split('\t',1); off,pid,title=rest.split(':',2)
    m=A.match(title)
    if not m or m.group(3) not in MON or int(m.group(2))>2022: continue
    if title.split('Archives/',1)[1] in EX: continue
    arch.append((f,int(off),int(pid),title))
print('pagini:',len(arch),file=sys.stderr)
random.seed(seed); pick=random.sample(sorted(arch),N)
UA='biblioteca-kronos/0.1 (adriancu91@users.noreply.github.com)'
out={}
for f,off,pid,title in pick:
    u='https://dumps.wikimedia.org/enwiki/20261201/'+f.replace('-index','').replace('.txt-','.xml-')
    req=urllib.request.Request(u,headers={'User-Agent':UA,'Range':'bytes=%d-%d'%(off,off+4*1024*1024)})
    x=bz2.BZ2Decompressor().decompress(urllib.request.urlopen(req,timeout=90).read()).decode('utf8','replace')
    for pg in re.findall(r'<page>.*?</page>',x,re.S):
        if '<id>%d</id>'%pid in pg: out[title]=re.search(r'<text[^>]*>(.*?)</text>',pg,re.S).group(1); print(title,len(out[title]),file=sys.stderr)
    time.sleep(2)
json.dump(out,open(sys.argv[2],'w'))
