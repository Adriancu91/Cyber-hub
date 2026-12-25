# Rețeta `dialog-en` W3: Taskmaster-3 (TicketTalk), dialogurile scrise de un om, fără cele date gata (engleză)

Scrisă de sesiunea `biblioteca`, 26 dec 2026, 00:55. Fișa de verificare: `rafturi/discutii.md` §8b și §8e (licența,
regulile M1–M10, cele trei probe citite). **Descărcare sub 1 GB (313 MB), de text public scris de oameni, cu licența
citită → aprobată dinainte** (`HOTARARI.md`, 25 dec 09:47): `PREDARE → centru (rețetă sub 1 GB)`. Raftul **nu e
declarat „gata”**: întrebarea Î49. În hub nu e niciun text din sursă: doar adrese, mărimi, sume și numărători.

## Sursa și licența
Depozitul autorilor, `github.com/google-research-datasets/Taskmaster`, ramura `master`, prin `raw.githubusercontent.com`
(21 de cereri, câte una pe fișier). **Licența** (citită azi în `TM-3-2020/README.md`, primul rând): CC BY 4.0 — „This is
the work of Bill Byrne, Karthik Krishnamoorthi, and Saravanan Ganesh from Google LLC, made available under the Creative
Commons Attribution 4.0 License”. **Cerința:** numele autorilor și trimiterea la licență, ținute lângă date
(`README.md` se aduce și stă lângă ele). Același README spune că dialogurile sunt scrise de un singur om pentru ambele
roluri („self-dialog”) și că scenariile „Auto template” au dialogul pe jumătate dat gata — de aici M3.
| fișier (`…/master/TM-3-2020/…`) | octeți (MĂSURAT 26 dec, `Content-Length`) | SHA-256 |
|---|---|---|
| `README.md` | 8.441 | `e80b5ecc4011ef75eea94be5c3beba927e54673db25fd60fc2ca8d5a413ca928` (MĂSURAT) |
| `data/data_00.json` | 15.832.328 | `4edf97557e1aa7f654bf97994b5eae42653ef6d4f5e50136f7664d7e5cdff7b6` (MĂSURAT) |
| `data/data_01.json` | 15.881.778 | `a4fef75ec7824bb3fb29b8afe9ed63f3354b81077bb9b6f58f2349bb60d660fc` (MĂSURAT) |
| `data/data_19.json` | 15.656.271 | `7ae99d1237c25519269c3e6969ab0ecd88509828c436cbecb8a86831007c3868` (MĂSURAT) |
| `data/data_02.json` … `data_18.json` | 15.487.631 · 15.728.910 · 15.602.257 · 15.654.421 · 15.590.810 · 15.661.246 · 15.643.179 · 15.681.874 · 15.600.102 · 15.686.138 · 15.684.546 · 15.608.345 · 15.730.197 · 15.666.588 · 15.573.228 · 15.734.442 · 15.697.850 | le scrie Laboratorul (n-am adus fișierele întregi) |
| **toate 20** | **313.402.141** | — |
Dacă o sumă din cele 4 măsurate sau o mărime iese altfel (depozitul s-a schimbat), **oprire** și scris centrului.

## Cum se rulează (pe TUF, prioritate mică; ~5 s și ~330 MB de memorie SOCOTIT din 3 fișiere: 0,8 s, 50 MB MĂSURAT)
```
B=<hub>/biblioteca/unelte; D=<biblioteca-kronos>/dialog-en/taskmaster-3; U=https://raw.githubusercontent.com/google-research-datasets/Taskmaster/master/TM-3-2020
mkdir -p $D/sursa && cd $D/sursa
curl -sf --limit-rate 2M -o README.md "$U/README.md"; sleep 2
for i in 00 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19; do
  curl -sf --limit-rate 2M -o data_$i.json "$U/data/data_$i.json"; sleep 2; done
sha256sum * ; wc -c *       # = tabelul de mai sus (4 sume, 21 de mărimi); sumele celorlalte 17 se scriu în manifest
(cd $B/dialog_tm1 && cargo build --release --offline && cargo test --release --offline)    # 4 + 2 teste verzi
M=<hub>/biblioteca/retete/dialog-en/martor/tm3_martor.py
# a. proba pe cele 3 fișiere măsurate aici (aceleași numere și aceeași sumă ca mai jos)
$B/dialog_tm1/target/release/dialog_tm3 --martor $D/proba3.jsonl $D/sursa/data_00.json $D/sursa/data_01.json $D/sursa/data_19.json
# b. toate 20, programul și martorul
$B/dialog_tm1/target/release/dialog_tm3 $D/raft $D/sursa/data_*.json
python3 -I $M $D/martor.jsonl $D/sursa/data_*.json
cmp $D/raft/dialoguri.jsonl $D/martor.jsonl && sha256sum $D/raft/*
```

## Ce trebuie să iasă
- **Pasul a (MĂSURAT aici, pe aceleași 3 fișiere; o abatere = oprire):** rândul tipărit
  `{"total":3563,"M2":0,"M3":2015,"M4":80,"M5":76,"M5b":16,"M6":2,"M7":13,"M8":5,"M9":30,"M10":1,"ramase":1325,"rostiri":26812,"rostiri_goale":31,"rostiri_true":39,"cuvinte":260892}`
  și `proba3.jsonl` = **`b7e214dbcf2184626d62e018ea4d13c2a31062706dd788b9a31a45f83edcaeff`** (la octet cu martorul).
- **Pasul b (SOCOTIT din cele 3, ×20/3; regula de judecată, scrisă înainte):** `total` = 23.789 (SCRIS DE SURSĂ în README;
  o abatere de peste 0,5 % = oprire); `ramase` 8.000–9.700 de dialoguri, `cuvinte` 1,55–1,9 milioane; `M3` 52–61 % din
  total; `cmp` „la fel”. În afara acestor margini: oprire și scris centrului, fără predare.
- În hub vin doar `numaratori.json`, sumele celor 20 de fișiere și ale celor 3 ieșiri. Datele rămân pe TUF; `README.md`
  stă lângă ele (cerința licenței).

## Ce se citește (ordinea pentru cititori, dacă vreodată)
Nimic întreg: sursa e engleză (întâietatea e româna). Dacă se citește: întâi `Recommendation` (cele mai lungi, cu
păreri despre filme și oameni publici) și `Misunderstanding`, pe o probă de 1 din 20; de căutat prenumele spuse fără
tipar (2 din 90 în probele mele) și vârstele copiilor scrise fără „years old” (1 din 90).
