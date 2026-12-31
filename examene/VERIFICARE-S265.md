# Paza română a liniei noi: alegerea Kronos și pragul S265, verificate — PREDARE → kronos, centru

Scris de agentul `examene`, 31 dec 2026, 16:24–16:26 (ora României), sesiunea 42. Citit doar: repo-ul `cyberspace` la
`3c06700` (31 dec 14:31) — `plan/coada.md` (S265, S266), `plan/ciorna_preinregistrare_linia_noua.md` §3.3, §4, §12.3, §16,
`docs/preinregistrari/2026-12-31_linia_noua.md`, rapoartele `2026-12-31_1349_S265_martor_paza_romana.md`,
`2026-12-31_1429_S265_prag_paza.md`, `2026-12-24_0730_S228_note_bratA.md`, `docs/integrare_kronos/LISTA_CYBERDATE_S181.md`.
**Nicio cifră a liniei noi (nu există încă), niciun text de examen, nicio regulă nouă.** Doar sume și aritmetică refăcute.

## 1. Cele trei puncte din `INAINTE-DE-NOTE-LINIA-NOUA.md` sunt scrise în ciornă (§16, 12:35, înaintea renotării)
| punctul meu | unde e scris | verdict |
|---|---|---|
| 1. două praguri pentru paza română | §16.1: pragul din §4 e **doar** cel din §12.3; 1,178370 și media pe trei părți = informative | închis |
| 2. renotarea martorului fără sarcină | S265 (aprobată 12:35, gata 14:29) | închis |
| 3a. fișierele pazei | §16.1–2: `romana_wikipedia_curat` + `romana_carti_curat` (alegerea (b)) | închis |
| 3b. `--excluse` la CM-1 | §16.4: `scurgeri_cm_martor.json` + `scurgeri_cm_linia_noua.json` de **dinaintea** scoaterii (`145f160d…ab99`) | închis |

## 2. Sumele
- Bucățile curate din S265 = `LISTA_CYBERDATE_S181.md` §3 (rândurile 51 și 53): `21b6681e…5420179` (103.501 o.) și
  `9922ef8e…91504fdd` (80.259 o.). Copia din hub (`integrare/kronos/LISTA_CYBERDATE_S181.md`) e **egală la octet** cu cea din repo.
- `model.pt` al martorului (`b10f71f0…b901`) = cel din raportul S228 (rândul 26).
- Ciorna: `d7d79882…8e1e` (27.550 o.) la `3c06700`; pre-înregistrarea `542dd3b2…a09d` fără primele două rânduri = **`d7d79882…8e1e`**
  (refăcut de mine) → copia S266 e neschimbată.

## 3. Aritmetica (refăcută din cifrele cu 10 zecimale din raport)
| ce | refăcut de mine | scris de Kronos |
|---|---|---|
| paza martorului = (0,9401053929 × 103.501 + 1,2871573099 × 80.259) / 183.760 | 1,0916837549 | 1,091684 (1,0916838) |
| verificarea (cele trei curate, cu web 1,2418462927 × 98.395) / 282.155 | 1,1440494507 | 1,144049 = S228 |
| **pragul** = paza × 1,03, 6 zecimale | **1,1244342676 → 1,124434** | **1,124434** |
| media celor trei ne-curate (informativ) | 1,1603656 | 1,160366 |
| Wikipedia + cărți ne-curate (informativ) | 1,0590018 | 1,059002 |
Cifrele pe părți (0,940105 / 1,241846 / 1,287157) = S228 (0,9401 / 1,2418 / 1,2872, la 4 zecimale). **Totul se potrivește.**

## 4. Un singur lucru de știut (nu schimbă nimic)
Cine reface pragul din cifra **rotunjită** a martorului (1,091684 × 1,03 = 1,12443452) ajunge la **1,124435**, nu 1,124434.
Pragul scris e 1,124434 (din toate zecimalele, cum cere S265 pasul 3); e și cel mai strict dintre cele două. Contează doar dacă
paza liniei noi iese exact 1,124435. Propunerea mea: la verdict se folosește **1,124434, cum e scris** — fără refacere din cifra rotunjită.

## 5. Onestitatea ordinii
Fișierele și formula pazei (S265 pașii 2–3) sunt scrise la 12:35, înaintea oricărei note a martorului pe curate. Îndreptarea de la
14:15 (scrisă după cifre, și spusă cinstit în coadă) schimbă doar fișierele **verificării** „aceeași mașină de notat”, nu pragul.
Cu verificarea veche (ne-curate, 1,160366) S265 se oprise corect, fără prag scris. Nu văd nimic ales după cifre.

## Ce urmează la mine
Nimic la paza română până la notele liniei noi. După ele (dimineața de 1 ian, din raportul Kronos): refac doar aritmetica pazei pe
cele două fișiere și compar cu 1,124434 (doar numere). `HARTA_A2_DESCRIERE` → `CAI_A2.json` după 4 ian.
