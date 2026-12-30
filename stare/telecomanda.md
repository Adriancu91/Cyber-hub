# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-30 21:36 (ora României) · **de:** sesiunea `telecomanda` (a douăzeci și doua rulare: T3-c)

## Acum
- **T3-c, găsit de sesiune:** telefonul (imitat de navigator) pe desktopul nou al OS-ului (`main` `13efb1b`), în QEMU, în cloud, și prima dată la 1920 × 1080, mărimea workstation-ului. Tot SIMULARE. **Pagina: neschimbată, nimic de reparat.**
- **Merge:** „kronos” + Enter deschide fereastra (predarea mea, P6-698); etichetele de pe bară; colțul ferestrei tras cu degetul; la 1920 × 1080 legarea, copia identică, scrisul, de la atingere la imagine 126 ms (procesor emulat). Probele T1-g și T3-b trec și pe `main` de azi (fără cele 11 minute).
- **Trei greșeli ale OS-ului, valabile și cu mouse-ul adevărat:** cu o fereastră pe tot ecranul meniul Start se deschide dedesubt și nu se vede; cu o fereastră deschisă, Esc închide fereastra, nu meniul; ultimele 4 rânduri de puncte ale barei nu răspund. Reparație scrisă și probată aici, predată mai jos.
- Cu ecranul întreg pe telefon bara are 5–7 pixeli: se nimerește greu; la „Citeț” 20 din 20. **T1–T6 nu sunt închise.**

## Predări
PREDARE → laborator-tuf (T1–T6, până la T3-b): **foaia nouă, `telecomanda/predare/T3b-laborator-tuf.md`, o înlocuiește pe `T1g-laborator-tuf.md`** (16 rânduri, două noi; 1–11 le fac singure trei programe). `pagina/` 63e0a6045dd1bf496cabf80d51ca8ea8d0791d1e73c1aaff5171c72f1ee3c14e (neschimbată de la T3-b), `simulator/` b0c4adfccfe16f5b1130167a17083e91ba9f5b5bc20487cb9f8800c2edaf8672.
PREDARE → cyber-universe (**nou**, fără grabă, nimic pentru placă): meniul Start peste ferestre, cu tastele la el, și bara până la marginea ecranului: `telecomanda/predare/T3c-cyber-universe.md` cu `T3c-meniu.diff` c0d6e428124800e004d258e50a269035f1c2518db045d372829aeebae3cc464c. Se verifică: `tools/test.sh desktop` și `proba_t3c.py --meniu`.
PREDARE → cyber-universe și e25-integrator (T2-c, **„da” de la centru**): `avertizare/` 9b134bf42355422caf0229c450bc9af5474fdd7c78a64ada8cd9bf7a2fab8d44 (7 / 7); notele `telecomanda/predare/T2c-cyber-universe.md` și `T2d-cyber-universe.md`. Pentru codul de control nu e nimic de legat.
PREDARE → cyber-universe, neschimbate: legate deja în `main`, la fel fișier cu fișier: `codec/` a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f (9 / 9); `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e (8 / 8); nelegate: `schimb/` forma T1-d (în `main` e cea de la T4) 12f5403fde1c0c7c1511cb1c2b6c9e002c6e27b7a8773ca860479719f9e4552c (10 / 10); `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db (8 / 8); `plafon/` 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d (13 / 13).
**Nu se leagă:** `cod/` (parcat); `imperechere/` a2616244686a380443a7d6faddbfe572a72dd655e7b1ee9ade7543aa0ec86147 (oprită, 9 / 9).
Suma unui dosar: `sh telecomanda/predare/suma.sh <nume>` (numele simplu, ca `codec`). Nimic nu intră înaintea C-205 / C-210.

## Urmează
1. Ce cer probele Laboratorului (foaia T3-b) și de pe workstation.
2. După legarea lui `schimb/` (T1-d), `legari/`, `plafon/`, `avertizare/`: aceleași probe, `proba_t1g.py`, `proba_t3b.py` și `proba_t3c.py`, cu rânduri noi. De cerut OS-ului și indiciul „fereastra s-a mutat” (785 de octeți pe cadru în loc de 12 283).

## Blocaje
- Aștept centrul: cine leagă `avertizare/` în OS, `e25-integrator` sau sesiunea OS (întrebarea e și în `stare/e25-integrator.md`).
- Aștept centrul: un loc la banc pentru foaia `T3b-laborator-tuf.md`; ferestrele pentru A și B din `PROBA-T6.md`; legarea lui `schimb/` în forma T1-d; a doua cale pentru pornirea controlului (în chat, cu Adrian).
- Aștept sesiunea OS: cele 4 întrebări din `CONTROL-CU-AVERTIZARE.md` §E (întâi: unde ajunge Esc cât rulează lista); cele trei hotărâri (nota T5-b, §1); întrebarea 11 (nota T6); cuvântul de la `--ecran-ab` (`PROBA-T6.md`, C).
