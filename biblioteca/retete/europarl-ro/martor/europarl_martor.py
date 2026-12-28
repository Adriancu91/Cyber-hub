# MARTOR (Python, doar biblioteca standard) pentru reteta `europarl-ro` v0 (biblioteca lui Kronos).
# Scris de sesiunea `biblioteca`, 28 dec 2026. Nu contine text din sursa; regulile sunt scrise in RETETA.md §3.
# Folosire: python3 -I europarl_martor.py europarl-v7.ro-en.ro IESIRE/
# Iese: IESIRE/texte.jsonl (un rand JSON pe text: id, randuri, cuvinte, text), IESIRE/numaratori.json
import json, os, re, sys

LIMBI = 'BG CS DA DE EL EN ES ET FI FR GA HU IT LT LV MT NL PL PT RO SK SL SV HR'.split()
# EP2: eticheta limbii vorbitorului la inceput de rand, de ex. "(DE) "
ETICHETA = re.compile(r'^\((?:' + '|'.join(LIMBI) + r')\)\s*')
# EP3: resturi ale numelui vorbitorului scos de sursa ("în scris. - ", "membră a Comisiei - ", "raportor. - " ...)
ROL = (r'(?:în scris'
       r'|în numele [Gg]rupului [^.\-–()]{1,40}?'
       r'|(?:vice)?(?:pre[șş]edint\w*|membr[uă]\w*|comisar\w*)\b[^.\-–()]{0,60}?(?:Comisiei|Consiliului|Parlamentului)'
       r'|raport(?:or|oare)\w*(?: [^.\-–()]{1,40}?)?'
       r'|autor(?:are|ul|ea)?(?: [^.\-–()]{1,40}?)?)')
PREFIX = re.compile(r'^,?\s*' + ROL + r'\s*\.?\s*[-–]\s*', re.IGNORECASE)
PREFIX_PUNCT = re.compile(r'^,?\s*' + ROL + r'\.\s+(?=[A-ZĂÂÎȘȚŞŢ(])', re.IGNORECASE)
# EP3b: alt rest de rol, scris cu litera mica la inceput de rand, cel mult 70 de semne, care contine un cuvant de rol
# si se termina cu " - " urmat de litera mare sau de "(" (de ex. "din partea Grupului PSE. - (DE) Domnule ...")
ROL_LARG = re.compile(r'^,?\s*([a-zăâîșțşţ][^.!?\-–()]{0,70}?)\.?\s*[-–]\s*(?=[A-ZĂÂÎȘȚŞŢ(])')
CUVANT_ROL = re.compile(r'grup|comisi|consiliu|scris|raport|autor|supleant|deputat|parlament|pre[șş]edin|membr|comisar|vicepre', re.I)
# EP4: un text nou incepe la anuntul unui punct nou pe ordinea de zi (sau la titlul lui, "... (dezbatere)") si se inchie dupa "Dezbaterea a fost închisă."
SFARSIT = re.compile(r'^Dezbaterea a fost închisă\.?$')
INCEPUT = re.compile(r'^Următorul punct (?:pe|de pe|al) ordin(?:ea|ii) de zi|^.{3,250}\((?:dezbatere|prezentare succintă)\)$')
SEDILA = str.maketrans({'ş': 'ș', 'ţ': 'ț', 'Ş': 'Ș', 'Ţ': 'Ț'})
MIN_CUVINTE = 100  # EP5: textele mai scurte ies (resturi de procedura)


def curata(rand, n):
    r = rand.strip()
    if not r:
        n['EP0_rand_gol'] += 1
        return None
    s = r.translate(SEDILA)
    n['EP1_litere_sedila'] += sum(1 for a, b in zip(r, s) if a != b)
    r = s
    for _ in range(2):  # eticheta poate sta inainte sau dupa rol: "(SV) ..." / "în scris. -(SV) ..."
        m = PREFIX.match(r) or PREFIX_PUNCT.match(r)
        if m:
            n['EP3_rol_scos'] += 1
            r = r[m.end():]
        else:
            m = ROL_LARG.match(r)
            if m and CUVANT_ROL.search(m.group(1)):
                n['EP3b_rol_larg_scos'] += 1
                r = r[m.end():]
        m = ETICHETA.match(r)
        if m:
            n['EP2_eticheta_scoasa'] += 1
            r = r[m.end():]
    r = r.strip()
    if not r:
        n['EP0_rand_gol_dupa'] += 1
        return None
    return r


def main(intrare, iesire):
    os.makedirs(iesire, exist_ok=True)
    n = {k: 0 for k in ('randuri_intrare', 'EP0_rand_gol', 'EP0_rand_gol_dupa', 'EP1_litere_sedila',
                        'EP2_eticheta_scoasa', 'EP3_rol_scos', 'EP3b_rol_larg_scos', 'texte_toate', 'EP5_texte_scurte',
                        'EP5_cuvinte_scurte', 'EP6_dubluri', 'texte_raft', 'cuvinte_raft', 'cuvinte_intrare')}
    texte, cur = [], []
    with open(intrare, encoding='utf-8') as f:
        for rand in f:
            n['randuri_intrare'] += 1
            n['cuvinte_intrare'] += len(rand.split())
            r = curata(rand, n)
            if r is None:
                continue
            if INCEPUT.match(r) and cur:
                texte.append(cur)
                cur = []
            cur.append(r)
            if SFARSIT.match(r):
                texte.append(cur)
                cur = []
    if cur:
        texte.append(cur)
    n['texte_toate'] = len(texte)
    vazute = set()
    with open(os.path.join(iesire, 'texte.jsonl'), 'w', encoding='utf-8') as g:
        for i, t in enumerate(texte):
            text = '\n'.join(t)
            c = len(text.split())
            if c < MIN_CUVINTE:
                n['EP5_texte_scurte'] += 1
                n['EP5_cuvinte_scurte'] += c
                continue
            if text in vazute:  # EP6: acelasi text intreg a doua oara
                n['EP6_dubluri'] += 1
                continue
            vazute.add(text)
            n['texte_raft'] += 1
            n['cuvinte_raft'] += c
            g.write(json.dumps({'id': 'ep7-%06d' % i, 'randuri': len(t), 'cuvinte': c, 'text': text},
                               ensure_ascii=False) + '\n')
    with open(os.path.join(iesire, 'numaratori.json'), 'w', encoding='utf-8') as g:
        json.dump(n, g, ensure_ascii=False, indent=1, sort_keys=True)
        g.write('\n')
    print(json.dumps(n, ensure_ascii=False), file=sys.stderr)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
