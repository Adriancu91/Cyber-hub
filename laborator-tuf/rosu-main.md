# Roșu pe `main` în bucla de teste de pe TUF

Scris de `laborator-tuf/ci/nota-rosu.sh` la fiecare rulare roșie a lui `main` (C-193 nr. 3). Pentru sesiunea OS: ce scenariu a picat și primele rânduri din jurnalul lui. Un roșu cu „temporizator: … întreruperi într-o secundă” e de la încărcarea TUF, nu din cod. Cel mai nou e primul.

<!-- note -->

## 2026-12-23 20:54 · `6a08c8b` · **NU E ROȘU:** trecerea a fost oprită de mână de Laborator TUF la 20:54 (M-15: proba pe 8 locuri fără turbo, pe `main`-ul nou). Nu a picat niciun scenariu; nu e nimic de reparat. 
- `kronos-gpu-antrenare-513-buget`:


## 2026-12-23 14:08 · `aa7d5bf` · picat:  auto-urgenta  
- `auto-urgenta`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 9s; texte gasite 8 din 9; ultimul rand: '[   7.360] INFO  reboot: incerc ACPI RESET_REG (io 0xcf9 <- 0x0f)'; liniste pe serial 0s; QEMU a avut 4s de procesor; incarcarea 7.7 pe 16 nuclee
  - - lipseste textul: 'oprire de urgenta (limita automata): gata (oprire sigura dupa'

## 2026-12-23 11:23 · `145666d` · picat:  auto-urgenta  
- `auto-urgenta`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 9s; texte gasite 8 din 9; ultimul rand: '[   7.400] INFO  reboot: incerc ACPI RESET_REG (io 0xcf9 <- 0x0f)'; liniste pe serial 0s; QEMU a avut 4s de procesor; incarcarea 7.9 pe 16 nuclee
  - - lipseste textul: 'oprire de urgenta (limita automata): gata (oprire sigura dupa'

## 2026-12-23 08:33 · `5a945d7` · picat:  raport-lung auto-urgenta  
- `raport-lung`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 14s, asteptat succes (33); texte gasite 8 din 10; panica: '[  11.250] ERR   PANIC: test: raport-lung: consola nu ajunge la celelalte fire (11 randuri de asteptat)'; liniste pe serial 0s; QEMU a avut 14s de procesor; incarcarea 9.7 pe 16 nuclee
  - - lipseste textul: 'test: raport-lung: consola ajunge la toate firele'
  - - lipseste textul: 'TEST READY'
  - | [  11.250] ERR   PANIC: test: raport-lung: consola nu ajunge la celelalte fire (11 randuri de asteptat)
- `auto-urgenta`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 9s; texte gasite 8 din 9; ultimul rand: '[   7.590] INFO  reboot: incerc ACPI RESET_REG (io 0xcf9 <- 0x0f)'; liniste pe serial 0s; QEMU a avut 5s de procesor; incarcarea 11.4 pe 16 nuclee
  - - lipseste textul: 'oprire de urgenta (limita automata): gata (oprire sigura dupa'

## 2026-12-23 05:37 · `7058a3e` · picat:  auto-urgenta  
- `auto-urgenta`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 9s; texte gasite 8 din 9; ultimul rand: '[   7.390] INFO  reboot: incerc ACPI RESET_REG (io 0xcf9 <- 0x0f)'; liniste pe serial 0s; QEMU a avut 4s de procesor; incarcarea 9.4 pe 16 nuclee
  - - lipseste textul: 'oprire de urgenta (limita automata): gata (oprire sigura dupa'

## 2026-12-22 21:10 · `e12476d` · picat:  terminal2  
- `terminal2`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 16s; texte gasite 10 din 11; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 4s de procesor; incarcarea 7.6 pe 16 nuclee
  - - lipseste textul: 'terminal#2:   istoric-terminal.txt  ('
  - | [  13.440] INFO  proces: firul 20 a iesit cu codul 0
- **Laboratorul (21:50):** `terminal2` reluat singur pe `e12476d`, de 3 ori: **3 / 3 trecute**. Pică doar sub încărcare (7.6 pe 16 nuclee, 4 s de procesor în 16 s): rândul cu `istoric-terminal.txt` n-a apucat să apară. Nu e o greșeală în cod; îl urmărim la rularea `8aa44d7`.

## 2026-12-20 08:02 · `5ab06b2` · picat:  notite  
- `notite`:


