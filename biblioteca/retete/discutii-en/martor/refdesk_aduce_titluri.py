# Martor: aduce paginile Reference desk date pe nume (de ex. cele 10 ale probei a treia, rafturi/discutii.md par. 3c),
# doar bucata bz2 a fiecareia (Range ~4 MB), pauza 2 s. Cere refdesk_index.txt (de la refdesk_index.sh).
# Rulare: python3 -I refdesk_aduce_titluri.py <dosar> <iesire.json> "Humanities/2010 September 20" ...
import re,bz2,urllib.request,json,time,sys
D=sys.argv[1].rstrip('/')+'/'; want=set(sys.argv[3:])
UA='biblioteca-kronos/0.1 (adriancu91@users.noreply.github.com)'
found={}
for line in open(D+'refdesk_index.txt',encoding='utf-8'):
    f,rest=line.rstrip('\n').split('\t',1)
    off,pid,title=rest.split(':',2)
    m=re.match(r'Wikipedia:Reference desk/Archives/(.+)$',title)
    if m and m.group(1) in want: found[m.group(1)]=(f,int(off),int(pid),title)
print('gasite:',len(found),'din',len(want),file=sys.stderr)
out={}
for k,(f,off,pid,title) in sorted(found.items()):
    data=f.replace('-index','').replace('.txt-','.xml-')
    u='https://dumps.wikimedia.org/enwiki/20261201/'+data
    req=urllib.request.Request(u,headers={'User-Agent':UA,'Range':'bytes=%d-%d'%(off,off+4*1024*1024)})
    raw=urllib.request.urlopen(req,timeout=90).read()
    x=bz2.BZ2Decompressor().decompress(raw).decode('utf8','replace')
    for pg in re.findall(r'<page>.*?</page>',x,re.S):
        if '<id>%d</id>'%pid in pg:
            out[title]=re.search(r'<text[^>]*>(.*?)</text>',pg,re.S).group(1); print(title,len(out[title].encode()),file=sys.stderr)
    time.sleep(2)
json.dump(out,open(sys.argv[2],'w'))
