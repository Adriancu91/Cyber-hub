#!/usr/bin/env python3
"""Pune rândul `- în vigoare:` la C-205, C-210, C-211 din COMENZI.md (runda a șasea, e25-revizie-hub, 24 dec 2026). Scris de noi.

Textul rândurilor e cel din `gata/IN-VIGOARE.md` (de citit întâi acolo). Fiecare rând intră chiar înaintea primei
note a centrului din comandă; dacă o comandă are deja un rând `- în vigoare:`, e SĂRITĂ (nu se dublează).
Nimic altceva din fișier nu se schimbă (verificat la sfârșit: fișierul nou minus cele 3 rânduri = fișierul vechi).

Din rădăcina hub-ului:
  python3 echipa-25/e25-revizie-hub/gata/pune_in_vigoare.py            # doar arată ce ar face
  python3 echipa-25/e25-revizie-hub/gata/pune_in_vigoare.py --aplica   # scrie COMENZI.md
Apoi: python3 echipa-25/e25-revizie-hub/gata/prag_comenzi.py [--aplica]
"""
import re
import sys

F = 'COMENZI.md'
B = lambda s: len(s.encode('utf-8'))

RANDURI = {
    'C-205': (
        "- în vigoare: (rândul scris de centru pe 24 dec; notele vechi sunt în arhivă) "
        "**Mărirea:** la 16 × 768 din modelul antrenat; comparația mărit / nemărit după regula scrisă de Kronos "
        "în pre-înregistrarea S222 (depozitul Kronos, `docs/preinregistrari/2026-12-23_marire_16x768.md`; pragurile se citesc acolo); "
        "peste 16 × 768, alt „da” (`DECIZII.md` 23 dec 10:40, nota 10:40). "
        "**Startul B = varianta (a):** modelul nopții 1 (`98c154eb…`) mărit, pe `ferestre.bin` S230, comparat cu A2; "
        "comparația o scrie Kronos înainte de capătul lui A2 (`DECIZII.md` 24 dec 09:36, nota 09:36). "
        "**Datele = Varianta 1:** fără textele scrise de alte modele, la A și la B; textele scoase stau deoparte, "
        "doar pentru comparații mici (`DECIZII.md` 23 dec 19:55). "
        "**Nu se pornește pe jumătăți:** antrenarea pornește când pachetul, candidatul și verificările sunt gata, "
        "oricât de târziu (`DECIZII.md` 23 dec 20:32). "
        "**`conversatie-2`:** descărcarea pe workstation are „da” (S227, după 22:45 azi); intrarea în amestec cere "
        "alt „da” al lui Adrian (`DECIZII.md` 23 dec 22:41; nota 24 dec 07:44). "
        "**Centrul aprobă în locul lui Adrian** doar în granițele date: cel mult 16 × 768, doar text scris de oameni, "
        "regula A / B din S222 (`DECIZII.md` 24 dec 07:30, împuternicirea 07:22; nota 07:44). "
        "**A-1 pe modelul brațului A:** pe procesor, când are loc (nota 08:17). "
        "**Tabelul de numărări (S229 „merită legat”):** legarea în Kronos e hotărârea lui Adrian "
        "(`DECIZII.md` 24 dec 07:08; nota 09:36)."
    ),
    'C-210': (
        "- în vigoare: (rândul scris de centru pe 24 dec; notele vechi sunt în arhivă) "
        "**Ordinea:** antrenările C-205 rămân primele pe placă, probele intră între ele; "
        "**E-1 amânată** până după Kronos mărit și antrenat, pragurile neschimbate; "
        "**A-1** se repetă pe același fișier la fiecare model nou (`DECIZII.md` 23 dec 09:13, nota 09:13). "
        "**cyber-universe:** după Z9-1, Z9-2, Z7-3 (nota 08:54), restul din „Primele 10” ale "
        "`echipa-25/e25-revizie-os/CONSTATARI.md` și `CONSTATARI-2.md`, cu Z7-1 (notele 18:06, 19:16); "
        "notarea: T1 (Unicode 15.1 / 15.0, după regula lui Kronos), T2, T3 (19:16); la cele cinci note: sumele celor "
        "3 validări, martorul europarl, fișierele N5 cu sumele lor (18:40). "
        "**cyber-gpu:** K4, K3 (≤ 1 min de placă, în lista de zi a centrului), apoi N3–N4; din `VITEZA.md` restul "
        "doar cu măsurare pe placă cerută centrului (18:06, 19:16, 19:50). "
        "**kronos:** cele două fișiere N5 în `MANIFEST.json`-ul EC-1, cu sumele lor (18:40); regula biților "
        "la adoptarea unui examen nou (19:50); `laborator-ocupat.txt` = OCUPAT și la lucrul lung pe procesor "
        "(19:06, preluată în `plan/coada.md`). "
        "**examene:** refuz limpede la context fără `itemi_c2.jsonl` (19:50). "
        "**Mărirea** peste 16 × 768 și orice model mai mare antrenat de adevărat: ca în C-205."
    ),
    'C-211': (
        "- în vigoare: (rândul scris de centru pe 24 dec) planul T0–T6 (`telecomanda/PLAN.md`) are „da”-ul lui Adrian "
        "până la aplicația finală (`DECIZII.md` 24 dec 02:26); granițele de mai sus rămân. "
        "**Legarea în OS o pregătește `e25-integrator`** (`echipa-25/e25-integrator/legari/`); cyber-universe doar o "
        "unește, după C-205 / C-210 (nota 07:45, în locul „legării pe ramură” din 04:44). "
        "**cyber-universe răspunde**, un rând la rezultat: cele 6 întrebări din `telecomanda/TEREN.md` §4 (03:01), "
        "întrebarea 7 din `telecomanda/predare/T0-d-cyber-universe.md` (04:44), dosarul fișierelor trimise / luate "
        "(`T4-cyber-universe.md`, 07:45). Repornirea releului și orice instalare: „da”-ul lui Adrian direct la Laborator."
    ),
}


