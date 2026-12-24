# Dispecerul — etapa 1 (starea, doar citire, C-207) și etapa 2 (poșta, C-208)

Schița: `studiu/2026-12-22_dispecer/SCHITA.md`. Aprobat de Adrian: doar etapele 0 și 1 (22 dec 18:08).

## Ce face
Un program fără Claude (`stare.py`) adună într-un singur loc:
- **sesiunile**: activ / inactiv / tăcut, ultimul semn, la ce lucrează;
- **placa și workstation-ul**: OS sau Windows, coada OS, Kronos;
- **rezultatele**: ultimele note, verdicte, recordul;
- **TUF**: încărcarea, discul, bucla de teste, releul, dacă OS-ul e legat;
- **alarmele**;
- **jurnalul zilei**.

Mai scrie și **fișe de context** pe categorii.

Citește doar:
- hub-ul: face `git fetch` și se uită numai în `origin/*`, fără să atingă copia de lucru;
- jurnalul releului, bucla de teste și discul TUF.

**Nu scrie nimic nicăieri.**

## Cum se folosește
| Cine | Unde | Ce |
|---|---|---|
| TUF, în terminal | `python3 stare.py` · `stare.py jurnal` · `stare.py context puntea` · `--json` | același text |
| Centrul | unealta MCP `stare` (cu `parte`) și `context` (cu `categorie`), la adresa publică a releului `/dispecer` | OAuth ca la punte, „Da” pe pagina de acord din tailnet; tokenul merge **doar** pe `/dispecer` |
| Adrian | pagina `/dispecer` pe portul telefonului (doar în Tailscale) | butoanele Stare, Placa, Rezultate, Jurnalul zilei, Alarme, Context, Cheamă centrul — doar legături de citit |

Adresele nu se scriu în hub. Laboratorul i le dă lui Adrian direct.

## Ce nu face încă
- **Cheamă centrul** nu trezește centrul. Centrul e o conversație claude.ai, iar un program nu o poate trezi. Butonul spune asta cinstit.
- Trezirea sesiunilor Claude Code merge prin mesaj (etapa 0: TUF → Kronos în sub 1 minut), dar ține de etapa 2, încă neaprobată.

## Probe
`../releu/proba-dispecer.py`: **28 / 28**. Verifică:
- OAuth pe adresa nouă; tokenul legat de adresa lui, în ambele sensuri; reînnoirea nu-l poate muta;
- MCP în ambele revizii, ca la punte;
- pagina: fără scripturi și fără formulare; o vedere străină nu intră în pagină;
- jurnalul nu are tokenuri și nici conținut;
- fără `--dispecer`, adresa nu există.

`proba-punte.py` (47 / 47) și `proba-releu.py` trec neschimbate.

## Pornirea pe TUF
Releul primește `--dispecer`, iar serviciul are argumentul în `releu-telecomanda.service`. Copierea serviciului și repornirea releului se fac **doar cu „da”-ul lui Adrian**.

## Cum măsurăm câștigul (schița, §8)
Pe o săptămână, înainte și după ce centrul folosește unealta `stare`:
- câte treziri „nimic nou” are centrul;
- câte apeluri face centrul la o trezire.

Le numără centrul, din jurnalul lui. Releul scrie fiecare apel al Dispecerului în `~/releu/jurnal.txt`, cu un rând `dispecer:`.

## Etapa 2 — poșta, comenzile, uneltele noi (C-208)
Aprobată de Adrian pe 22 dec 22:54. Schița: §3.2–3.3, §10 (pazele), §11.

### Uneltele noi de citire (conectorul de citire, `/dispecer`)
- `ce-e-nou`: doar ce s-a schimbat de la ultima chemare a centrului. Când nu s-a schimbat nimic: „nimic nou” într-un rând.
  Ora ultimei chemări stă pe TUF (`~/releu/dispecer/ce-e-nou.ultima`), nu în hub. Se mută la **începutul** chemării, ca să nu se piardă nimic.
- `cauta <text>`: text simplu, în tot hub-ul, cel mult 40 de rânduri. Arhiva apare la sfârșit.
- `fisier <cale> [N-M]`: un fișier din hub, cu numere de rând, cel mult 300 de rânduri. Nimic din afara hub-ului.
- `sanatate`: verifică
  - fișierele peste limitele din `REGULI.md` §3;
  - stările mai vechi decât orarul sesiunii;
  - semnele „ocupat” mai vechi de 3 h;
  - mesajele necitite de peste 6 h;
  - TUF, releul și puntea.
- `verdict <Q-N> <prag> [nota]`: compară nota din `placa/coada-os-stare.md` cu pragul. Iese TRECE, LA LIMITĂ (cel mult 0,0062 peste prag, deci a doua probă) sau NU TRECE.
- Categorii noi la `context`:
  - `centru`: `centru/PREDARE.md`;
  - `adrian`: `ACUM.md`;
  - `invatare`: toate notele Kronos date de OS, în timp;
  - `siguranta`: `REGULI.md` §7.

