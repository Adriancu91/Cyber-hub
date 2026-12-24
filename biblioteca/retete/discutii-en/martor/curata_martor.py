# Martor Python (doar pentru proba): scoate semnaturile si marcajul din firele de discutie.
import re
TS=r'\d{1,2}:\d{2}, \d{1,2} [A-Z][a-z]+ \d{4} \(UTC\)'
def curata(b):
    b=re.sub(r'<!--.*?-->','',b,flags=re.S)
    b=re.sub(r'<small[^>]*>.*?</small>','',b,flags=re.S)
    # semnatura: de la primul link spre User/User talk/Special:Contributions pana la marca de timp
    b=re.sub(r'[-–—~ ]*\[\[(User|User talk|Special:Contributions)[^\n]*?'+TS,'',b)
    b=re.sub(TS,'',b)
    b=re.sub(r'\{\{[^{}]*\}\}','',b); b=re.sub(r'\{\{[^{}]*\}\}','',b)
    b=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',b)
    b=re.sub(r'\[https?://\S+ ([^\]]+)\]',r'\1',b)
    b=re.sub(r'\[https?://\S+\]','[link]',b)
    b=re.sub(r'<[^>]+>','',b)
    b=re.sub(r"'''?","",b)
    b=re.sub(r'\n+','\n',b)
    return b.strip()
