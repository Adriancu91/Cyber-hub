import pickle,random,bz2,urllib.request,re,json,time,sys
arch=[a for a in pickle.load(open('/tmp/proba-b5/arch.pkl','rb')) if 2006<=a[5]<=2022]
random.seed(20261224); pick=random.sample(arch,10)
UA='biblioteca-kronos/0.1 (adriancu91@users.noreply.github.com)'
out={}
for f,off,pid,title,desk,y in pick:
    data=f.replace('-index','').replace('.txt-','.xml-')
    u='https://dumps.wikimedia.org/enwiki/20261201/'+data
    req=urllib.request.Request(u,headers={'User-Agent':UA,'Range':'bytes=%d-%d'%(off,off+4*1024*1024)})
    raw=urllib.request.urlopen(req,timeout=60).read()
    x=bz2.BZ2Decompressor().decompress(raw).decode('utf8','replace')
    for pg in re.findall(r'<page>.*?</page>',x,re.S):
        if '<id>%d</id>'%pid in pg:
            t=re.search(r'<text[^>]*>(.*?)</text>',pg,re.S).group(1)
            out[title]=t; print(title,len(t.encode()),file=sys.stderr)
    time.sleep(2)
json.dump(out,open('/tmp/proba-b5/refdesk_sample.json','w'))