def main():
    aplica = '--aplica' in sys.argv
    t = open(F, encoding='utf-8').read()
    linii = t.split('\n')
    puse = []
    for cid, rand in RANDURI.items():
        cap = next((i for i, l in enumerate(linii) if l.startswith(f'### {cid} ')), None)
        if cap is None:
            print(f'SĂRIT {cid}: comanda nu mai e în {F}')
            continue
        sf = next((i for i in range(cap + 1, len(linii)) if linii[i].startswith(('### ', '## '))), len(linii))
        if any(linii[i].startswith('- în vigoare:') for i in range(cap, sf)):
            print(f'SĂRIT {cid}: are deja rândul `- în vigoare:`')
            continue
        unde = next((i for i in range(cap, sf) if linii[i].startswith('- **notă centru')), None)
        if unde is None:
            unde = next((i for i in range(cap, sf) if linii[i].startswith('- rezultat:')), sf)
        linii.insert(unde, rand)
        puse.append((cid, unde + 1, B(rand)))
        print(f'DA {cid}: rândul intră la r. {unde + 1}, {B(rand)} octeți')
    nou = '\n'.join(linii)
    # paza: fără rândurile puse, fișierul e identic cu cel vechi
    noi = {r for c, r in RANDURI.items() if c in {p[0] for p in puse}}
    assert '\n'.join(l for l in linii if l not in noi) == t, 'NU: s-a schimbat și altceva'
    print(f'{F}: {B(t)} → {B(nou)} octeți; verificarea „doar cele {len(puse)} rânduri noi”: DA')
    if aplica and puse:
        open(F, 'w', encoding='utf-8').write(nou)
        print('scris.')
    elif not aplica:
        print('(fără --aplica: nimic scris)')


if __name__ == '__main__':
    main()
