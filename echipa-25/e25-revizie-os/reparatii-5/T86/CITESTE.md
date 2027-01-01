# T86 — o reparație gata de aplicat (trecerea 86: P6-746, restul din CSW la stick)

**Față de:** `main` `5cbcf766` (`storage.rs` = `c4f908ad` P6-746). `git apply --check` trece pe `5cbcf766`. Verificat aici:
`cargo check` în `kernel/` trece, și fără trăsături, și cu `qemu-test,test-usbdisk`. Nimic rulat în QEMU (nu e QEMU aici).
**Proba pe procesor:** `ruleaza.sh` (taie `csw_verdict` din `storage.rs`-ul OS-ului la `c4f908ad`, neschimbat, și din același fișier cu
`RO86-1.diff` aplicat; modelul lui `scsi_with` din `main.rs`, scris de noi) → `rezultat_t86.txt`: azi 4 greșite din 8, reparat 0.
Predicția (`PREDICTIE-83.md`, 11:13, înaintea rulării): 6 / 6.

## RO86-1 — verdictul comenzii după ce a mutat controlerul, nu doar după ce spune stick-ul (`RO86-1.diff`, `kernel/src/drivers/usb/storage.rs`)
**Ce schimbă:** `bulk` întoarce câți octeți n-a mutat controlerul (câmpul „TRB Transfer Length” din evenimentul de transfer, deja citit
în `keep` ca `t.3`, dar nefolosit). `scsi_with` păstrează rezultatul etapei de date (azi `let _ = …`). `csw_verdict` primește și ce
a mutat controlerul, doar la `READ(10)` / `WRITE(10)`:
- etapa de date căzută sau mai puțini octeți decât s-a cerut → eroare, chiar dacă stick-ul spune CSW 0 și rest 0 (azi: „reușit”);
- controlerul a mutat tot, dar stick-ul spune un rest → datele sunt întregi: merge mai departe, cu **un singur** rând în jurnal pe pornire
  (azi, de la P6-746: eroare la fiecare comandă, deci un astfel de stick nu s-ar mai putea citi deloc, nici lista);
- restul, ca la P6-746 (CSW 1 → REQUEST SENSE; REQUEST SENSE / INQUIRY scurte = firesc).
**Ce NU schimbă:** comenzile, mărimea lor (4 KiB / 64 KiB), STALL-ul și ștergerea lui, REQUEST SENSE, `SYNCHRONIZE CACHE`, rândurile
de jurnal ale scrierii refuzate, nimic pe placă sau pe discul propriu. Testul `self_test_csw_verdict` (`usb-disk`) primește trei cazuri noi.
**QEMU de făcut de sesiunea OS:** `usb-disk`, `fat-mare`, `antrenare-model-pe-stick` trec ca azi (QEMU răspunde mereu întreg: restul 0 la
ambele numărători). Un rest nu se poate face în QEMU obișnuit; cazurile stau în testul verdictului.
