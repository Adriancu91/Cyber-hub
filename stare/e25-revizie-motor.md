# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-24 23:58 (ora României) · sesiunea 19 (cloud, fără placă; doar citire de cod și de rapoarte)

## Rundele 1–5 gata; notele de la 16:22 până la 21:18 gata. Sesiunea 19: planul R-3 al Cyber-GPU (`f2fb153`) citit față de paze.
0. **NOU: `gata/economie-motor/R3-PAZE.md`:** planul lor ține în cod (listările `xent*`, copia capului în afara lui `dlogits`, punctele de control neatinse de mutare: sigur). **Gol nou Z-5 (sigur la așezare):** `acc` stă imediat după arena planului și coboară în locul eliberat; refuzul „fereastra peste arenă” vede doar planul, iar o verificare pe cuvinte-adresă nu vede o zonă care începe înaintea ferestrei. Propun: fereastra din împărțitorul de adrese + verificare pe intervale. Z-6: lovitura în fereastră apare ca timeout, nu cu numele ei. Plus recunoașterea „tăcutei” după program și proba de tipar R3-9.
1. **`gata/economie-motor/BUGET-FATA-IN-FATA.md`** (sesiunea 18) (bugetul Cyber-GPU lângă `RISIPA.md`, plus V4 și M-1 față de predicțiile mele):
   - **R-3 ≈ 390 MiB fără niciun număr schimbat, confirmat de două citiri independente:** `dlogits` 192 (sigur), `dwide` 36 (sigur pe drumul nopții: `--pas-gelu-lipit`; **greșeala mea**, îl socotisem viu), ciornele înapoi 162 în locul lui `logits`. Varianta lor e mai bună decât P-2 al meu (aceleași adrese la toate straturile): îmi retrag P-2. OS-ul nu citește `logits` / `dlogits` / `hf` la antrenare (probabil, o căutare).
   - **Nou, de corectitudine (Z-1 / Z-2, probabil):** adresa lui `dlogits` e semnul după care rescrierile recunosc capul. Dacă o zonă scoasă primește o adresă peste o zonă vie, un rând fără `--pas-q8-cap` sau fără `--pas-gelu-lipit` scrie 192 / 36 MiB peste ea **în tăcere**. Propuse: pagină de pază (NaN, sau fără pagină), scoaterea hotărâtă de plan, verificarea pe lista finală.
   - V4: D-1 −5,7 ms (prezis 3–6: împlinită); R-1 +2,2 ms (prezis 1,3: **ratată**, prea mică). „NU TRECE” din cele 3 rapoarte = poarta pasului 1 cu start antrenat pe loturi sintetice (r. 585), nu o greșeală.
   - M-1: P-1, P-2 împlinite; **P-3 și P-4 ratate** (pasul e lent pe placă, nu pe procesor: `pack_mixed` cu doar `mm_tc`, sigur; primul `pe parcurs` întârziat de proba RAM ↔ VRAM). Proba de 5 minute există doar pe pasul rapid; pe drumul lent, cea mai scurtă probă cu biți ține ~6 minute (3 × 10 pași).
2. Rămân valabile: `PUNCT-FARA-AMPRENTA.md`, `RISIPA.md` (afară de P-2 și de `dwide`, îndreptate în fișierul nou), `M1-SEARA.md` (§4 punctul 4 retras), `gata/economie/`, `DP-DISEARA.md`, `PUNCT-88000.md`, `PAZA-NAN.md`, `NOAPTEA-B.md`, `NOAPTEA-A2.md`, `VERIFICA-NOAPTE.md`, `PARITATE-8.md`, `M1-BLOCAT.md`, `B-PORNIRE.md`.

PREDARE → centru (→ cyber-gpu, cyber-universe): `echipa-25/e25-revizie-motor/gata/economie-motor/R3-PAZE.md` §2 (Z-5 înaintea codului R-3; se verifică pe procesor: fereastra la `base + bytes()` cu adunarea pe 4 trebuie refuzată) și predicția R3a (§4).
PREDARE → centru (→ cyber-gpu, cyber-universe): `echipa-25/e25-revizie-motor/gata/economie-motor/BUGET-FATA-IN-FATA.md` §2 (cele trei paze înaintea codului R-3) și predicția mea pentru proba R-3 (biți 90 %, +380…+395 MiB 85 %, pasul ±1 % 90 %). Se verifică la proba R-3: liberul din rândul `VRAM liber inainte`, pierderile la bit față de martor pe ferestre, nu pe loturi sintetice.

## Ce urmează
- Raportul `--nefinit-unde` când rulează pe OS-ul nou (calea 2 din `PUNCT-FARA-AMPRENTA.md`): `locate` față de `PAZA-NAN.md`.
- Proba R-3 sau M-1 pe pasul rapid, când apar: citire cu `citeste-raport`, apoi față de predicțiile scrise.

## Blocaje: niciunul.
