# Roșu pe `main` în bucla de teste de pe TUF

Scris de `laborator-tuf/ci/nota-rosu.sh` la fiecare rulare roșie a lui `main` (C-193 nr. 3). Pentru sesiunea OS: ce scenariu a picat și primele rânduri din jurnalul lui. Un roșu cu „temporizator: … întreruperi într-o secundă” e de la încărcarea TUF, nu din cod. Cel mai nou e primul.

<!-- note -->

## 2027-01-01 18:14 · `e7141dd` · picat:  player navigator-public update  
- `player`:

- `navigator-public`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 483s; texte gasite 12 din 14; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 8s de procesor; incarcarea 15.5 pe 16 nuclee
  - - lipseste textul: 'navigator: deschis https://ro.wikipedia.org/wiki/Cluj-Napoca (200):'
  - - lipseste textul: 'titlu: Cluj-Napoca - Wikipedia'
  - | [ 474.160] INFO  proces: firul 17 a iesit cu codul 0
- `update`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 130s, asteptat succes (33); texte gasite 57 din 63; panica: '[ 104.590] ERR   PANIC: test: nucleul placii a esuat'; liniste pe serial 0s; QEMU a avut 12s de procesor; incarcarea 12.9 pe 16 nuclee
  - - lipseste textul: 'actualizeaza: nucleul care lucreaza cu placa video (kernel-gpu-scrie)'
  - - lipseste textul: 'test: actualizare: discul cu pornitor: Limine inlocuit, pornitorul neatins, boot/vechi/ poate porni singura OK'
  - - lipseste textul: 'test: actualizare: nucleul placii (peste 12 MiB) inlocuit'

## 2027-01-01 09:25 · `13bfbb7` · picat:  kronos-gpu-argmax-top-d2 ghpush kronos-gpu-argmax-top32 kronos-gpu-ln32-singur antrenare-copiaza-pachet kronos-gpu-ram-vram pregateste-disc web  
- `kronos-gpu-argmax-top-d2`:
  - - MOTIV: timp depasit, oprit dupa 1333s; texte gasite 16 din 17; ultimul rand: 'cyber> gpu l'; liniste pe serial 1289s; QEMU a avut 15s de procesor; incarcarea 5.5 pe 16 nuclee
  - - lipseste textul: 'TEST READY'
  - | [  35.310] INFO  proces: firul 20 a iesit cu codul 0
- `ghpush`:
  - - MOTIV: timp depasit, oprit dupa 1331s; texte gasite 125 din 166; ultimul rand: '[  39.650] INFO  drepturi: gh-trimite a cerut /etc/github.token'; liniste pe serial 1289s; QEMU a avut 8s de procesor; incarcarea 5.5 pe 16 nuclee
  - - lipseste textul: 'test: coada OS (P6-550): randul actualizare asteapta cheia'
  - - lipseste textul: 'test: coada OS (P6-549): lista intreaga GATA / refuzata, taiata, oprita de urgenta, asteptarea unei reporniri OK'
  - - lipseste textul: 'test: ciclu-test: refuzat fara cheile lui Adrian, oprit curat la actualizare OK'
- `kronos-gpu-argmax-top32`:
  - - MOTIV: timp depasit, oprit dupa 1295s; texte gasite 1 din 16; ultimul rand: 'cyber> gpu'; liniste pe serial 1289s; QEMU a avut 5s de procesor; incarcarea 5.5 pe 16 nuclee
  - - lipseste textul: 'gpu argmax-sim: fara copie (SIMULARE'
  - - lipseste textul: 'gpu lipit-sim: ln-32 singur (SIMULARE'
  - - lipseste textul: 'gpu dieta-sim: pornita (SIMULARE'
- `kronos-gpu-ln32-singur`:
  - - MOTIV: timp depasit, oprit dupa 1329s; texte gasite 14 din 14; ultimul rand: 'cyber> test-g'; liniste pe serial 1289s; QEMU a avut 15s de procesor; incarcarea 5.5 pe 16 nuclee
  - | [  31.510] INFO  proces: firul 20 a iesit cu codul 0
- `antrenare-copiaza-pachet`:
  - - MOTIV: timp depasit, oprit dupa 1341s; texte gasite 18 din 29; ultimul rand: 'cyber> a'; liniste pe serial 1289s; QEMU a avut 6s de procesor; incarcarea 5.5 pe 16 nuclee
  - - lipseste textul: 'antrenare copiaza-pachet: REFUZAT: sursa /disk/antrenare/pachet e pe discul propriu'
  - - lipseste textul: 'folosire: antrenare copiaza-pachet [sursa]'
  - - lipseste textul: 'antrenare copiaza-pachet: REFUZAT: sursa /usb/antrenare/pachete/s9/SHA256SUMS:'