## 2026-12-19 05:42 · `cfd4430` · picat:  https-real  
- `https-real`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 17s; texte gasite 2 din 7; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 5s de procesor; incarcarea 8.4 pe 16 nuclee
  - - lipseste textul: 'fetch: TLS 1.3 cu example.com (certificat verificat)'
  - - lipseste textul: 'Example Domain'
  - - lipseste textul: 'test: fetch https://example.com/ a iesit cu codul 0'

## 2026-12-19 00:38 · `5ea9e6b` · picat:  antrenare-copiaza-date  
- `antrenare-copiaza-date`:
  - - MOTIV: QEMU a iesit cu codul 1 dupa 0s, asteptat succes (33); texte gasite 0 din 16; ultimul rand: 'Is another process using the image [/home/adrian/laborator-ci/lucru/s2/build/copiaza-date.img]?'; liniste pe serial 0s; QEMU a avut 0s de procesor; incarcarea 5.4 pe 16 nuclee
  - - lipseste textul: 'TASTATURA: astept taste'
  - - lipseste textul: 'antrenare copiaza-date: sursa /usb/antrenare/stricat: 3 bucati, 2700 simboluri (6338 octeti), amprenta d7e7be972df57856'
  - - lipseste textul: 'antrenare copiaza-date: bucata_00000.bin: 2000 octeti copiati, SHA-256 bun'

## 2026-12-18 19:36 · `53d833b` · picat:  email-deschide-capcane  
- `email-deschide-capcane`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 33s, asteptat succes (33); texte gasite 13 din 13; panica: '[  31.280] ERR   PANIC: cadre pierdute dupa ELF: 48312 inainte, 50064 dupa'; liniste pe serial 0s; QEMU a avut 4s de procesor; incarcarea 1.0 pe 16 nuclee
  - | [  23.620] INFO  proces: firul 19 a iesit cu codul 0
  - | [  30.270] INFO  proces: firul 24 a iesit cu codul -9
  - | [  31.270] INFO  proces: firul 23 a iesit cu codul -9

## 2026-12-17 09:14 · `f4e638d` · picat:  raport-lung  
- `raport-lung`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 14s, asteptat succes (33); texte gasite 8 din 10; panica: '[  11.740] ERR   PANIC: test: raport-lung: consola nu ajunge la celelalte fire (10 randuri de asteptat)'; liniste pe serial 0s; QEMU a avut 14s de procesor; incarcarea 12.6 pe 16 nuclee
  - - lipseste textul: 'test: raport-lung: consola ajunge la toate firele'
  - - lipseste textul: 'TEST READY'
  - | [  11.740] ERR   PANIC: test: raport-lung: consola nu ajunge la celelalte fire (10 randuri de asteptat)

## 2026-12-16 22:30 · `e598741` · picat:  telecomanda-reporneste  
- `telecomanda-reporneste`:
  - [telecomanda-reporneste] ESUAT: clientul nu a vazut tot ce trebuia

## 2026-12-16 20:13 · `bbbfde1` · picat:  inregistrare drepturi-setari  
- `inregistrare`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 28s, asteptat succes (33); texte gasite 6 din 15; panica: '[   6.250] ERR   PANIC: test inregistrare: 531072 octeti de sunet pentru 2 s'; liniste pe serial 0s; QEMU a avut 6s de procesor; incarcarea 18.9 pe 16 nuclee
  - - lipseste textul: 'test: inregistrare:'
  - - lipseste textul: 'exista deja (nu scriu peste)'
  - - lipseste textul: 'inregistrare: folosire'
- `drepturi-setari`:
  - - MOTIV: timp depasit, oprit dupa 60s; texte gasite 0 din 3; ultimul rand: 'drepturi-modul: drepturile aprobate: refuzat'; liniste pe serial 5s; QEMU a avut 6s de procesor; incarcarea 17.8 pe 16 nuclee
  - - lipseste textul: 'DREPTURI-SETARI: captura'
  - - lipseste textul: 'test: drepturi refuz, anunt si retragere OK'
  - - lipseste textul: 'test: drepturi OK'

## 2026-12-16 11:07 · `af122d2` · picat:  telecomanda  
- `telecomanda`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 36s; texte gasite 30 din 31; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 12s de procesor; incarcarea 9.0 pe 16 nuclee
  - - lipseste textul: 'test: telecomanda: am scris 5 randuri pe ecran'
  - | [  31.690] INFO  proces: firul 20 a iesit cu codul 0
  - | [  31.700] INFO  test: ELF OK (hello a iesit cu 0, fisierele stricate refuzate, memoria eliberata)

