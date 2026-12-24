# Genereaza tests/re_python.rs: cazuri (tipar, steaguri, text) cu rezultatul lui Python `re.sub` / `re.findall` /
# `re.fullmatch` si al lui `html.unescape`, ca motorul nostru sa fie tinut la fel. Textele sunt scrise de noi.
# Scris de sesiunea biblioteca, 25 dec 2026. Rulare: python3 -I gen/teste_re.py > tests/re_python.rs
import re, html
def lit(s): return '"'+''.join('\\u{%X}'%ord(c) if ord(c)>126 or c in '"\\' or ord(c)<32 else c for c in s)+'"'
F={0:'0',re.I:'I',re.M:'M',re.S:'S',re.S|re.I:'S | I'}
SUB=[ # (tipar, steaguri, inlocuire, text)
 (r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',0,r'\1','See [[Paris|the city]] and [[London]]; [[a|b|c]] x'),
 (r'<!--.*?-->',re.S,'','a<!-- x\ny -->b<!--z-->c'),
 (r'(?m)^==([^=].*?)==\s*$',0,r'<\1>','x\n== A ==\n\nbody\n==B==  \n=== C ===\n'),
 (r'(?m)([ \t]*(--+|—|–|←|→|¦|\+|\(|\x01))+[ \t]*$',0,'','text --\nmore ← → \nok (\nkeep - x\n'),
 (r"'''?",0,'',"'''bold''' and ''it'' and 'q'"),
 (r'\b(?:\d{1,3}\.){3}\d{1,3}\b',0,'IP','from 192.168.0.1, not 1.2.3.4.5 or 999.1.1'),
 (r'\b(?:[0-9A-Fa-f]{1,4}:){4,7}[0-9A-Fa-f]{1,4}\b',0,'IP6','2001:db8:0:0:1:2 and 1:2:3'),
 (r'(?m)^(.*?\S)[ \t]+[-–—]{1,2}[ \t]?([A-Z][\w\'’.-]{1,25}(?: [A-Z][\w\'’.-]{1,25})?)\.?[ \t]*$',0,r'\1|\2',
  'I think it works fine here. – Jane Doe\nshort - Bob\nno sign here\n'),
 (r'</?(?:span|div|b|small)\b[^>]*>',re.I,'','<SPAN class=x>a</span> <b>b</B> <bold> a < b'),
 (r'(Anonymous|anon)',re.I,'_','ANONYMOUS anon Anonymity'),
 (r'\bsays\s*:\s*$',re.I,'#','He SAYS : \nshe says:'),
 (r'x*',0,'-','abxd'),
 (r'a|ab|abc',0,'#','abcab'),
 (r'\d+',0,'#','٣٤ and 12 and ²'),
 (r'\w+',0,'#','naïve café_1 ß—x'),
 (r'\s+',0,'_','a\u00a0b\u2003c\u200bd\x1ce'),
 (r'[.!?](\s|$)',0,'#','One. Two!Three? End.'),
 (r'.{0,3}x',0,'#','aaaaax'),
 (r'a{2}',0,'#','aaaaa'),
 (r'\[?https?://\S+',0,'\x01','see [http://a.b/c?d x] and https://e.f'),
 (r'(?:[ \t]*\x01)+[ \t]*([,.;:!?])',0,r'\1','word \x01 \x01 , next\x01.'),
 (r'\bk\b',re.I,'#','K \u212a k'),
 (r'(a)|b',0,r'[\1]','ab'),
 (r'(?m)$',0,'#','a\nb\n'),
 (r'$',0,'#','a\nb\n'),
 (r'^',0,'#','a\nb'),
]
FULL=[(r'(Anonymous|anon)[ ,.]*.*\d{4}.*',re.I,'anon, 12 May 2009'),(r'(Anonymous|anon)[ ,.]*.*\d{4}.*',re.I,'anonymous'),
      (r'["“].{0,}["”]\.?',0,'"quoted text".'),(r'["“].{0,}["”]\.?',0,'"no end'),(r'a|ab',0,'ab')]
UN=['&amp;lt; &mdash; &#8212; &#x2014; &copy &notit; &amp &#0; &#128; &#xD800; &bogus; &#; &lt&gt; &ampx &AMP;',
    'no entities', '&#999999999999; &frac12;x &NotNestedLessLess;']
print('// Generat de `gen/teste_re.py` (Python). Nu se scrie de mana.')
print('use curata_refdesk::re::{Re, I, M, S};\nuse curata_refdesk::unescape;\n#[allow(unused_imports)]\nuse curata_refdesk::re;')
print('fn sub(p: &str, f: u8, r: &str, t: &str) -> String { let v: Vec<char> = t.chars().collect(); Re::cu(p, f).inlocuieste(&v, r).into_iter().collect() }')
print('#[test]\nfn sub_ca_python() {\n    let _ = (I, M, S);')
for p,f,r,t in SUB:
    print('    assert_eq!(sub(%s, %s, %s, %s), %s);'%(lit(p),F[f],lit(r),lit(t),lit(re.sub(p,r,t,flags=f))))
print('}\n#[test]\nfn fullmatch_ca_python() {')
for p,f,t in FULL:
    v: bool = re.fullmatch(p,t,flags=f) is not None
    print('    assert_eq!(Re::cu(%s, %s).tot(&%s.chars().collect::<Vec<_>>()), %s);'%(lit(p),F[f],lit(t),'true' if v else 'false'))
print('}\n#[test]\nfn unescape_ca_python() {')
for t in UN: print('    assert_eq!(unescape(%s), %s);'%(lit(t),lit(html.unescape(t))))
print('}')
