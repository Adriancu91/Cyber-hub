# Genereaza src/tabele.rs: clasele \w \d \s ale lui Python `re` (din baza Unicode a interpretorului) si lista entitatilor
# HTML5 (standardul WHATWG, cum o tine modulul html al lui Python), ca programul Rust sa se poarte la fel ca martorul.
# Doar date, nicio logica. Scris de sesiunea biblioteca, 25 dec 2026. Rulare: python3 -I gen/tabele.py > src/tabele.rs
import sys, unicodedata, html, html.entities as E
def ranges(f):
    r=[];s=None
    for c in range(0x110000):
        ok=f(chr(c))
        if ok and s is None: s=c
        if not ok and s is not None: r.append((s,c-1)); s=None
    if s is not None: r.append((s,0x10ffff))
    return r
def emit(name,rs):
    print('pub const %s: &[(u32, u32)] = &['%name)
    for i in range(0,len(rs),6): print('    '+' '.join('(0x%X, 0x%X),'%x for x in rs[i:i+6]))
    print('];')
def lit(s): return '"'+''.join('\\u{%X}'%ord(ch) if ord(ch)>126 or ch in '"\\' or ord(ch)<32 else ch for ch in s)+'"'
print('//! Generat de `gen/tabele.py` (Python %s, Unicode %s). Nu se scrie de mana.'%(sys.version.split()[0],unicodedata.unidata_version))
emit('CUVANT',ranges(lambda c:c.isalnum() or c=='_'))
emit('CIFRA',ranges(lambda c:c.isdecimal()))
emit('SPATIU',ranges(lambda c:c.isspace()))
ents=sorted(E.html5.items())
print('/// Entitatile HTML5, ordonate (numele fara `&`, cu `;` unde il cere standardul).')
print('pub const ENTITATI: &[(&str, &str)] = &[')
for k,v in ents: print('    (%s, %s),'%(lit(k),lit(v)))
print('];')
inv=sorted(html._invalid_charrefs.items())
print('/// Referintele numerice inlocuite (HTML5, „numeric character reference end state”).')
print('pub const REF_INLOCUITE: &[(u32, u32)] = &['+' '.join('(0x%X, 0x%X),'%(k,ord(v)) for k,v in inv)+'];')
print('/// Punctele de cod care se scot cand apar ca referinta numerica.')
print('pub const REF_SCOASE: &[u32] = &['+' '.join('0x%X,'%c for c in sorted(html._invalid_codepoints))+'];')
