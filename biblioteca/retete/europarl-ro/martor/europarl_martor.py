# MARTOR (Python, doar biblioteca standard) pentru reteta `europarl-ro` (biblioteca lui Kronos), aceleasi reguli ca unealta
# Rust `biblioteca/unelte/europarl_ro` (iesirea trebuie sa fie aceeasi, la octet). Scris de sesiunea `biblioteca`, 28 dec 2026.
# Nu contine text din sursa; regulile sunt descrise in RETETA.md §4. Fara expresii regulate: reguli pe litere, usor de portat.
# Folosire: python3 -I europarl_martor.py europarl-v7.ro-en.ro IESIRE/
# Iese: IESIRE/texte.jsonl (un rand JSON pe text: id, randuri, cuvinte, text), IESIRE/numaratori.json
import json, os, sys

VERSIUNE = 'europarl_ro 0.2.0'
LIMBI = set('BG CS DA DE EL EN ES ET FI FR GA HU IT LT LV MT NL PL PT RO SK SL SV HR'.split())
SEDILA = {'ş': 'ș', 'ţ': 'ț', 'Ş': 'Ș', 'Ţ': 'Ț'}
# EP3: cuvintele care arata ca inceputul unui rand e rolul vorbitorului (cautate in litere mici)
CUVINTE_ROL = ('grup', 'comisi', 'consiliu', 'scris', 'raport', 'autor', 'supleant', 'deputat', 'parlament',
               'președin', 'membr', 'comisar', 'vicepre')
# EP3: un rol scris cu majuscula trebuie sa inceapa asa (altfel e o fraza obisnuita: "Comisia propune - ...")
INCEPUT_ROL_MARE = ('membr', 'președin', 'vicepreședin', 'comisar', 'raportor', 'raportoar')
LINIUTE = ('-', '–')
INTERZISE_IN_ROL = set('.!?()-–')
MAX_ROL = 90           # EP3: cel mult atatea semne inainte de liniuta
MIN_CUVINTE = 100      # EP5
TITLURI = ('(dezbatere)', '(prezentare succintă)')
SFARSIT = ('Dezbaterea a fost închisă.', 'Dezbaterea a fost închisă')


def e_mare(c):
    return c.isalpha() and c.isupper()


def scoate_rol(r):
    """EP3: intoarce randul fara rolul de la inceput, sau None daca nu e niciun rol."""
    i = 0
    if r.startswith(','):
        i = 1
    while i < len(r) and r[i] in ' \t':
        i += 1
    s = r[i:]
    if not s:
        return None
    # (a) cu liniuta: prima liniuta din primele MAX_ROL + 2 semne
    k = next((j for j, c in enumerate(s[:MAX_ROL + 2]) if c in LINIUTE), -1)
    if k > 0 and s[k - 1] in ' \t.,':  # liniuta despartita (nu "Kolarska-Bobińska", nu "PPE-DE")
        cap = s[:k].rstrip(' \t')
        if cap.endswith('.'):
            cap = cap[:-1].rstrip(' \t')
        rest = s[k + 1:].lstrip(' \t')
        if (cap and len(cap) <= MAX_ROL and not any(c in INTERZISE_IN_ROL for c in cap)
                and rest and (e_mare(rest[0]) or rest[0] == '(')):
            mic = cap.lower()
            if any(w in mic for w in CUVINTE_ROL) and (cap[0].islower() or mic.startswith(INCEPUT_ROL_MARE)):
                return rest
    # (b) fara liniuta: doar "în scris." (sau "în scris..") urmat de spatiu si de majuscula sau "("
    if s.lower().startswith('în scris.'):
        rest = s[len('în scris.'):]
        while rest.startswith('.'):
            rest = rest[1:]
        if rest.startswith(' '):
            rest = rest.lstrip(' \t')
            if rest and (e_mare(rest[0]) or rest[0] == '('):
                return rest
    return None


def scoate_eticheta(r):
    """EP2: "(DE) " la inceput de rand."""
    if len(r) >= 4 and r[0] == '(' and r[3] == ')' and r[1:3] in LIMBI:
        return r[4:].lstrip(' \t')
    return None


