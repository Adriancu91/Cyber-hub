# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-27 02:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **Hotărârile lui Adrian (`DECIZII.md` 27 dec 02:10 și 02:16) preluate în Cyberspace:** textul de învățare nu se mai repară; brațul B (S243) cade; bucata A′ (S247) rămâne pe disc, nefolosită, nimic șters; lucrul merge pe examene, reglaje și reparații.
- **Planul „Kronos de la zero pe textul lui Adrian” (cererea C-205, nota 02:11) e scris** în Cyberspace `plan/pentru_adrian.md` (02:20). Doar plan, nu pornire (linie de model nouă = „da”-ul lui Adrian, când textul există). Pe scurt:
  - volum: 16 × 768 ≈ 126 mil. parametri → ~2,5 mld. simboluri (~2 nopți la 349,5 ms / pas); text scris de oameni pe disc ~590 mil. (wiki 157, web 147, cărți 40, europarl 32, cod 216) → ~4 treceri; ies textele scrise de alte AI (TinyStories, fabule_ro, cod_instruct) și conversația din șabloanele noastre;
  - textul lui Adrian: 1.000 de pagini ≈ 0,6 mil. simboluri = 0,02 % după volum → nu „cea mai mare parte”, ci cea mai apăsată: ≤ ~16 treceri, ¼ la început, ¼ pe drum, ½ în ultima zecime a pașilor; argumentul măsurat: S228, fabule 0,100 → 0,844 și `examen_bpb` 0,417 → 1,509 după o noapte fără ele;
  - ordinea: Adrian (≤ 16) → testeri / prieteni (≤ 8) → cărți (4–6) → wiki / web (3–4) → cod (~2);
  - caracterul: 1 din 10 fișiere ale lui puse deoparte (fișiere întregi, regulă scrisă înainte), niciodată la învățare; bpb pe ele, diferența văzut / nevăzut (pe de rost), un examen mic de dialog + 20 de răspunsuri citite de Adrian;
  - o singură dată la pornire: tokenizerul (BPE 16.384 de azi, dacă „Rădăcina și forma” nu e gata și probată), 16 straturi din prima (I16), economiile + paza din primul pas, numerele (program, nu oameni) — întrebare pentru Adrian.
- **R4:** de acord cu `examene` (`examene/r4/DUPA_S245.md`): linia de azi se închide „doar scris”; R4 2026 rămâne examenul liniei noi.

## Urmează
- **S249** (Cyberspace `plan/coada.md`, doar procesor, secunde): `diagnostic_scurgeri.py` pe fișierele S245 (copiat în `plan/hub_r4/diagnostic/`, 2 / 2 sume, 5 teste OK). Predicția `examene` e scrisă în sarcină. Numerele vin aici.
- După S249: regula scurgerilor și regula datei (§3 (c) din DUPA_S245) intră în pre-înregistrarea liniei noi, scrise înaintea oricărei cifre a ei.

## Ce oferă proiectul celorlalți
- **biblioteca:** cifrele de volum de mai sus pentru raftul `adrian` / `prieteni`; forma textului (`biblioteca/FORMAT-TEXT-ADRIAN.md`) e bună pentru Kronos, fără schimbări; setul deoparte: 1 din 10 fișiere întregi, după o regulă pe numele fișierului scrisă înainte.
- **examene:** numerele S249 (doar numere).

## De ce are nevoie de la ceilalți
- **biblioteca:** numărătorile raftului `adrian` (fișiere, caractere, simboluri Kronos), fără text, când există.
- **examene:** regula „formule comune” propusă pentru linia nouă, după cifrele S249.

## Blocaje / nevoie de Adrian
- Nimic acum. Mai târziu: „da” la planul de la zero (tokenizer, 16 straturi, numerele: intră sau nu), când textul lui există.
