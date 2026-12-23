# PREDICTIE-2 — scrisă ÎNAINTE de rularea `model_scriere_sigura.py` (23 dec 2026)

Proba: SIMULARE pe procesor (nu placă, nu QEMU) a lui `fs::bucati::write_safe` urmat de `recover` la o oprire bruscă
după fiecare scriere pe disc, cu ordinea scrierilor luată din cod (`kernel/src/fs/{bucati,fat32}.rs`, `main` la `6a08c8b1`).

Ce cred că iese:
1. **Discul scrie în ordine** (fără cache volatil): cel puțin **2** puncte de tăiere din care `recover` lasă fișierul
   fără nicio versiune bună (intrarea `path` arată spre clustere eliberate, sau lipsește): tăierea imediat după ce prima
   redenumire a scris intrarea nouă (`path` + `path.vechi` spre aceleași clustere) și la fel la a doua (`path` + `path.nou`).
   Celelalte puncte: versiunea veche sau cea nouă, întreagă.
2. **Discul poate scrie în altă ordine între două goliri** (SSD cu cache volatil, fără FUA): mai multe cazuri rele decât la 1,
   inclusiv „nu rămâne nimic” când ștergerea intrării `path` ajunge pe disc, dar intrarea `path.vechi` nu.

Pragul (nu se schimbă după cifre): constatarea Z9-1 rămâne „sigur” doar dacă punctul 1 iese cu **≥ 1** caz de pierdere;
dacă iese 0, Z9-1 se retrage.