- `kronos-gpu-ram-vram`:
  - - MOTIV: timp depasit, oprit dupa 1299s; texte gasite 2 din 12; ultimul rand: 'cyber> run krono'; liniste pe serial 1289s; QEMU a avut 5s de procesor; incarcarea 5.5 pe 16 nuclee
  - - lipseste textul: 'Scrie DA (litere mari)'
  - - lipseste textul: 'gpu: kronos --gpu: confirmat cu DA'
  - - lipseste textul: 'motorul de copiere (AMPERE_DMA_COPY_B) alocat pe canalul de lucru: obiectul'
- `pregateste-disc`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 8s, asteptat succes (33); texte gasite 4 din 10; panica: '[   4.720] ERR   PANIC: test pregatire: formatarea'; liniste pe serial 0s; QEMU a avut 7s de procesor; incarcarea 10.0 pe 16 nuclee
  - - lipseste textul: 'pregateste-disc: GATA: disc'
  - - lipseste textul: 'test: pregatire: tabela, EFI, NTFS si partitia mica neatinse (sume la fel)'
  - - lipseste textul: 'test: pregatire: FAT32 deschis de OS, cu cyber.rw'
- `web`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 13s, asteptat succes (33); texte gasite 1 din 86; panica: '[   1.310] ERR   PANIC: temporizator: [43, 21, 43] intreruperi intr-o secunda la 3 masuratori (asteptat 100)'; liniste pe serial 0s; QEMU a avut 4s de procesor; incarcarea 20.5 pe 16 nuclee
  - - lipseste textul: 'web: deschid https://test.cyber.local:18447/'
  - - lipseste textul: 'web: 1052 octeti, 23 randuri, 4 legaturi'
  - - lipseste textul: '== Pagina de test Cyber =='

## 2026-12-31 19:38 · `370a3c1` · picat:  kronos-fereastra  
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 36s, asteptat succes (33); texte gasite 34 din 66; panica: '[  34.660] ERR   PANIC: test kronos fereastra: Esc pe lista a inchis fereastra'; liniste pe serial 0s; QEMU a avut 5s de procesor; incarcarea 7.0 pe 16 nuclee
  - - lipseste textul: 'kronos: fereastra: lista de modele:'
  - - lipseste textul: 'test: kronos fereastra: Modele Kronos deschide lista, Esc inapoi la chat OK'
  - - lipseste textul: 'kronos: fereastra: in lista'

## 2026-12-31 16:39 · `72ee8c1` · picat:  kronos-fereastra  
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 37s, asteptat succes (33); texte gasite 34 din 66; panica: '[  35.260] ERR   PANIC: test kronos fereastra: Esc pe lista a inchis fereastra'; liniste pe serial 0s; QEMU a avut 7s de procesor; incarcarea 9.4 pe 16 nuclee
  - - lipseste textul: 'kronos: fereastra: lista de modele:'
  - - lipseste textul: 'test: kronos fereastra: Modele Kronos deschide lista, Esc inapoi la chat OK'
  - - lipseste textul: 'kronos: fereastra: in lista'

## 2026-12-31 13:40 · `0b8b984` · picat:  kronos-fereastra  
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 37s, asteptat succes (33); texte gasite 34 din 66; panica: '[  34.920] ERR   PANIC: test kronos fereastra: Esc pe lista a inchis fereastra'; liniste pe serial 0s; QEMU a avut 5s de procesor; incarcarea 7.1 pe 16 nuclee
  - - lipseste textul: 'kronos: fereastra: lista de modele:'
  - - lipseste textul: 'test: kronos fereastra: Modele Kronos deschide lista, Esc inapoi la chat OK'
  - - lipseste textul: 'kronos: fereastra: in lista'

## 2026-12-31 10:25 · `af93e68` · picat:  kronos-fereastra  
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 37s, asteptat succes (33); texte gasite 34 din 66; panica: '[  35.080] ERR   PANIC: test kronos fereastra: Esc pe lista a inchis fereastra'; liniste pe serial 0s; QEMU a avut 6s de procesor; incarcarea 8.4 pe 16 nuclee
  - - lipseste textul: 'kronos: fereastra: lista de modele:'
  - - lipseste textul: 'test: kronos fereastra: Modele Kronos deschide lista, Esc inapoi la chat OK'
  - - lipseste textul: 'kronos: fereastra: in lista'

## 2026-12-31 07:10 · `2d0daf7` · picat:  kronos-fereastra  
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 37s, asteptat succes (33); texte gasite 34 din 66; panica: '[  35.080] ERR   PANIC: test kronos fereastra: Esc pe lista a inchis fereastra'; liniste pe serial 0s; QEMU a avut 6s de procesor; incarcarea 9.0 pe 16 nuclee
  - - lipseste textul: 'kronos: fereastra: lista de modele:'
  - - lipseste textul: 'test: kronos fereastra: Modele Kronos deschide lista, Esc inapoi la chat OK'
  - - lipseste textul: 'kronos: fereastra: in lista'

