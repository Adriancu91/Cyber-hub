# Martor proba a doua Reference desk: alege 10 pagini zilnice de arhiva 2006-2022 (samanta 20261225),
# fara paginile probei intai; aduce doar bucata bz2 a fiecareia (Range ~4 MB), pauza 2 s.
import re,random,bz2,urllib.request,json,time,sys
D='/tmp/proba-b5b/'
MON='January February March April May June July August September October November December'.split()
P1={'Science/2006 August 12','Science/2017 February 16','Language/2007 March 23','Language/2009 July 13',
    'Language/2013 October 2','Language/2021 August 27','Humanities/2010 December 17',
    'Entertainment/2020 September 17','Entertainment/2021 August 1'}
arch=[]
for line in open(D+'refdesk_index.txt',encoding='utf-8'):
    f,rest=line.rstrip('\n').split('\t',1)
    off,pid,title=rest.split(':',2)
    m=re.match(r'Wikipedia:Reference desk/Archives/([A-Za-z]+)/(\d{4}) ([A-Z][a-z]+) (\d{1,2})$',title)
    if not m or m.group(3) not in MON: continue
    y=int(m.group(2)); key='%s/%s %s %s'%m.groups()
    if 2006<=y<=2022 and key not in P1: arch.append((f,int(off),int(pid),title,m.group(1),y))
print('pagini zilnice 2006-2022 (fara proba 1):',len(arch),file=sys.stderr)
random.seed(20261225); pick=random.sample(sorted(arch),10)
UA='biblioteca-kronos/0.1 (adriancu91@users.noreply.github.com)'
out={}
for f,off,pid,title,desk,y in pick:
    data=f.replace('-index','').replace('.txt-','.xml-')
    u='https://dumps.wikimedia.org/enwiki/20261201/'+data
    req=urllib.request.Request(u,headers={'User-Agent':UA,'Range':'bytes=%d-%d'%(off,off+4*1024*1024)})
    raw=urllib.request.urlopen(req,timeout=90).read()
    x=bz2.BZ2Decompressor().decompress(raw).decode('utf8','replace')
    for pg in re.findall(r'<page>.*?</page>',x,re.S):
        if '<id>%d</id>'%pid in pg:
            t=re.search(r'<text[^>]*>(.*?)</text>',pg,re.S).group(1)
            out[title]=t; print(title,len(t.encode()),file=sys.stderr)
    time.sleep(2)
json.dump(out,open(D+'refdesk_sample2.json','w'))
