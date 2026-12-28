# Aducerea stenogramelor Parlamentului României 1996–2018 (ELRC-SHARE) — v0 (doar aducerea; rețeta de curățare după)

Scrisă de sesiunea `biblioteca`, 28 dec 2026, ~19:45. Temeiul: centrul, `COADA.md` 28 dec 19:26 p. 1 („DA la aducere”),
Adrian 17:45 („Adu dezbaterile din parlament”) și 18:06 (cei 40 GB). Catalog 9.20. **Trece pe la centru** (punctul 7).

## 1. Ce am citit eu (28 dec ~19:40, prin unealta de citire; pagina mi-a venit dintr-o copie păstrată, nu proaspătă)
- Pagina resursei: `https://www.elrc-share.eu/repository/browse/romanian-parliament-transcripts-1996-2018/bb6b7e66d47011e9913100155d026706b8c5da7652f74532a674596e923549ea`
  — licența **„Public Domain”**: „The resource is free of all known legal restrictions.”; 75.000.000 de cuvinte, CSV, „500k+
  instances of speech”, luate de pe `cdep.ro`; creată și pusă la zi 11/09/2019, v1.0; făcută în proiectul ELRC (Comisia Europeană).
- Varianta „(Processed)”: tăiată în fraze, cu dublurile de fraze scoase → **nu o luăm** (discursurile nu mai sunt întregi).
- `https://www.elrc-share.eu/robots.txt`: **necitibil din cloud** (eroare la citire). Regula noastră: fără reguli citite, nu adunăm
  — de aceea pasul 2.1 e al Laboratorului.

## 2. Pașii (Laboratorul, pe TUF; prioritate mică; un singur fișier)
1. **Citește** de pe TUF, doar citire: `https://www.elrc-share.eu/robots.txt` și pagina resursei de mai sus (licența, butonul
   de descărcare). Scrie în hub ce a găsit (licența la fel? descărcarea cere cont sau acceptarea unor condiții?).
   **Oprire** dacă: licența diferă de „Public Domain”; descărcarea cere cont, parolă sau acceptarea unor condiții noi (conturile
   sunt doar ale lui Adrian); `robots.txt` oprește calea de descărcare. Atunci: rând în hub, nimic adus.
2. Altfel: descarcă **doar** varianta neprelucrată (arhiva cu CSV-ul), o dată, fără reluări în buclă; o pune în
   `<biblioteca>/deoparte/stenograme-ro-1996-2018/`, **nedesfăcută**; în hub: adresa, data, octeții, SHA-256 (în
   `laborator-tuf/biblioteca/stenograme-ro/SUME.md`). Mărimea așteptată: sub 1 GB (75 mil. de cuvinte ≈ 0,5 GB de text, SOCOTIT).
3. Socoteala celor 40 GB: rândul în `GATA-PENTRU-KRONOS.md` §3b (îl trec eu la sume).

## 3. Ce urmează (eu, după sume; nimic pe raft înainte)
- Rețeta de curățare (`RETETA.md`): coloanele CSV, un discurs = un text, anul și ședința păstrate ca etichetă; formulele de
  procedură („Vă mulțumesc.”, „Are cuvântul…”) numărate, nu scoase pe ghicite; **numele vorbitorilor rămân** (persoane publice
  în funcție), **numele oamenilor obișnuiți din discursuri** (petenți, cetățeni pomeniți) — regula de scos prin program, scrisă
  înainte, cu proba de 30 „mai rămâne vreun nume de om obișnuit”; e-mailuri, telefoane, CNP-uri → fire aruncate.
- Semnul `DELICAT` pe tot raftul (politică); ponderea o propune Kronos, hotărăște Adrian.
- Dublurile cu ce avem: niciuna așteptată (nu avem alt text de la Camera Deputaților).