## 2026-12-31 04:09 · `e1d0c6b` · picat:  kronos-fereastra  
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 8s, asteptat succes (33); texte gasite 4 din 62; panica: '[   5.940] ERR   PANIC: test kronos fereastra: n-am prins fereastra cat Kronos scrie'; liniste pe serial 0s; QEMU a avut 6s de procesor; incarcarea 9.5 pe 16 nuclee
  - - lipseste textul: 'test: kronos fereastra: cat Kronos scrie, randul de scris e gol (RO65-1) OK'
  - - lipseste textul: 'kronos: fereastra: marime noua'
  - - lipseste textul: 'kronos: fereastra: 1 schimbari de marime cat a scris, istoricul recitit in desen de 0 ori (RO70-1)'

## 2026-12-31 01:09 · `103cfa4` · picat:  kronos-fereastra  
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 8s, asteptat succes (33); texte gasite 4 din 53; panica: '[   5.580] ERR   PANIC: test kronos fereastra: n-am prins fereastra cat Kronos scrie'; liniste pe serial 0s; QEMU a avut 5s de procesor; incarcarea 10.7 pe 16 nuclee
  - - lipseste textul: 'test: kronos fereastra: cat Kronos scrie, randul de scris e gol (RO65-1) OK'
  - - lipseste textul: 'kronos: fereastra: marime noua'
  - - lipseste textul: 'kronos: fereastra: 1 schimbari de marime cat a scris, istoricul recitit in desen de 0 ori (RO70-1)'

## 2026-12-30 22:08 · `8c2fc59` · picat:  navigator-public kronos-fereastra  
- `navigator-public`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 482s; texte gasite 12 din 14; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 7s de procesor; incarcarea 10.8 pe 16 nuclee
  - - lipseste textul: 'navigator: deschis https://ro.wikipedia.org/wiki/Cluj-Napoca (200):'
  - - lipseste textul: 'titlu: Cluj-Napoca - Wikipedia'
  - | [ 473.340] INFO  proces: firul 17 a iesit cu codul 0
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 8s, asteptat succes (33); texte gasite 4 din 48; panica: '[   5.950] ERR   PANIC: test kronos fereastra: n-am prins fereastra cat Kronos scrie'; liniste pe serial 0s; QEMU a avut 5s de procesor; incarcarea 3.2 pe 16 nuclee
  - - lipseste textul: 'test: kronos fereastra: cat Kronos scrie, randul de scris e gol (RO65-1) OK'
  - - lipseste textul: 'kronos: fereastra: marime noua'
  - - lipseste textul: 'kronos: fereastra: 1 schimbari de marime cat a scris, istoricul recitit in desen de 0 ori (RO70-1)'

## 2026-12-30 18:55 · `34acfcb` · picat:  kronos-fereastra  
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 8s, asteptat succes (33); texte gasite 4 din 48; panica: '[   5.870] ERR   PANIC: test kronos fereastra: n-am prins fereastra cat Kronos scrie'; liniste pe serial 0s; QEMU a avut 6s de procesor; incarcarea 9.0 pe 16 nuclee
  - - lipseste textul: 'test: kronos fereastra: cat Kronos scrie, randul de scris e gol (RO65-1) OK'
  - - lipseste textul: 'kronos: fereastra: marime noua'
  - - lipseste textul: 'kronos: fereastra: 1 schimbari de marime cat a scris, istoricul recitit in desen de 0 ori (RO70-1)'

## 2026-12-30 15:46 · `48e9b5b` · picat:  kronos-fereastra  
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 8s, asteptat succes (33); texte gasite 4 din 37; panica: '[   6.020] ERR   PANIC: test kronos fereastra: n-am prins fereastra cat Kronos scrie'; liniste pe serial 0s; QEMU a avut 6s de procesor; incarcarea 9.0 pe 16 nuclee
  - - lipseste textul: 'test: kronos fereastra: cat Kronos scrie, randul de scris e gol (RO65-1) OK'
  - - lipseste textul: 'kronos: fereastra: marime noua'
  - - lipseste textul: 'kronos: fereastra: 1 schimbari de marime cat a scris, istoricul recitit in desen de 0 ori (RO70-1)'

## 2026-12-30 12:37 · `4c7332f` · picat:  sunet kronos-fereastra  
- `sunet`:

- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 8s, asteptat succes (33); texte gasite 4 din 27; panica: '[   5.810] ERR   PANIC: test kronos fereastra: n-am prins fereastra cat Kronos scrie'; liniste pe serial 0s; QEMU a avut 5s de procesor; incarcarea 8.5 pe 16 nuclee
  - - lipseste textul: 'test: kronos fereastra: cat Kronos scrie, randul de scris e gol (RO65-1) OK'
  - - lipseste textul: 'test: kronos fereastra: 2 intrebari tastate, 2 raspunsuri in istoric OK'
  - - lipseste textul: 'KRONOS-FEREASTRA: captura'

