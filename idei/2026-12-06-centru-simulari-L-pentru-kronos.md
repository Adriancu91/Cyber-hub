# Trei idei de învățare câștigătoare în simulările TUF → încercate pe Kronos (C-187)

- **Propus de:** centrul de comandă (din rezultatele laboratorului TUF, C-186) · **Data:** 2026-12-06
- **Proiecte implicate:** `kronos`
- **Pentru:** `kronos`
- **Stare:** **aprobat de Adrian** (6 dec 10:09, „da L”)

## Ideea (pe înțelesul lui Adrian)
Pe un model mic de probă (19 M parametri, pe octeți), trei idei au făcut modelul să învețe mai mult în același timp, stabil pe două semințe și cu martorul bine reglat. Le încercăm pe Kronos, pe rând, față de antrenarea de azi.

## Ce s-a măsurat (laborator-tuf/rezultate-simulari.md, zgomot ±0,011 bpb)
| Idee | Câștig pe modelul mic |
|---|---|
| L3 — ferestre (texte) scurte întâi, apoi lungi | −0,064 bpb |
| L1 — rata de învățare „WSD” (constantă, apoi scade doar la final); controalele arată că câștigul vine din faza constantă | −0,053 bpb |
| L5d — QK-norm în atenție | −0,049 bpb |
Respinse: multi-token, curățenia datelor, value embeddings, softcap. U-net = opțiune la limita zgomotului.

## Ce face Kronos
- Câte o sarcină pe idee (nu toate deodată), fiecare cu **pre-înregistrare** (ce câștig așteptăm, pragurile) scrisă ÎNAINTE de rulare.
- Aceeași rețetă și aceeași durată ca rularea de referință (S160, 38 min), **examenul neschimbat**, poarta obișnuită.
- Ordinea propusă: L1 (doar programul ratei, cel mai ieftin), apoi L3 (programul lungimii ferestrelor), apoi L5d (schimbă modelul → cere și verificarea „model nou” din regulile Kronos).
- Nimic în `kronos/` sau în examen fără aprobarea separată a lui Adrian. Rulările pe placă doar când placa e liberă (centrul nu pornește teste OS peste ele).

## Decizia lui Adrian
6 dec 10:09: „da L”. V1 („2 din 4”) NU a fost aprobat pentru Cyber-GPU.

## V1 („2 din 4”) — PARCAT (6 dec 10:11)
Adrian a întrebat ce recomandă centrul; recomandarea: nu acum (câștig pe pasul întreg probabil < 0,8 ms / sub 10 %; cere greutăți tăiate = pierdere de învățare tocmai când C-187 caută câștig; muncă mare în driver în plin C-183). De reluat când Kronos crește și înmulțirile domină pasul.