def curata(rand, n):
    r = rand.strip(' \t\r\n')
    if not r:
        n['EP0_rand_gol'] += 1
        return None
    s = ''.join(SEDILA.get(c, c) for c in r)
    n['EP1_litere_sedila'] += sum(1 for a, b in zip(r, s) if a != b)
    r = s
    for _ in range(2):  # rolul si eticheta pot sta in orice ordine
        x = scoate_rol(r)
        if x is not None:
            n['EP3_rol_scos'] += 1
            r = x
        x = scoate_eticheta(r)
        if x is not None:
            n['EP2_eticheta_scoasa'] += 1
            r = x
    r = r.strip(' \t')
    # EP7: resturi de lista din sursa (numarul singur pe rand; titlul taiat la "(", unde sursa a scos trimiterea)
    if len(r) >= 2 and r.endswith('.') and all('0' <= c <= '9' for c in r[:-1]):
        n['EP7_numar_scos'] += 1
        return None
    if r.endswith('('):
        n['EP7_paranteza_scoasa'] += 1
        r = r[:-1].rstrip(' \t')
    if not r:
        n['EP0_rand_gol_dupa'] += 1
        return None
    return r


def incepe_text(r):
    """EP4: anuntul unui punct nou pe ordinea de zi sau titlul lui."""
    if r.startswith('Următorul punct') and ('ordinea de zi' in r[:80] or 'ordinii de zi' in r[:80]):
        return True
    for t in TITLURI:
        if r.endswith(t) and 3 <= len(r) - len(t) <= 250:
            return True
    return False


def cuvinte(t):
    """Cuvintele = bucatile nevide despartite de spatiu, tab, \r sau \n (sursa nu are alte spatii: numarat 28 dec)."""
    n, in_cuv = 0, False
    for c in t:
        if c in ' \t\r\n':
            in_cuv = False
        elif not in_cuv:
            in_cuv = True
            n += 1
    return n


def main(intrare, iesire):
    os.makedirs(iesire, exist_ok=True)
    n = {k: 0 for k in ('randuri_intrare', 'cuvinte_intrare', 'EP0_rand_gol', 'EP0_rand_gol_dupa', 'EP1_litere_sedila',
                        'EP2_eticheta_scoasa', 'EP3_rol_scos', 'EP7_numar_scos', 'EP7_paranteza_scoasa', 'texte_toate', 'EP5_texte_scurte', 'EP5_cuvinte_scurte',
                        'EP6_dubluri', 'texte_raft', 'cuvinte_raft')}
    texte, cur = [], []
    with open(intrare, encoding='utf-8', newline='\n') as f:
        for rand in f:
            n['randuri_intrare'] += 1
            n['cuvinte_intrare'] += cuvinte(rand)
            r = curata(rand, n)
            if r is None:
                continue
            if incepe_text(r) and cur:
                texte.append(cur)
                cur = []
            cur.append(r)
            if r in SFARSIT:
                texte.append(cur)
                cur = []
    if cur:
        texte.append(cur)
    n['texte_toate'] = len(texte)
    vazute = set()
    with open(os.path.join(iesire, 'texte.jsonl'), 'w', encoding='utf-8', newline='\n') as g:
        for i, t in enumerate(texte):
            text = '\n'.join(t)
            c = cuvinte(text)
            if c < MIN_CUVINTE:
                n['EP5_texte_scurte'] += 1
                n['EP5_cuvinte_scurte'] += c
                continue
            if text in vazute:  # EP6
                n['EP6_dubluri'] += 1
                continue
            vazute.add(text)
            n['texte_raft'] += 1
            n['cuvinte_raft'] += c
            g.write('{"id": "ep7-%06d", "randuri": %d, "cuvinte": %d, "text": %s}\n'
                    % (i, len(t), c, json.dumps(text, ensure_ascii=False)))
    n['versiune'] = VERSIUNE
    with open(os.path.join(iesire, 'numaratori.json'), 'w', encoding='utf-8', newline='\n') as g:
        g.write('{\n' + ',\n'.join(' %s: %s' % (json.dumps(k), json.dumps(n[k], ensure_ascii=False)) for k in sorted(n))
                + '\n}\n')
    print(json.dumps(n, ensure_ascii=False), file=sys.stderr)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