## 2026-12-30 09:36 · `9798637` · picat:  kronos-fereastra  
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 8s, asteptat succes (33); texte gasite 3 din 14; panica: '[   5.550] ERR   PANIC: test kronos fereastra: n-am prins fereastra cat Kronos scrie'; liniste pe serial 0s; QEMU a avut 5s de procesor; incarcarea 8.1 pe 16 nuclee
  - - lipseste textul: 'test: kronos fereastra: cat Kronos scrie, randul de scris e gol (RO65-1) OK'
  - - lipseste textul: 'test: kronos fereastra: 2 intrebari tastate, 2 raspunsuri in istoric OK'
  - - lipseste textul: 'KRONOS-FEREASTRA: captura'

## 2026-12-30 06:36 · `e08940e` · picat:  kronos-fereastra  
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 8s, asteptat succes (33); texte gasite 1 din 12; panica: '[   5.900] ERR   PANIC: test kronos fereastra: n-am prins fereastra cat Kronos scrie'; liniste pe serial 0s; QEMU a avut 6s de procesor; incarcarea 9.6 pe 16 nuclee
  - - lipseste textul: 'test: kronos fereastra: cat Kronos scrie, randul de scris e gol (RO65-1) OK'
  - - lipseste textul: 'test: kronos fereastra: 2 intrebari tastate, 2 raspunsuri in istoric OK'
  - - lipseste textul: 'KRONOS-FEREASTRA: captura'

## 2026-12-30 03:46 · `af1bf9f` · picat:  kronos-fereastra  
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 8s, asteptat succes (33); texte gasite 1 din 12; panica: '[   5.990] ERR   PANIC: test kronos fereastra: n-am prins fereastra cat Kronos scrie'; liniste pe serial 0s; QEMU a avut 6s de procesor; incarcarea 9.5 pe 16 nuclee
  - - lipseste textul: 'test: kronos fereastra: cat Kronos scrie, randul de scris e gol (RO65-1) OK'
  - - lipseste textul: 'test: kronos fereastra: 2 intrebari tastate, 2 raspunsuri in istoric OK'
  - - lipseste textul: 'KRONOS-FEREASTRA: captura'

## 2026-12-30 00:45 · `b010337` · picat:  urgenta telecomanda-cec3 kronos-fereastra  
- `urgenta`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 11s, asteptat succes (33); texte gasite 7 din 19; panica: '[   8.540] ERR   PANIC: test: urgenta: runda 2: "live/urgenta.md nu s-a putut lua din hub (codul -1)"'; liniste pe serial 0s; QEMU a avut 5s de procesor; incarcarea 11.2 pe 16 nuclee
  - - lipseste textul: 'test: urgenta: AS REPORNI acum (cererea 4, nivelul opreste-acum, repornire normala)'
  - - lipseste textul: 'test: urgenta: AS REPORNI acum (cererea 5, nivelul reporneste, 0xCF9 intai)'
  - - lipseste textul: 'oprire de urgenta: cererea 6 REFUZATA: nivel necunoscut'
- `telecomanda-cec3`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 57s; texte gasite 11 din 15; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 7s de procesor; incarcarea 12.0 pe 16 nuclee
  - - lipseste textul: 'telecomanda: ecranul ascuns cat parola e pe ecran'
  - - lipseste textul: 'telecomanda: CONTROL PORNIT'
  - - lipseste textul: 'clientul a spus gata'
- `kronos-fereastra`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 8s, asteptat succes (33); texte gasite 1 din 12; panica: '[   5.930] ERR   PANIC: test kronos fereastra: n-am prins fereastra cat Kronos scrie'; liniste pe serial 0s; QEMU a avut 6s de procesor; incarcarea 8.8 pe 16 nuclee
  - - lipseste textul: 'test: kronos fereastra: cat Kronos scrie, randul de scris e gol (RO65-1) OK'
  - - lipseste textul: 'test: kronos fereastra: 2 intrebari tastate, 2 raspunsuri in istoric OK'
  - - lipseste textul: 'KRONOS-FEREASTRA: captura'

## 2026-12-29 21:42 · `d972682` · picat:  navigator-public  
- `navigator-public`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 479s; texte gasite 12 din 14; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 17s de procesor; incarcarea 13.5 pe 16 nuclee
  - - lipseste textul: 'navigator: deschis https://docs.python.org/3/tutorial/introduction.html (200):'
  - - lipseste textul: 'titlu: 3. An Informal Introduction to Python'
  - | [ 474.350] INFO  proces: firul 17 a iesit cu codul 0

