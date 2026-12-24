# Martor (Reference desk, dupa I30): curatarea probei a treia (curata_proba3.py: regulile 1-8 + F1-F9) plus
# indreptarile F10-F14 scrise dupa proba a treia (rafturi/discutii.md par. 3d). Scris de sesiunea biblioteca, 25 dec 2026.
# F10 semnatura de mana cu o adresa IP intre acolade -> scoasa; orice adresa IP ramasa -> firul afara (R10, ca la sita)
# F11 semnul nostru "[link]" -> scos (si spatiul dinainte)
# F12 subtitlurile "=== ... ===" -> doar textul titlului, pe randul lui
# F13 textele-model ale barei de unelte ("Bold text", "Italic text", "Link title", "Headline text") -> scoase
# F14 semnatura de mana la capat de rand ("... text. - Nume" / "– Nume Prenume") -> scoasa, daca inainte sunt >= 4 cuvinte;
#     numele prins asa se inlocuieste si in restul firului cu <NUME>; o liniuta ramasa singura dupa punct ("latter.-") iese
# F15 notele de conflict de editare "(EC)", "(ECx2)", "(EC with <nume> ...)" -> scoase intregi (au nume de utilizator)
# Rulare: python3 -I curata_proba4.py <pagini.json> <proba.json> [samanta]
import re,json,random,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import curata_proba3 as P3
IP4=r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
IP6=r'\b(?:[0-9A-Fa-f]{1,4}:){4,7}[0-9A-Fa-f]{1,4}\b'
IP=re.compile(IP4+'|'+IP6)
MODEL=re.compile(r'\b(?:Bold text|Italic text|Link title|Headline text|Insert non-formatted text here)\b')
SEMN=re.compile(r"(?m)^(.*?\S)[ \t]+[-–—]{1,2}[ \t]?([A-Z][\w'’.-]{1,25}(?: [A-Z][\w'’.-]{1,25})?)\.?[ \t]*$")
def f10_14(c,stat):
    c=re.sub(r'[ \t]*\{[^{}\n]{0,80}(?:'+IP4+'|'+IP6+r')[^{}\n]{0,20}\}','',c);
    c=re.sub(r'[ \t]*\[link\]','',c)
    c=re.sub(r'(?m)^[ \t:*#]*=+[ \t]*(.*?)[ \t]*=+[ \t]*$',r'\1',c)
    c=MODEL.sub('',c)
    n15=len(re.findall(r'\((?:EC|ec)(?:x\d+)?\b[^()\n]{0,200}\)',c)); stat['ec_f15']+=n15
    c=re.sub(r'[ \t]*\((?:EC|ec)(?:x\d+)?\b[^()\n]{0,200}\)[ \t]*',' ',c)
    nume=set()
    def s(m):
        if len(re.findall(r"[A-Za-z0-9']+",m.group(1)))>=4: nume.add(m.group(2)); stat['semn_mana']+=1; return m.group(1)
        return m.group(0)
    c=SEMN.sub(s,c)
    c=re.sub(r'(?m)([.!?])[ \t]*-[ \t]*$',r'\1',c)
    for u in sorted(nume,key=len,reverse=True):
        if len(u)>=3 and re.search(r'\b'+re.escape(u)+r'\b',c):
            stat['nume_f14']+=len(re.findall(r'\b'+re.escape(u)+r'\b',c)); c=re.sub(r'\b'+re.escape(u)+r'\b','<NUME>',c)
    c='\n'.join(l for l in c.split('\n') if l.strip(' :*#\t'))
    return c
if __name__=='__main__':
    S=json.load(open(sys.argv[1])); seed=int(sys.argv[3]) if len(sys.argv)>3 else 20261225
    allt=[]
    for title,page in S.items():
        desk=title.split('/')[2]; U,fs=P3.fire(page)
        for i,(h,b) in enumerate(fs,1): allt.append((title,desk,i,h,b,U))
    rez=[]
    from collections import Counter
    tot=Counter()
    for title,desk,i,h,b,U in allt:
        c,m,st,nu=P3.judeca(h,b,desk,U)
        stat=Counter(); c=f10_14(c,stat); tot+=stat
        if IP.search(c): m=m+['R10-IP']
        rez.append((title,i,h,c,m,st,nu+stat['nume_f14']))
    keep=[r for r in rez if not r[4]]
    print('fire:',len(rez),'opriti:',Counter(x for r in rez for x in r[4]),file=sys.stderr)
    print('trec:',len(keep),'cuvinte',sum(P3.words(r[3]) for r in keep),'| F14 semnaturi:',tot['semn_mana'],'nume:',tot['nume_f14'],'EC:',tot['ec_f15'],file=sys.stderr)
    random.seed(seed); pick=random.sample(keep,min(30,len(keep)))
    json.dump([dict(pagina=r[0],sectiune=r[1],titlu=r[2],text=r[3],nume=r[6]) for r in pick],open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
