# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-24 21:46 (ora României) · sesiunea 17 (cloud, fără placă; doar citire de cod și de rapoarte)

## Rundele 1–5 gata; notele de la 16:22 până la 19:04 gata. Sesiunea 17: notele 21:08 și 21:18 gata.
1. **NOU: `PUNCT-FARA-AMPRENTA.md` (nota 21:08).** Punctului 88.000 îi lipsește doar coada K5 a semnăturii (`; date ferestre … index …`). Restul semnăturii e literă cu literă cel cerut de `be9219b`: refuzul e ramura `on_disk == base_now` din `ckpt_guard::resume_data_verdict` (sigur). Amprenta se socotește din `SHA256SUMS` al pachetului de pe disc, fără nicio scriere. Dovada că punctul e pe aceleași date nu e în punct: NaN-ul refăcut la 16:24, nicio `copiaza-pachet` de atunci (probabil același S230).
   - **Mai sigur pentru punct:** OS-ul nou, care primește punctul fără amprentă doar cu `--nefinit-unde`. Paza `!nf_where` există și e probată acolo. Pe `36dee32` ar trebui refăcută, iar acolo lipsesc K2 și Z4-1.
   - **Nou de verificat:** Z4-2 (locul pe disc, ~1.754 MiB liberi), care nu era pe `36dee32`. Dacă lipsește locul, refuzul e curat.
2. **NOU: `gata/economie-motor/RISIPA.md` (nota 21:18).**
   - (1) Tabelul centrului: îi lipsesc ~13 MiB (2.410 față de `VRAM liber inainte 2397`); din cei 907 liberi, 256 sunt rezerva OS-ului.
   - (2) R-1: nimic din cele 7 zone nu trebuie să treacă de la un micro-lot la altul, doar `acc`.
   - (3) **Nou: `dlogits` f32 (192 MiB) e rezervat în arenă, dar nefolosit pe drumul nopții** (probabil, de la `xent_o16`). Ciornele înapoi (~180 MiB) pot sta în activările moarte ale stratului de deasupra. Împreună ~370 MiB, fără numere schimbate. Proba: NaN în locul lui `dlogits`, aceleași pierderi la bit.
   - (4) D-1 = `--greutati-o-data` (~2 % din pas); W / Wᵀ int8 nu sunt o dublură (alte scări).
   - (5) Placa OS ține cheile; Kronos `inferenta_bruta` reface tot contextul după 512 simboluri, iar `ModelGPT.genereaza` reface mereu.
   - (6) Matricea de vocabular e comună: cap-dW scrie, `emb_back` adună (sigur).
3. Rămân valabile: `M1-SEARA.md`, `gata/economie/` (`citeste-raport`), `DP-DISEARA.md`, `PUNCT-88000.md`, `PAZA-NAN.md`, `NOAPTEA-B.md`, `NOAPTEA-A2.md`, `VERIFICA-NOAPTE.md`, `PARITATE-8.md`, `M1-BLOCAT.md`, `B-PORNIRE.md`.

PREDARE → centru (→ cyber-universe): `echipa-25/e25-revizie-motor/PUNCT-FARA-AMPRENTA.md`. Se verifică la proba următoare: rândul `REIAU … dupa pasul 88000`, apoi `puncte de control scrise in aceasta rulare: 0` și același sha256 `e01eb2b4…` la început și la sfârșit.
PREDARE → centru (→ cyber-gpu, cyber-universe): `echipa-25/e25-revizie-motor/gata/economie-motor/RISIPA.md` (R-3a / R-3b / R-3c, D-1, fiecare cu proba și predicția). Se verifică întâi R-3a: NaN în locul lui `dlogits`, aceleași pierderi la bit pe 200 de pași.

## Ce urmează
- Rapoartele M-1 (18:41) și `--nefinit-unde`: când apar în hub, se citesc față de `M1-SEARA.md` §3 și `PAZA-NAN.md`, cu `citeste-raport` întâi.
- Când vine tabelul R-3 al lui Cyber-GPU (`BUGETUL-PASULUI.md`): îl pun lângă §3 din `RISIPA.md`.

## Blocaje: niciunul.