## 2026-12-29 12:21 · `881b6cc` · picat:  telecomanda-cec3 telecomanda  
- `telecomanda-cec3`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 56s; texte gasite 11 din 15; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 6s de procesor; incarcarea 11.0 pe 16 nuclee
  - - lipseste textul: 'telecomanda: ecranul ascuns cat parola e pe ecran'
  - - lipseste textul: 'telecomanda: CONTROL PORNIT'
  - - lipseste textul: 'clientul a spus gata'
- `telecomanda`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 29s; texte gasite 31 din 32; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 7s de procesor; incarcarea 9.1 pe 16 nuclee
  - - lipseste textul: 'test: telecomanda: am scris 5 randuri pe ecran'
  - | [  25.910] INFO  proces: firul 20 a iesit cu codul 0
  - | [  25.910] INFO  test: ELF OK (hello a iesit cu 0, fisierele stricate refuzate, memoria eliberata)

## 2026-12-29 07:59 · `62a6ed6` · picat:  telecomanda https-real  
- `telecomanda`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 26s; texte gasite 31 din 32; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 5s de procesor; incarcarea 6.3 pe 16 nuclee
  - - lipseste textul: 'test: telecomanda: am scris 5 randuri pe ecran'
  - | [  23.830] INFO  proces: firul 20 a iesit cu codul 0
  - | [  23.830] INFO  test: ELF OK (hello a iesit cu 0, fisierele stricate refuzate, memoria eliberata)
- `https-real`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 19s; texte gasite 2 din 7; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 6s de procesor; incarcarea 10.2 pe 16 nuclee
  - - lipseste textul: 'fetch: TLS 1.3 cu example.com (certificat verificat)'
  - - lipseste textul: 'Example Domain'
  - - lipseste textul: 'test: fetch https://example.com/ a iesit cu codul 0'

## 2026-12-28 09:29 · `1a5ebc1` · picat:  navigator-public telecomanda  
- `navigator-public`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 479s; texte gasite 6 din 14; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 8s de procesor; incarcarea 10.8 pe 16 nuclee
  - - lipseste textul: 'navigator: deschis https://example.com/ (200):'
  - - lipseste textul: 'titlu: Example Domain'
  - - lipseste textul: 'navigator: deschis https://docs.python.org/3/tutorial/introduction.html (200):'
- `telecomanda`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 28s; texte gasite 31 din 32; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 6s de procesor; incarcarea 8.4 pe 16 nuclee
  - - lipseste textul: 'test: telecomanda: am scris 5 randuri pe ecran'
  - | [  25.920] INFO  proces: firul 20 a iesit cu codul 0
  - | [  25.920] INFO  test: ELF OK (hello a iesit cu 0, fisierele stricate refuzate, memoria eliberata)

## 2026-12-27 12:23 · `84701ee` · picat:  hw-lista  
- `hw-lista`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 12s, asteptat succes (33); texte gasite 1 din 40; panica: '[   2.060] ERR   PANIC: temporizator: [41, 43, 68] intreruperi intr-o secunda la 3 masuratori (asteptat 100)'; liniste pe serial 0s; QEMU a avut 5s de procesor; incarcarea 15.6 pe 16 nuclee
  - - lipseste textul: 'TASTATURA: astept taste'
  - - lipseste textul: '== hw lista (doar citiri, nicio scriere in dispozitive) =='
  - - lipseste textul: 'procesor:'

## 2026-12-27 03:46 · `515b191` · picat:  CANDIDAT PICAT: 515b191 — verifica-rand (dupa 165 min 10 s) 

## 2026-12-27 01:01 · `0c7b63f` · picat:  raport-lung lucrare telecomanda  
- `raport-lung`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 14s, asteptat succes (33); texte gasite 8 din 10; panica: '[  10.730] ERR   PANIC: test: raport-lung: consola nu ajunge la celelalte fire (12 randuri de asteptat)'; liniste pe serial 0s; QEMU a avut 15s de procesor; incarcarea 12.9 pe 16 nuclee
  - - lipseste textul: 'test: raport-lung: consola ajunge la toate firele'
  - - lipseste textul: 'TEST READY'
  - | [  10.730] ERR   PANIC: test: raport-lung: consola nu ajunge la celelalte fire (12 randuri de asteptat)
- `lucrare`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 17s; texte gasite 18 din 19; ultimul rand: '[  15.620] INFO  reboot: incerc ACPI RESET_REG (io 0xcf9 <- 0x0f)'; liniste pe serial 0s; QEMU a avut 7s de procesor; incarcarea 10.3 pe 16 nuclee
  - - lipseste textul: 'lucrare proba: raport (in lucru): /disk/raport/lucrare-proba-'
- `telecomanda`:
  - - MOTIV: QEMU a iesit cum trebuia dupa 27s; texte gasite 31 din 32; ultimul rand: 'TEST READY'; liniste pe serial 0s; QEMU a avut 5s de procesor; incarcarea 6.4 pe 16 nuclee
  - - lipseste textul: 'test: telecomanda: am scris 5 randuri pe ecran'
  - | [  24.410] INFO  proces: firul 20 a iesit cu codul 0
  - | [  24.410] INFO  test: ELF OK (hello a iesit cu 0, fisierele stricate refuzate, memoria eliberata)

