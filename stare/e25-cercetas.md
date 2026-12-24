# Stare: e25-cercetas (studii pe internet pentru Programul ×10)
**Actualizat:** 2026-12-24 14:24 (ora României) · sesiunea 11 (cloud, fără placă) — runda a șasea (nota centrului 13:32)

## Pasul
- (1) Fișa M-memoria: **gata**. (2) Proba D3 „câte formulări ajung”: **rulează** (SIMULARE pe procesor, 9 rulări, ~50 min fiecare,
  estimat gata ~22:30). (3) (c) cu încă 2 semințe: după D3, dacă rămâne timp.

## Ce e predat și unde
- `echipa-25/e25-cercetas/fise/M-memoria-cand-modelul-creste.md` — din lucrări publice (Infini-gram, kNN-LM pe GPT-2, RETRO,
  „cache”, generarea cu kNN-LM, λ după încredere) + cifrele noastre. Pe scurt: câștigul **scade încet cu mărimea, nu dispare**
  (de ex. −10 % la 125 M → −7 % la 2,7 B; kNN-LM −7 % la 82 M → −3 % la 774 M); cel mai mult contează dacă modelul a citit deja
  textul din tabel. Estimarea mea pentru 16 × 768 cu T1: **−2 … −3 %** (probabil); textul în plus din tabel ține câștigul la modele
  mari. La generare kNN-LM n-a ajutat (oamenii 51/49). La sfârșit: 4 măsurători la noi, prima = câștigul pe punctele salvate mai
  vechi ale lui Kronos (fără antrenare). Sursele în `PROVENIENTA.md` (rândurile „M-memoria”).
- PREDARE → centru: fișa M-memoria; se verifică citind sursele din `PROVENIENTA.md`.
- `proba-d3/PREDICTIE.md` (scrisă înaintea rulărilor, commit 14:16, cu pragul meu), `proba-d3/lant4.sh`; rezultatele în
  `proba-d3/rezultate/` pe măsură ce vin. Verificarea reluării: pierderea la pașii 100 / 200 = 4,0081 / 1,7235, ca la D și D2.

- **Parțial (20:02), D3:** k = 2 media 20,1 % (11,3–24,9), k = 3 media 41,7 % (24,2–51,7), k = 5 (din D/D2) 39,8 %.
  Cu (a) ca bază provizorie: „ajung 3 formulări”. Verdictul adevărat cere brațul 1 (rulează, ~3 h). Nimic definitiv încă.

## Ce urmează
- D3 până la capăt (întâi 2 și 3 formulări, apoi 1), apoi `proba-d3/REZULTAT.md` și `analiza.py`.

## Blocaje
- Niciunul.
