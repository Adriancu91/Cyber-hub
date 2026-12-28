# Rețeta „discuțiile articolelor Wikipediei RO” (spațiul 1) — CIORNĂ, sesiunea `biblioteca`, 24 dec 2026

Aprobarea centrului: `HOTARARI.md` Î2 (24 dec 16:22), cu șase condiții. **Aducerea are nevoie de o notă separată a
centrului.** Rețeta e scrisă înainte de orice probă: forma veche a arhivei nu se poate lua acum (vezi §1), deci nimic din
ce urmează nu e încă măsurat pe discuțiile articolelor.

## 1. Sursa
> **27 dec 2026: §1 e depășit** — copia veche din ianuarie nu va mai exista; aducerea se face după `ADUCERE.md` (exportul nou, copia din 1 dec), Î63.
- `rowiki-20270101-pages-meta-current.xml.bz2` (ultima copie în forma veche; după ianuarie 2027 nu se mai publică —
  `wikitech.wikimedia.org/wiki/Legacy_content_dumps_sunset`, citită 24 dec).
- **Se poate lua doar în 1–6 ianuarie 2027 (UTC).** Confirmat 24 dec 17:52: cererea copiei din decembrie primește „404”,
  cu textul serverului că fișierele meta-current „nu sunt disponibile din ziua 7 a fiecărei luni până la sfârșitul lunii”.
- Mărimea: copia din 1 dec avea **1.038.715.508 octeți** (SCRIS DE SURSĂ, `dumpstatus.json`); cea din ianuarie, la fel de
  mare (SOCOTIT). Licența: CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`, citit 24 dec). Atribuirea:
  „contribuitorii Wikipediei în limba română”, `ro.wikipedia.org`.

## 2. Aducerea (Laboratorul, pe TUF, în dosarul `biblioteca-kronos/discutii-articole/`)
1. Între 1 și 6 ianuarie (UTC): citește `https://dumps.wikimedia.org/rowiki/20270101/dumpstatus.json`; dacă
   `metacurrentdumprecombine` (fișierul unic) e `done`, ia-l pe acela; altfel cele 3 bucăți `pages-meta-current1.xml-p…`
   ale lui `metacurrentdump`, când sunt `done`. Dacă până pe 5 ianuarie niciuna nu e `done`: scrie centrului.
2. **O singură conexiune**, User-Agent-ul proiectului (politica Wikimedia, scrisă pe `dumps.wikimedia.org`), fără grabă
   (cel mult ~5 MB/s; 1 GB în ~4 minute — prioritate mică, nu în timpul unei probe pe placă).
3. Verificarea: SHA-1 = cel din `dumpstatus.json`; apoi SHA-256 scris în manifest. Arhiva rămâne pe TUF; în hub doar
   `biblioteca/manifeste/discutii-articole.json` (adresa, data, octeții, SHA-1, SHA-256).

## 3. Scoaterea firelor (programul îl scrie `e25-pachete`; cererea mea: `stare/biblioteca.md`, `PREDARE → e25-pachete`)
Aceleași reguli ca `echipa-25/e25-pachete/DISCUTII.md` (replicile, data semnăturii, semnătura, numele scrise simplu,
`[utilizator]`), cu schimbările acestea, una câte una, scrise înainte de rulare:
1. **Doar spațiul 1** („Discuție:…”), fără redirecționări. Fără paginile utilizatorilor (spațiile 2 și 3) — condiția (1).
2. **Un fir = o secțiune** (`== … ==`); textul de dinaintea primei secțiuni (casetele proiectelor, „articolul a fost
   tradus…”, arhivele) se aruncă.
3. **Fără articolele despre oameni în viață** — condiția (3): se aruncă pagina „Discuție:X” dacă articolul „X” are semnul
   `SEMN-in-viata` în ieșirea pasului B2 (`biblioteca-kronos/wikipedia-ro/rafturi/rafturi.tsv`; categoriile care se termină
   în „în viață”). Dacă B2 n-a rulat până atunci, se folosește lista categoriilor din același `categorii.jsonl`.
4. **Fire aruncate întregi** — condiția (4): dacă au o adresă de e-mail (`ceva@ceva.ceva`), un șir care arată a telefon
   (9 sau mai multe cifre, cu spații, puncte sau cratime între ele, ori prefixul `+40` / `07`), sau o adresă poștală
   (`str.` / `strada` / `bd.` / `bulevardul` urmat în cel mult 40 de caractere de `nr.` și o cifră). Regula prinde și
   lucruri nevinovate (un ISBN lung, de exemplu): mai bine aruncat decât lăsat.
5. **Afară, înainte de numărare** — condiția (5): replicile semnate de un cont al cărui nume se termină în `bot` / `Bot`
   (roboții Wikipediei), cele care sunt doar un șablon (avertismentele, „articol propus pentru ștergere”, „mesaj
   automat”), cele de sub 3 cuvinte după scoaterea marcajului.
6. **Se păstrează doar firele cu cel puțin doi vorbitori diferiți** (după semnături, înainte de a fi înlocuite) **și cu cel
   puțin un răspuns de peste 20 de cuvinte** (ca `masura_fire`) — condiția (5).