## 2026-12-25 02:51 · `49ad128` · picat:  CANDIDAT PICAT: 49ad128 — verifica-rand (dupa 162 min 1 s) 

## 2026-12-25 00:09 · `b04649d` · picat:  CANDIDAT PICAT: b04649d — verifica-rand (dupa 159 min 16 s) 

## 2026-12-24 06:30 · `3c98c06` · picat:  antrenare-copiaza-pachet kronos-gpu-argmax-top-d2 navigator-public  
- `antrenare-copiaza-pachet`:
  - - MOTIV: timp depasit, oprit dupa 687s; texte gasite 23 din 29; ultimul rand: 'cyber> antrena'; liniste pe serial 614s; QEMU a avut 6s de procesor; incarcarea 1.0 pe 16 nuclee
  - - lipseste textul: 'antrenare copiaza-pachet: PACHETUL CERUT NU E PE DISC: s1; pe disc nu e niciun pachet intreg'
  - - lipseste textul: 'antrenare pachet: proba: TRECE'
  - - lipseste textul: 'antrenare copiaza-pachet: sursa /usb/antrenare/pachete/s1: 4 fisiere in SHA256SUMS'
- `kronos-gpu-argmax-top-d2`:
  - - MOTIV: timp depasit, oprit dupa 658s; texte gasite 14 din 17; ultimul rand: 'cyber> gpu argmax-'; liniste pe serial 614s; QEMU a avut 19s de procesor; incarcarea 1.0 pe 16 nuclee
  - - lipseste textul: 'gpu argmax-sim: oprita'
  - - lipseste textul: 'gpu dieta-sim: oprita'
  - - lipseste textul: 'TEST READY'
- `navigator-public`:
  - - MOTIV: timp depasit, oprit dupa 1418s; texte gasite 12 din 14; ultimul rand: '[ 370.470] INFO  mem_map: 6912 KiB la 0x1000a2800000 (3 pagini de 2 MiB, 192 de 4 KiB)'; liniste pe serial 1036s; QEMU a avut 29s de procesor; incarcarea 0.2 pe 16 nuclee
  - - lipseste textul: 'NAVIGATOR-PUBLIC: captura'
  - - lipseste textul: 'test: navigator-public OK'

## 2026-12-24 01:44 · `ca4b498` · picat:  kronos-gpu-antrenare-513-coada-pf kronos-gpu-antrenare-513-treapta-lansare kronos-gpu-antrenare-513-v9-nt-plin kronos-gpu-antrenare-513-bucati-fereastra kronos-gpu-antrenare-513-v9-plin kronos-gpu-antrenare-513-dw-lat kronos-gpu-antrenare-513-100k kronos-gpu gpu-viteza-1800 kronos-gpu-mm-tc128-v4 punte kronos-gpu-bariera kronos-gpu-strica kronos-gpu-argmax-top kronos-kgr  
- **Nota laboratorului (24 dec 01:50): 13 din cele 15 NU sunt roșii adevărate.** Au stat înghețate (SIGSTOP), iar ceasul lor a mers mai departe. Sunt trei înghețări: 22:34–23:17, când bancul aștepta candidatul (cele 7 `kronos-gpu-antrenare-513-*`, cu liniște 2600–6300 s); 23:53–00:05, după prima trecere pe baterie (`kronos-gpu`, `gpu-viteza-1800`, `kronos-gpu-mm-tc128-v4`, `punte`, cu liniște ~710–740 s); 00:08–00:15, în modul de supraviețuire (`kronos-gpu-bariera`, `kronos-gpu-strica`, cu liniște 378 s). **Nesigure, de urmărit la trecerea `3c98c06`:** `kronos-gpu-argmax-top` (fără liniște, încărcarea 6,4) și `kronos-kgr` (panică a temporizatorului: 130–165 de întreruperi pe secundă). Aceasta din urmă poate fi și efectul reluării unei mașini QEMU înghețate, care își recuperează ceasul.
- `kronos-gpu-antrenare-513-coada-pf`:
  - - MOTIV: timp depasit, oprit dupa 2773s; texte gasite 16 din 66; ultimul rand: '[  91.110] INFO  gpu: jurnal: valoare kt antrenare-mini urcarea arenei o data (us, placa) = 0x00000004'; liniste pe serial 2678s; QEMU a avut 77s de procesor; incarcarea 0.5 pe 16 nuclee
  - - lipseste textul: 'kt antrenare-513 rezidual lipit in pas rapid (1/0) = 0x00000001'
  - - lipseste textul: 'kt antrenare-513 gelu lipit in pas rapid (1/0) = 0x00000001'
  - - lipseste textul: 'kt antrenare-513 gelu inainte lipit in pas rapid (1/0) = 0x00000001'
