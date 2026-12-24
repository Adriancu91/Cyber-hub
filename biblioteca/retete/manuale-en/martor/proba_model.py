# Martor Python (doar pentru proba de 30 pe ModEL, B6, 24 dec 2026): scoate marcajul LaTeX grosier, numara cuvintele,
# citeste "Last update" si capitolele; cu al doilea argument tipareste cate doua paragrafe la intamplare (samanta 7).
# Rulare: python3 -I proba_model.py <dosar cu fisierele .latex> [x]. Scris de noi; nu e unealta rafturilor (aceea va fi in Rust).
import re,sys,os,random,glob
d=sys.argv[1]; random.seed(7)
def strip(t):
    t=re.sub(r'(?m)%.*$','',t)
    t=re.sub(r'\$\$.*?\$\$',' ',t,flags=re.S); t=re.sub(r'\$[^$]*\$',' FORMULA ',t)
    t=re.sub(r'\\begin\{(verbatim|tabular|code|lstlisting)\}.*?\\end\{\1\}',' ',t,flags=re.S)
    t=re.sub(r'\\(textbf|textit|emph|texttt|textsc)\{([^{}]*)\}',r'\2',t)
    t=re.sub(r'\\(chapter|section|subsection)\*?\{([^{}]*)\}',r'\n## \2\n',t)
    t=re.sub(r'\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?',' ',t); t=re.sub(r'[{}]',' ',t)
    return t
rows=[]
for f in sorted(glob.glob(d+'/*.latex')):
    t=open(f,encoding='utf-8',errors='replace').read()
    lu=re.search(r'Last update = ([^}]*)\}',t); cp=re.search(r'Copyright ([0-9-]+)',t)
    chaps=re.findall(r'\\chapter\{([^}]*)\}',t)
    s=strip(t); words=len(re.findall(r'[A-Za-z]{2,}',s))
    paras=[p.strip() for p in re.split(r'\n\s*\n',s) if len(re.findall(r'[A-Za-z]{2,}',p))>40 and 'FORMULA' not in p[:0]]
    rows.append((os.path.basename(f),cp.group(1) if cp else '?',lu.group(1) if lu else '?',words,len(paras),'|'.join(chaps)))
    if len(sys.argv)>2:
        for p in random.sample(paras,min(2,len(paras))): print('>>',os.path.basename(f),'::',re.sub(r'\s+',' ',p)[:700]); print()
for r in rows: print('\t'.join(map(str,r)))
print('TOTAL words',sum(r[3] for r in rows))