## 2026-12-15 14:22 · `c9ccd3a` · picat:  profil prima-pornire  
- `profil`:
  - - lipseste textul: 'test: profil: terminal, poza 96x96, panou OK'
  - - lipseste textul: 'PROFIL: captura desktop'
  - - lipseste textul: 'profil: fereastra,'
  - - lipseste textul: 'PROFIL: captura fereastra'
- `prima-pornire`:
  - - lipseste textul: 'desktop: fara setari: prima pornire'
  - - lipseste textul: 'prima-pornire: deschisa (fara setari)'
  - - lipseste textul: 'prima-pornire: mai tarziu (nimic salvat)'
  - - lipseste textul: 'prima-pornire: pasul 2 (Fusul orar)'

## 2026-12-15 00:55 · `695d0d4` · picat:  kronos-gpu-antrenare-513-buget  
- `kronos-gpu-antrenare-513-buget`:
  - - lipseste textul: 'ceasul retetei fara punctele de control (P6-435 h): punctele acestei porniri 1,'
  - | [ 355.710] INFO  proces: firul 22 a iesit cu codul 0

## 2026-12-14 20:43 · `966f792` · picat:  raport  
- `raport`:
  - - lipseste textul: 'raport: /disk/raport/'
  - - lipseste textul: '1.txt scris'
  - - lipseste textul: 'automat (eroare in jurnal'
  - - lipseste textul: 'raport automat (eroare in jurnal): scris /disk/raport/'

## 2026-12-14 16:38 · `5258f94` · picat:  fs-seek  
- `fs-seek`:
  - - lipseste textul: 'proba-seek: scriere la capat (3 bucati, 5000 octeti) da'
  - - lipseste textul: 'proba-seek: citire la pozitia 2500 da'
  - - lipseste textul: 'proba-seek: pozitii gresite refuzate da'
  - - lipseste textul: 'proba-seek: scurtare la 3100 da'

## 2026-12-14 12:27 · `6a6fa7e` · picat:  auto-panica  
- `auto-panica`:
  - - lipseste textul: 'auto: lista /disk/auto/teste.txt: 3 comenzi, ceasul de siguranta 5 min'
  - - lipseste textul: 'auto: [1/3] uptime'
  - - lipseste textul: 'auto: [2/3] test-panica'
  - - lipseste textul: 'PANIC: test-panica: panica intentionata in lista automata'

## 2026-12-13 19:54 · `00a39df` · picat:  gpu-rec editor2  
- `gpu-rec`:
  - - lipseste textul: 'cyber> gpu recupereaza --x'
  - - lipseste textul: 'gpu recupereaza: optiune necunoscuta: --x'
  - - lipseste textul: 'cyber> test-gata'
  - - lipseste textul: 'TEST READY'
- `editor2`:
  - - lipseste textul: 'editor: salvat /disk/cod/b.md ('
  - - lipseste textul: 'editor: deschis /disk/cod/c.txt (0 octeti)'
  - - lipseste textul: 'editor: salvat /disk/cod/c.txt (10 octeti)'
  - - lipseste textul: 'editor: salvat /disk/cod/d.txt (1 octeti)'

## 2026-12-13 17:19 · `9898509` · picat:  navigator  
- `navigator`:
  - - lipseste textul: 'navigator: deschis https://test.cyber.local:18447/navigator (200):'
  - - lipseste textul: '3 legaturi, 1 imagini, 1 formulare'
  - - lipseste textul: 'navigator: imaginea 1 (48x32)'
  - - lipseste textul: 'NAVIGATOR: captura'

## 2026-12-12 18:25 · `e27e2b3` · picat:  copii  
- `copii`:
  - - lipseste textul: 'test: copii: 8 copii -> 7, cea mai veche in cos OK'
  - - lipseste textul: 'copii: fereastra deschisa (7 copii)'
  - - lipseste textul: 'COPII: captura'
  - - lipseste textul: 'test: copii: fereastra cu lista OK'

## 2026-12-12 11:11 · `ce28984` · picat:  copii  
- `copii`:
  - - lipseste textul: 'test: copii: 8 copii -> 7, cea mai veche in cos OK'
  - - lipseste textul: 'copii: fereastra deschisa (7 copii)'
  - - lipseste textul: 'COPII: captura'
  - - lipseste textul: 'test: copii: fereastra cu lista OK'