- `kronos-gpu-antrenare-513-treapta-lansare`:
  - - MOTIV: timp depasit, oprit dupa 2987s; texte gasite 80 din 81; ultimul rand: 'cyber> gpu pas-v8'; liniste pe serial 2632s; QEMU a avut 267s de procesor; incarcarea 0.5 pe 16 nuclee
  - - lipseste textul: 'TEST READY'
  - | [ 335.250] INFO  proces: firul 20 a iesit cu codul 0
- `kronos-gpu-antrenare-513-v9-nt-plin`:
  - - MOTIV: timp depasit, oprit dupa 3024s; texte gasite 90 din 91; ultimul rand: 'cyber> gpu pas-coada-pf'; liniste pe serial 2632s; QEMU a avut 268s de procesor; incarcarea 0.5 pe 16 nuclee
  - - lipseste textul: 'TEST READY'
- `kronos-gpu-antrenare-513-bucati-fereastra`:
  - - MOTIV: timp depasit, oprit dupa 7750s; texte gasite 5 din 15; ultimul rand: 'cyber>'; liniste pe serial 6307s; QEMU a avut 19s de procesor; incarcarea 0.5 pe 16 nuclee
  - - lipseste textul: 'SIMULARE pe modelul mic): faza pe bucati (P6-519 pasul 2; SIMULARE: ferestre.bin facut in memorie, samanta 1163): 2 pasi x 2 loturi x 2 ferestre de 260 simboluri (64 pozitii x K 4 + bucata tinta); refuzate: K 1, prea putini pasi'
  - - lipseste textul: 'identice octet cu octet'
  - - lipseste textul: 'SIMULARE pe modelul mic): pasul 2: pierderea'
- `kronos-gpu-antrenare-513-v9-plin`:
  - - MOTIV: timp depasit, oprit dupa 3037s; texte gasite 90 din 91; ultimul rand: 'cyber> gpu pas-dw-sim of'; liniste pe serial 2632s; QEMU a avut 268s de procesor; incarcarea 0.5 pe 16 nuclee
  - - lipseste textul: 'TEST READY'
- `kronos-gpu-antrenare-513-dw-lat`:
  - - MOTIV: timp depasit, oprit dupa 2951s; texte gasite 34 din 88; ultimul rand: '[ 221.090] INFO  gpu: jurnal: valoare kt antrenare-513 urcarea arenei pe bucati (ms, placa) = 0x00000000'; liniste pe serial 2726s; QEMU a avut 243s de procesor; incarcarea 0.5 pe 16 nuclee
  - - lipseste textul: 'antrenare mini pe placa (arena in VRAM): TRECE (antrenarea cu arena in VRAM = oracolul)'
  - - lipseste textul: 'antrenare #513 pe placa (arena in VRAM; SIMULARE pe modelul mic) (SIMULARE): modelul vocabular 16384'
  - - lipseste textul: 'inmultirile pe mm_tc (pasul mixt, S = 16384; --mixt-513 in locul lui mm_train_tile de la --mm-placi)'
- `kronos-gpu-antrenare-513-100k`:
  - - MOTIV: timp depasit, oprit dupa 2700s; texte gasite 18 din 73; ultimul rand: '[  59.600] INFO  gpu: jurnal: valoare kt antrenare-mini urcarea arenei o data (us, placa) = 0x00000004'; liniste pe serial 4s; QEMU a avut 37s de procesor; incarcarea 2.0 pe 16 nuclee
  - - lipseste textul: 'kt antrenare-513 rezidual lipit in pas rapid (1/0) = 0x00000001'
  - - lipseste textul: 'kt antrenare-513 gelu lipit in pas rapid (1/0) = 0x00000001'
  - - lipseste textul: 'kt antrenare-513 gelu inainte lipit in pas rapid (1/0) = 0x00000001'
- `kronos-gpu`:
  - - MOTIV: timp depasit, oprit dupa 766s; texte gasite 11 din 59; ultimul rand: 'cyber> run kronos --gpu-sim --model /disk/kronos/mic_q8_0.kgr --n 5 Ana'; liniste pe serial 710s; QEMU a avut 8s de procesor; incarcarea 0.5 pe 16 nuclee
  - - lipseste textul: 'Scrie DA (litere mari)'
  - - lipseste textul: 'gpu: kronos --gpu: confirmat cu DA'
  - - lipseste textul: 'kronos: --gpu (SIMULARE): lantul ferestrei porneste, apoi 5 simboluri pe placa'
- `gpu-viteza-1800`:
  - - MOTIV: timp depasit, oprit dupa 855s; texte gasite 9 din 13; ultimul rand: 'cyber> g'; liniste pe serial 742s; QEMU a avut 45s de procesor; incarcarea 0.5 pe 16 nuclee
  - - lipseste textul: 'cyber> gpu lant --sim --viteza-1800'
  - - lipseste textul: 'gpu lant: --viteza-1800 exista doar cu --sim --ciclu-viteza'
  - - lipseste textul: 'cyber> test-gata'
