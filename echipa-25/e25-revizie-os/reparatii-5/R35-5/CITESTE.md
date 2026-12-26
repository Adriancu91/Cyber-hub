# R35-5 — calea pentru noaptea A2 reluată din 88.000: copia punctului + primirea lui de o rulare care scrie

Scris de `e25-revizie-os`, trecerea 35 (2026-12-26). Față de `9cc7becb`. **Nescris în depozitul OS-ului**: sesiunea OS hotărăște dacă îl aplică.
Nu e o greșeală reparată. E drumul care lipsește: azi rândul nopții nu poate porni din 88.000, oricum ar fi scris (`NOAPTE-9cc7bec.md` (4)).

## Ce schimbă
1. **Comanda nouă de listă `antrenare punct-pastreaza`** (`kernel/src/shell/antrenare_punct_pastreaza.rs`, fișier nou):
   - copiază `/disk/antrenare/punct-513/punct.ck` în `/disk/antrenare/punct-513-pastrat/punct-pas-<N>.ck`;
   - scrie întâi în `….tmp`, apoi îl redenumește, golește discul și recitește copia întreagă. SHA-256-ul ei trebuie să fie cel al punctului, citit din nou;
   - **punctul doar se citește**;
   - nu scrie niciodată peste o copie care există deja: dacă are aceiași octeți, „DEJA PASTRAT”, nimic scris; dacă are alți octeți, refuz;
   - șterge doar propriul `.tmp`;
   - cere `/disk/cyber.rw` și loc pe disc: mărimea punctului + 256 MiB.
   Rândul din raport: `PASTRAT: … (pasul 88000, … octeti, sha256 <64 de cifre>), recitit intreg …; punctul neatins`. Centrul compară cifrele cu `e01eb2b4…94fde9a`.
2. **Primirea îngustă** (`gpu_i14.rs`, funcția nouă `ckpt_513_kept_before_k5`, apelată chiar înainte de `ckpt_513_find`):
   - Privește doar o rulare care scrie: fără `--nefinit-unde`, care nu e probă.
   - Un punct scris înainte de K5 e primit **numai dacă** sunt adevărate toate condițiile:
     - punctul n-are amprenta datelor;
     - semnătura lui e cea a rândului de azi fără amprentă;
     - punctul e la mijlocul rulării (fără `oprit`);
     - e `fel` #513;
     - copia lui stă în `punct-513-pastrat/`, cu aceeași mărime și același SHA-256 citit acum (~30 s pentru ambele fișiere, o singură dată).
   - Restul verificărilor lui `ckpt_513_find` rămân: startul, pasul, cele cinci zone K2.
   - Raportul spune: `PRIMIT pentru o rulare care scrie, fiindca are copia intreaga … (sha256 …, R35-5); primul punct al acestei rulari (cu amprenta de acum) il inlocuieste in …/punct.ck, copia ramane; amprenta datelor de acum: ferestre.bin … index.json …`.
3. `auto.rs`: lista primește `antrenare punct-pastreaza`. `shell/mod.rs`: comanda. `main.rs`: testul de pornire `antrenare_punct_pastreaza::self_test` (qemu-test).

## Ce NU schimbă
- `--nefinit-unde` (R14-1, P626b): același drum, același rând de raport. Primirea nouă nici nu e întrebată (`if nf_where || probe { None }`).
- Probele (≤ 26.000 de pași, `punct-proba.ck`) nu se schimbă.
- Fără copie, rândul nopții e refuzat ca azi (`trecerea la simboluri … REFUZATA inainte de primul pas`).
- Un punct cu amprentă nu mai e citit de două ori: `ckpt_513_kept_before_k5` iese înainte de orice SHA-256 dacă punctul are amprentă.
- `ckpt_513_guard`, acordul `punct-nou`, `antrenare model-513`, `roteste` nu sunt atinse. Dosarul copiei nu e citit de nimic altceva.
- Semnătura, punctele scrise după (cu amprenta de azi), paza și cheile ei rămân cum sunt.

## Ce s-a probat aici (procesor, fără QEMU, fără placă)
- `git apply --check` pe `9cc7becb`: trece. `reparatie.diff`: 284 de rânduri.
- `cargo check --release`: 0 erori, 45 de avertismente, cât baza. Cu `--features qemu-test,test-gpu-sim`: 0 erori, 108, cât baza. Niciun avertisment în fișierele noi.
- `test_r35_5.py` → `IESIRE.txt`: **12 / 12**. E un model al deciziei de pornire, după rândurile citate în fișier, nu nucleul. Ce arată:
  - azi: rândul nopții e refuzat, cu sau fără o copie pusă de mână;
  - P626b nu se schimbă;
  - reparat, fără copie: tot refuz;
  - copia: punctul rămâne neatins, iar a doua copie nu mai scrie nimic;
  - cu copia, rândul nopții e primit și scrie `punct.ck` la 92.000;
  - o copie cu un singur octet altfel nu e primită și nici rescrisă;
  - alt rând, chiar cu copie: refuz.

## Ce mai trebuie în QEMU (sesiunea OS)
1. `tools/test.sh boot`: testul nou `antrenare punct-pastreaza (R35-5) … OK`, scris de mine. **Nerulat**: e prima lui rulare.
2. Un scenariu `--lungi`, de exemplu `-513-k5-pastrat`, în care:
   - se scrie un punct #513 fără coada K5 (ca `ckpt_513_guard_self_test`);
   - rândul `--faza-bucati` pe simboluri e refuzat;
   - urmează `antrenare punct-pastreaza`;
   - același rând: `PRIMIT pentru o rulare care scrie`, `REIAU`, apoi primul punct cu amprenta și cu cheile pazei;
   - copia e neatinsă (același SHA-256).
3. Același scenariu cu un octet schimbat în copie: refuz, copia neatinsă.

## Lista nopții, cu reparația (de verificat cu unealta `proba --pastreaza` pe commitul care o are)
```
ceas 30
ore-max <N, al centrului>
antrenare punct-513
antrenare punct-pastreaza
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit --garda-scara
antrenare punct-513
```
Unealta `proba` primește lista doar cu `--pastreaza --permite --punct-513 --permite punct.ck` (scrie în `punct.ck`: hotărârea centrului) și doar pe un OS cu R35-5. Cazul 34 al testelor ei, pe `9cc7becb` + R35-5 local, dă exact lista de mai sus (`PRIMIT de ciclu.rs`).