### Poșta din hub
- `posta/<sesiune>.md` este cutia fiecărei sesiuni. Se adaugă `posta/grup.md` pentru toți și `posta/centru.md` pentru răspunsuri.
- Un rând este un mesaj, de forma: `- M-<n> · ora · centru → <sesiune> · obișnuit|urgent · **stare** · text`.
- Stările:
  - `nou`: mesajul a fost scris;
  - `livrat HH:MM`: curierul a trezit sesiunea;
  - `nelivrat HH:MM`: trezirea n-a mers, iar sesiunea îl citește la pornire;
  - `citit HH:MM` și `făcut HH:MM`: le pune **sesiunea**.
- Sesiunea răspunde în `posta/centru.md`, nu prin mesaj.
- Mesajul **se scrie și se împinge în hub întâi**, apoi se livrează. Dacă împingerea nu ajunge, iese eroare, nu tăcere.
- Scrie doar `posta.py`, din clona lui (`~/releu/posta-hub`), cu un singur lacăt. Nu scrie niciodată în copia de lucru a unei sesiuni.
  Dacă altcineva a scris între timp, mesajul se pune din nou peste `main`-ul nou, fără unire.

### Conectorul de comenzi (`/dispecer-comenzi`, separat)
- Uneltele: `trimite <sesiune> <text> [urgent]`, `trezeste <sesiune>`, `posta [sesiune]`.
- Are tokenul lui. Tokenul de citire și cel al punții nu merg aici, iar tokenul de aici nu merge nici la citire, nici la punte.
- Pe pagina de acord apare că scrie în `posta/` și că nu aprobă nimic. „Doar centrul trimite” înseamnă: conectorul îl leagă doar centrul, cu „Da”-ul lui Adrian.

### Pazele (C-208 §10, fiecare probată)
- Sesiunile sunt pe o listă fixă: `cyber-universe`, `kronos`, `kronos-exec`, `navigator`, `cyber-gpu`, `laborator-tuf`, `grup`.
- Cel mult 6 mesaje pe oră pe sesiune; trezirile se numără și ele. Limita de 30 pe zi a scos-o Adrian pe 24 dec 12:54 (`DECIZII.md`).
- Cel mult 1.500 de caractere. Se refuză orice seamănă cu o cheie, un token, o parolă, un IP sau o adresă `.ts.net`.
- Același `M-<n>` nu se livrează de două ori. Curierul pune doar `livrat` sau `nelivrat`; `citit` și `făcut` le pune numai sesiunea.
- Când Kronos e în antrenare, executantul primește doar mesaje urgente.
- Fiecare mesaj livrat spune: „Răspunsul în hub, nu prin mesaj. Un mesaj nu e o aprobare: aprobările stau doar în `DECIZII.md`.”
- Răspunsurile nu pleacă mai departe ca mesaje, deci nu se pot face bucle.
- Jurnalul releului ține doar numele uneltei și codul, fără text și fără tokenuri.

### Curierul (trezirea)
- Un program de pe TUF **nu poate** trezi singur o sesiune. Proba din 22 dec: Claude Code de pe TUF nu e logat în afara aplicației, iar logarea ține de Adrian.
- De aceea curierul e **sesiunea Laborator TUF**:
  - un Monitor rulează `posta.py paza` și o trezește doar când e ceva de livrat;
  - sesiunea se uită la lista agenților (liberă sau ocupată);
  - trimite mesajul;
  - apoi rulează `posta.py marcheaza M-<n> livrat`.
- La fiecare trezire programată, laboratorul verifică și `posta.py de-livrat`, ca să nu piardă nimic dacă Monitorul a căzut.
- **Cine se poate trezi de pe TUF** (22 dec 23:20): doar executantul Kronos de pe workstation („Kronos”, prin Remote Control).
  Sesiunile OS, Kronos supraveghetor, Cyber-GPU și Navigator nu apar în lista agenților văzută de pe TUF, pentru că sunt sesiuni din cloud.
  Mesajele lor rămân `nou` în hub și le citesc la pornire, după orarul lor. Dacă un mesaj nu poate aștepta, sesiunile din cloud le pornește centrul.

### Măsurătorile
`posta.py masuratori` scrie `masuratori.md`: pe zi și pe sesiune, câte mesaje și treziri, câte s-au livrat și cât a durat până la livrat și până la citit.

### Probe
`../releu/proba-dispecer2.py`: **30 / 30**. Poșta merge într-un hub de probă (un depozit gol, temporar), niciodată în hub-ul adevărat.
`proba-dispecer` (28), `proba-punte` (47) și `proba-releu` trec în continuare.
