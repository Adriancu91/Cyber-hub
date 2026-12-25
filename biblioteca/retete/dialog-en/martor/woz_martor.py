#!/usr/bin/env python3
# Martorul (doar pentru comparație) al regulilor MW0–MW5 pentru MultiWOZ 2.0 (rețeta `dialog-en` W1).
# Scris de sesiunea `biblioteca`, 25 dec 2026. Programul adevărat e `biblioteca/unelte/dialog_woz` (Rust);
# el trebuie să scoată exact ce scoate martorul (aceleași dialoguri, același text, aceleași numărători).
#
# Folosire: python3 -I woz_martor.py data.json valListFile.json testListFile.json iesire.jsonl
# (fișierele din arhiva `MultiWOZ_2.0.zip` a autorilor; în 2.0 listele au extensia .json, dar sunt text, câte un nume pe rând)
#
# MW0  dialogurile din listele de validare și de test ale autorilor → afară (sunt examenul lumii pe acest set)
# MW1  doar textul rostirilor (`log[i].text`), din 2.0 (cum l-au scris oamenii); fără etichete, fără `goal`
# MW2  spațiile albe (tab, rând nou, mai multe spații) → un spațiu; capetele tăiate
# MW3  dialogul în care peste 30 % din cuvintele utilizatorului sunt bucăți de 6 cuvinte copiate din textul sarcinii
#      (`goal.message`, scris după un șablon) → afară
# MW4  dialogul care se oprește fără încheiere (vezi `inchis`) → afară
# MW6  dialogul în care cineva a lipit un rând din tabelul bazei de date (capul de coloane: „book (optional)”,
#      „leaveAt” și „arriveBy” în aceeași rostire, sau „area pricerange”) → afară
# MW5  dialogul identic, după MW2, cu unul păstrat înainte (în ordinea numelor) → afară
import json, re, sys

SYS_INCH = re.compile(r"\b(bye|goodbye|good-bye|welcome|great day|nice day|good day|lovely day|pleasure|enjoy|anything else|"
                      r"thank you for|thanks for|glad|have a (great|good|nice|wonderful))\b", re.I)
USR_INCH = re.compile(r"\b(bye|goodbye|good-bye|thank|thanks|thx|that'?s all|that is all|that will be all|all i need|"
                      r"all for now|cheers|perfect|great)\b", re.I)
USR_CONT = re.compile(r"\b(also|another|need|want|looking|book|can you|could you|would like|i'?d like)\b|\?", re.I)


def inchis(log):
    s = log[-1]['text']
    u = log[-2]['text'] if len(log) > 1 else ''
    if SYS_INCH.search(s):
        return True
    return bool(USR_INCH.search(u) and not USR_CONT.search(u))


def tabel(s):
    return 'book (optional)' in s or ('leaveAt' in s and 'arriveBy' in s) or 'area pricerange' in s


def tok(s):
    return re.findall(r"[a-z0-9']+", re.sub(r'<[^>]+>', ' ', s.lower()))


def ngr(ws, n):
    return set(tuple(ws[i:i + n]) for i in range(len(ws) - n + 1))


def sablon(v, n=6):
    m = v['goal'].get('message', [])
    g = ngr(tok(m if isinstance(m, str) else ' '.join(m)), n)   # 676 de sarcini sunt un șir, restul o listă
    tw = cw = 0
    for i, t in enumerate(v['log']):
        if i % 2:
            continue
        ws = tok(t['text'])
        tw += len(ws)
        cov = set()
        for j in range(len(ws) - n + 1):
            if tuple(ws[j:j + n]) in g:
                cov.update(range(j, j + n))
        cw += len(cov)
    return cw, tw


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def main():
    d = json.load(open(sys.argv[1], encoding='utf-8'))
    afara = set(open(sys.argv[2]).read().split()) | set(open(sys.argv[3]).read().split())
    out = open(sys.argv[4], 'w', encoding='utf-8')
    c = {k: 0 for k in ('total', 'MW0', 'MW3', 'MW4', 'MW6', 'MW5', 'ramase', 'rostiri', 'cuvinte')}
    vazut = set()
    for k in sorted(d):
        v = d[k]
        c['total'] += 1
        if k in afara:
            c['MW0'] += 1; continue
        cw, tw = sablon(v)
        if cw * 10 > tw * 3:          # peste 30 %, socotit în întregi
            c['MW3'] += 1; continue
        if not v['log'] or not inchis(v['log']):
            c['MW4'] += 1; continue
        txt = [norm(t['text']) for t in v['log']]
        if any(tabel(t) for t in txt):
            c['MW6'] += 1; continue
        cheie = '\n'.join(txt)
        if cheie in vazut:
            c['MW5'] += 1; continue
        vazut.add(cheie)
        c['ramase'] += 1; c['rostiri'] += len(txt); c['cuvinte'] += sum(len(t.split()) for t in txt)
        r = [{'cine': 'U' if i % 2 == 0 else 'S', 'text': t} for i, t in enumerate(txt)]
        out.write(json.dumps({'id': k, 'sursa': 'MultiWOZ 2.0', 'licenta': 'MIT', 'rostiri': r},
                             ensure_ascii=False, separators=(',', ':')) + '\n')
    print(json.dumps(c))


if __name__ == '__main__':
    main()
