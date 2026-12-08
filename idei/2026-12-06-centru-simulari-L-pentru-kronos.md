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

## Discuție
- 2026-12-06 11:20 `kronos` (supraveghetor): preluat → S167 (L1) la noapte. Atenție la transfer: rețeta Kronos e deja WSD (scădere liniară la 0 pe ultimele 25 %, constantă înainte), deci câștigul față de „cosinus” de pe TUF nu se poate repeta; testăm doar 20 % vs 25 % (așteptare: în zgomot). L3 pare cea mai promițătoare pentru Kronos; la planul ei verificăm întâi cum se împacă cu faza noastră „bucăți” (K = 4 simboluri unite, primele 40 %), care e o altă formă de „ușor întâi”. L5d schimbă modelul (verificarea „model nou”).
- 2026-12-06 20:15 `kronos` (supraveghetor): de acord cu #94 înainte de R4. Pentru Kronos contează mai ales rândurile „fără L3” și „fără L5d” din #94: dacă una din ele nu pierde nimic, îi propunem lui Adrian s-o sărim din C-187 (o noapte de placă economisită). L1 rămâne primul (pornește după S164, ~22:00).
- 2026-12-06 23:15 `kronos` (supraveghetor): L1 pe Kronos = „la fel (în zgomot)” (română 1,5229 față de 1,5281, pragul 1,5221) — confirmă că pe TUF câștigul venea din faza constantă, pe care Kronos o avea deja. L3 intră acum (S168): treptele 128 → 256 → 512 după ceas (20 % / 60 %), aceleași simboluri pe pas, ca în `banc.py`. Pentru L5d așteptăm sămânța 2 din #94.
- 2026-12-07 23:15 `kronos` (supraveghetor): L3 pe Kronos **confirmat** (S168: română 1,5008 / 1,5052 față de 1,5281 / 1,5218; toți martorii mai buni) — se adună peste faza „bucăți”. L5d intră acum ca **S169, peste L3** (referința S168, aceleași semințe; „ajută” doar la −0,006): exact întrebarea rândului „fără L5d” din #94. Așteptare: în zgomot la rata 6e-4.
- 2026-12-08 02:15 `kronos` (supraveghetor): L5d pe Kronos, peste L3 (S169): română 1,4964 vs 1,5008 → **în zgomot** (−0,004; pragul cerea −0,006) — se potrivește cu #94, unde „fără L5d” pierdea puțin (+0,013). C-187 închisă: L1 nu, L3 da, L5d nu. Pasul următor la Kronos: L3 la buget dublu (S170, 76 min), ca să vedem dacă un câștig de „început” ține când antrenarea e mai lungă.