## 2026-12-12 07:15 · `218794b` · picat:  copii  
- `copii`:
  - - lipseste textul: 'test: copii: 8 copii -> 7, cea mai veche in cos OK'
  - - lipseste textul: 'copii: fereastra deschisa (7 copii)'
  - - lipseste textul: 'COPII: captura'
  - - lipseste textul: 'test: copii: fereastra cu lista OK'

## 2026-12-11 19:29 · `2038f7a` · picat:  inregistrare  
- `inregistrare`:
  - - lipseste textul: 'test: inregistrare:'
  - - lipseste textul: 'exista deja (nu scriu peste)'
  - - lipseste textul: 'inregistrare: folosire'
  - - lipseste textul: 'inregistrare: pornita, in /disk/inregistrari/inregistrare-001.wav'

## 2026-12-11 15:54 · `c6edce8` · picat:  ghpush  
- `ghpush`:
  - - lipseste textul: 'test: ciclu-test: eticheta q8_cols_t_v2 in profil (P6-312, P6-314: si copiile greutatilor) OK'
  - - lipseste textul: 'test: ciclu-test: forma (cu --i9, implicit c135), test-placa, recuperarea, randul real din DECIZII.md, starea si fazele dupa repornire OK'
  - - lipseste textul: 'test: live: poarta comenzilor (semnatura, numarul, o singura data, placa fara cheie) si ecoul OK'
  - - lipseste textul: 'K-7 REFUZAT: ciclu-test os-42 (ciclul de test e DEZACTIVAT: lipseste /etc/hub/permite-test-placa'

## 2026-12-11 07:01 · `fee6581` · picat:  sinc inregistrare  
- `sinc`:
  - - lipseste textul: 'test: sinc: cai, adrese, pecete, fara cheie OK'
  - - lipseste textul: 'test: sinc: ocupat si cheie gresita refuzate'
  - - lipseste textul: 'sinc: 3 trimise, 2 luate, 0 sterse aici (in cos), 1 conflicte, 1 asteapta un clic, 1 sarite'
  - - lipseste textul: 'test: sinc: runda 1: 3 trimise, 2 luate, conflictul neatins, stergerea asteapta, cel mare sarit OK'
- `inregistrare`:
  - - lipseste textul: 'test: inregistrare:'
  - - lipseste textul: 'exista deja (nu scriu peste)'
  - - lipseste textul: 'inregistrare: folosire'
  - - lipseste textul: 'inregistrare: pornita, in /disk/inregistrari/inregistrare-001.wav'

## 2026-12-11 05:18 · `774aff0` · picat:  kronos-kgr kronos-kgr-1  
- `kronos-kgr`:
  - - lipseste textul: 'biti 2185.359; bpb 4.6997'
  - - lipseste textul: '/ suma octetilor 899, ca bpb_romana_curat la Kronos'
- `kronos-kgr-1`:
  - - lipseste textul: 'biti 2185.359; bpb 4.6997'
  - - lipseste textul: '/ suma octetilor 899, ca bpb_romana_curat la Kronos'
- **notă lab (23 dec 06:02) — `auto-urgenta` e roșu ADEVĂRAT, nu încărcarea:** rulat singur de 3 ori sub lacătul de porturi pe `7058a3e`: 0 / 3. Testul (`tests/disk/auto-urgenta`) așteaptă `oprire de urgenta (limita automata): gata (oprire sigura dupa`; OS-ul scrie acum `oprire de urgenta (limita automata a listei): repornesc (opreste)`. Vine din **P6-582** (`c5b28b0`, oprirea de urgență prin punte, `kernel/src/shell/urgenta.rs` r. 606 și 790): fie textul testului trebuie adus la zi, fie limita automată a listei a trecut din „gata, oprire sigură” în „repornesc” fără să vrea. **Pentru sesiunea OS.** K-C1 merge pe `cand-801d` (`0bd3ca7`, înainte de P6-582) — nu e atinsă.
- **notă lab (23 dec 09:20):** `raport-lung` pe `5a945d7`: singur, sub lacătul de porturi, **3 / 3 trec** → încărcarea (9.7), nu cod. `auto-urgenta` rămâne roșu adevărat (P6-582, nota de la 06:02).