- `kronos-gpu-mm-tc128-v4`:
  - - MOTIV: timp depasit, oprit dupa 742s; texte gasite 4 din 12; ultimul rand: '[  27.750] INFO  gpu: jurnal: bar0 w 0x001700: 0x00001094 <- 0x00000000 => 0x00000000'; liniste pe serial 710s; QEMU a avut 17s de procesor; incarcarea 0.5 pe 16 nuclee
  - - lipseste textul: 'proba mm_tc128_v4 (SIMULARE): programul mm_tc128_v4 (47120 octeti, SHA-256 8bd6361b65a29758..., 168 registre, blocuri de 256, 24 KiB partajati)'
  - - lipseste textul: 'proba mm_tc_v4: TRECE: 4 / 4 seturi cu aceiasi biti ca mm_tc, 1 sarite (nealiniate)'
  - - lipseste textul: 'mm_tc128_v4 set 70x130x33-tb-bias (SIMULARE): nealiniat'
- `punte`:
  - - MOTIV: timp depasit, oprit dupa 521s; texte gasite 11 din 28; ultimul rand: '[ 113.040] INFO  punte: actualizeaza · os-999 · REFUZAT: refuzat: lipseste /usb/hub/coada-reporneste (o repornire ar duce in Windows cat BIOS-ul nu porneste int'; liniste pe serial 380s; QEMU a avut 11s de procesor; incarcarea 0.8 pe 16 nuclee
  - - lipseste textul: 'REFUZAT: refuzat: lipseste cheia lui Adrian'
  - - lipseste textul: 'auto: lista pornita prin punte'
  - - lipseste textul: 'auto: dupa lista: OS-ul ramane pornit (ramai)'
- `kronos-gpu-bariera`:
  - - MOTIV: timp depasit, oprit dupa 407s; texte gasite 2 din 14; ultimul rand: 'cyber> run kronos'; liniste pe serial 378s; QEMU a avut 10s de procesor; incarcarea 0.8 pe 16 nuclee
  - - lipseste textul: 'Scrie DA (litere mari)'
  - - lipseste textul: 'gpu: kronos --gpu: confirmat cu DA'
  - - lipseste textul: 'proba barierei (SIMULARE): programul grid_barrier (1968 octeti, SHA-256 535f353705579f16..., 19 registre, blocuri de 32), 48 SM-uri active (24 TPC x 2 SM; maximele de proiect 6 GPC x 4 TPC x 2 SM), R = 1 apoi 1001'
- `kronos-gpu-strica`:
  - - MOTIV: timp depasit, oprit dupa 387s; texte gasite 1 din 16; ultimul rand: 'cyber> run kronos --gp'; liniste pe serial 378s; QEMU a avut 6s de procesor; incarcarea 0.8 pe 16 nuclee
  - - lipseste textul: 'Scrie DA (litere mari)'
  - - lipseste textul: 'gpu: kronos --gpu: confirmat cu DA'
  - - lipseste textul: 'kronos: --gpu (SIMULARE): lantul ferestrei porneste, apoi 5 simboluri pe placa'
- `kronos-gpu-argmax-top`:
  - - MOTIV: timp depasit, oprit dupa 400s; texte gasite 6 din 16; ultimul rand: '[  17.380] INFO  gpu: jurnal: bar0 w 0xb830b0: 0x00000000 <- 0x80000001 => 0x00000000'; liniste pe serial 0s; QEMU a avut 15s de procesor; incarcarea 6.4 pe 16 nuclee
  - - lipseste textul: 'kronos --gpu (lista lipita, LayerNorm nou):'
  - - lipseste textul: 'kt argmax fara copie: simbolul placii = procesorului: 9/9'
  - - lipseste textul: 'kt median citirea rezultatului (us):'
- `kronos-kgr`:
  - - MOTIV: QEMU a iesit cu esec raportat de nucleu (35) dupa 27s, asteptat succes (33); texte gasite 1 din 118; panica: '[  12.420] ERR   PANIC: temporizator: [130, 134, 165] intreruperi intr-o secunda la 3 masuratori (asteptat 100)'; liniste pe serial 0s; QEMU a avut 16s de procesor; incarcarea 16.1 pe 16 nuclee
  - - lipseste textul: 'test: consola: un bloc de randuri = aceeasi imagine ca rand cu rand'
  - - lipseste textul: 'kronos: SHA-256 638e12c898247e0bbbac8d3b8244235694065f24ef54a3c180020c804cf014df = suma asteptata'
  - - lipseste textul: 'kronos: /disk/kronos/mini-f32.kgr (f32, 0 MiB, citit in'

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