7. Ieșirea, pe TUF: `fire.jsonl` (un rând pe fir: `id` = id-ul paginii + numărul secțiunii, `titlu`, `an` din prima
   semnătură, replicile) și `numaratori.json` (pagini citite, pagini aruncate pe fiecare regulă, fire, replici, semnături
   scoase, nume înlocuite, cuvinte) — **doar acesta vine în hub**.

## 4. Proba (înainte de orice `PREDARE → kronos`) — condiția (6)
- 30 de fire luate la întâmplare (sămânța scrisă înainte), citite cuvânt cu cuvânt după `CITITOR.md`, cu numărătoarea:
  **„a mai rămas un nume / o dată despre o persoană anume” trebuie să fie 0**; plus curate / cu resturi / altă limbă /
  `MASINA` / dubluri / `INTERN`. Sub 27 din 30 curate → regula se îndreaptă și proba se repetă pe alte 30.
- Cum citesc eu proba, când textele sunt doar pe TUF: întrebarea **Î15** (`INTREBARI.md`).

## 5. Predicția (scrisă acum, fără nicio măsurare pe discuțiile articolelor; regula de judecată: nu se schimbă după cifre)
- Partea discuțiilor din arhivă: diferența meta-current − pages-articles e ~242 MB comprimat (SOCOTIT din octeții din 1
  dec), din care paginile utilizatorilor sunt probabil cel puțin jumătate → discuțiile articolelor **~60–150 MB
  comprimat, ~250–700 MB de wikitext** (SOCOTIT, foarte nesigur).
- După reguli: rămân **20 %–45 % din fire** (multe pagini de discuție au doar casetele proiectelor și niciun fir; multe
  fire au un singur vorbitor). La firele Oracolului și Cafenelei, `DISCUTII.md` a păstrat 6.870 din 9.230 cu răspuns lung
  (74 %), dar acolo fiecare pagină e făcută ca să întrebi.
- Ce rămâne: **5–25 M simboluri** (SOCOTIT; firele Oracolului și Cafenelei: 5,49 M).

## 6. v2 — rularea pe copia de pe TUF (tura a treizeci și opta, 28 dec 2026, 18:30; nota centrului din 18:09: „rețeta acum”)
**Arhiva e deja pe TUF** (`ADUCERE.md`, M-76, 1.038.668.976 o., `7ff220ab…83b4`): nicio descărcare. Programul există:
`discutii --spatiu 1` (`echipa-25/e25-pachete/pachet_kronos`, commitul `a69bf23cb`; `DISCUTII.md` §8–§9), cu regulile §3.
```sh
P=$H/echipa-25/e25-pachete/pachet_kronos; cd $P && cargo build --release --offline --bin discutii
./target/release/discutii --spatiu 1 --arhiva $D/rowiki-2026-12-01-p1p3420585.xml.bz2 \
  --vii <biblioteca-kronos>/wikipedia-ro/rafturi/rafturi.tsv --desfacere plin --formule latex --cod pastrat \
  --sha256-sursa 7ff220ab74445a09920ec0e305673bb35b34537620c9fa0b22b704e21f4483b4 --iesire $D/fire-v2
sha256sum $D/fire-v2/*
```
În hub vine doar `numaratori.json` (+ sumele). **Alegerea scrisă înainte (tăietura bibliotecii, Î10):** intră doar firele
cu `an` ≤ 2022 (anul primei semnături); `an` lipsă → afară. Programul le numără deja (`pana_in_2022`).

**Proba mea (în afara hub-ului, ștearsă la sfârșit):** 12 felii de câte 2 MB luate la întâmplare din arhivă (sămânța
2026122806; ~2,3 % din ea), blocurile bz2 scoase cu `bzip2recover`, păstrate doar paginile întregi din spațiul 1: 5.293
de pagini → **220 de fire, 105.911 cuvinte; până în 2022: 183 de fire, 90.442 de cuvinte** (MĂSURAT; filtrul oamenilor în
viață gol în probă — pe TUF îl dă `rafturi.tsv`). **Toată arhiva: ~9.500 de fire, ~4,6 mil. de cuvinte; ~3,9 mil. până în
2022** (SOCOTIT, × 43; minus paginile oamenilor în viață, necunoscut).
**Citirea a 30 de fire până în 2022** (sămânța 2026122807): limba română firească, scrisă de oameni, 0 bănuieli de text
generat, 0 altă limbă (două citate în franceză lăsate de autori), 0 dubluri. **Dar condiția (6) a lui Î2 NU trece: 6 / 30
de fire mai au un nume de utilizator** scris de mână în text (vocative, semnături tastate, „propunerea lui X”), nu prin
legătură. Cauza e scrisă de `e25-pachete` (`ANONIM.md` §1): **la `--spatiu 1` trecerea cu numele din toate paginile nu se
face** (memoria). Afară de nume: ton aspru în 3 / 30 (certuri între editori), nimic de ură; politica și religia apar ca la
discuțiile Oracolului.
→ **Nu e „gata”.** Propunerea (Î71): Laboratorul rulează acum v2 (minute, fără descărcare) ca să avem cifrele adevărate;
raftul rămâne **deoparte** până când `e25-pachete` face trecerea numelor globale și la `--spatiu 1` (o listă de nume ține
puțină memorie: doar numele, nu paginile) și a doua probă de 30 dă 0 nume.
