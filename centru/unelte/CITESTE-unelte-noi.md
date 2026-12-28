# Unelte și șabloane pentru centru — e25-unelte-centru (28 dec 2026)

Scrise la cererea lui Adrian (28 dec 19:11, „Fă-ți unelte … șabloane”), după `SARCINA.md`. Totul stă aici; **centrul le mută el** în `centru/unelte/` și `centru/sabloane/`. Probele (pe o copie a hub-ului, fără `origin`): `IESIRE.txt`; ce am crezut înainte: `PREDICTIE.md`.

Toate uneltele își găsesc singure hub-ul (depozitul în care stau), deci merg și de aici, și din `centru/unelte/`. Pentru o probă pe copie: `HUB=/tmp/<copie>`; fără împins: `FARA_PUSH=1`; `tura` fără `git pull`: `FARA_RETEA=1`.

## Uneltele (`unelte/`)
| Unealta | Cum se cheamă | Ce face (o propoziție) | Ce NU face |
|---|---|---|---|
| `tura` | `tura [ore]` (implicit 3) | Un singur ecran, sub 60 de rânduri, pentru o trezire: ora, alarmele din poștă, cine e ocupat, commit-urile pe sesiune (fără centru), cererile de probă și predările noi, fișierele noi din `rezultate/`, fișierele peste limită. | Nu schimbă nimic și nu marchează poșta citită (asta face `posta --vazut`); nu citește poșta întreagă. |
| `proba-pregateste` | `proba-pregateste <cand> <fișier-listă> <nume> [depozit-OS]` | Partea de pe hârtie a unei probe: cheamă `candidat`, scoate copia OS-ului la commitul din `VERSIUNE`, trece rândurile `test-placa` prin `tools/verifica-rand.py`, face `teste.txt` (mărime + SHA-256) și textul pentru `porneste-test.txt`; la sfârșit tipărește pașii rămași. | Nu atinge stația, stickul sau hub-ul; nu cere și nu ține loc de „da”-ul lui Adrian; se oprește la primul rând refuzat. |
| `proba-note` | `proba-note <nume> <cand> <listă> "<temei>"` | Scrie dintr-o comandă rândul din `DECIZII.md` (autor „centrul”), rândul din `placa/COADA.md` și nota „WINDOWS OCUPAT” la C-205; un commit, push. | Nu pornește proba; nu scrie fără temei; refuză dacă la C-205 e deja OCUPAT (`FORTAT=1` trece peste). |
| `proba-gata` | `proba-gata <nume> ["ce a ieșit"]` | Perechea: nota „WINDOWS LIBER” la C-205 și rândul „TERMINATĂ” din `placa/COADA.md`. | Nu scrie `REZULTAT.md` (șablonul e în `sabloane/`); refuză dacă nu e nimic OCUPAT. |
| `arhiveaza` | `arhiveaza [--arata] [predare] [coada] [comenzi]` | După `REGULI.md` §9: copia întreagă în `arhiva/<data>/<nume>-<HHMM>.md` (commit separat, octeții verificați), apoi versiunea scurtă cu rândul „Istoria până la …”; socoteala rămas + mutat = început, tipărită. | Nu șterge nimic; nu rescrie secțiunile „Acum”; nu atinge rândurile sesiunilor din `COMENZI.md`; nu atinge un fișier aflat sub limită (`ORICUM=1` îl scurtează totuși). |

## Șabloanele (`sabloane/`, locurile de completat sunt `<…>`)
`trezire-centru.md` (trezirea obișnuită, cea de la 10 minute după o pornire, cea de la sfârșitul probei) · `sesiune-temporara.md` (textul de pornire al unei sesiuni ca ale Echipei 25) · `SARCINA.md` · `REZULTAT.md` (rezultatul unei probe de placă) · `mesaj-laborator.md`.

## De știut înainte de mutare (cinstit)
- **`arhiveaza` nu aduce singură `centru/PREDARE.md` sub 60 de rânduri**: pe copia de la 19:21 a rămas la 71 (jurnalul datat de la coadă are doar 14 rânduri; restul sunt secțiuni pe care le poate rescrie doar centrul). La `COMENZI.md` mută doar notele centrului mai vechi de 2 zile (2 rânduri azi) — fișierul rămâne peste 80 KB, mărimea vine din rândurile sesiunilor.
- **Conținutul lui `porneste-test.txt` nu l-am găsit scris nicăieri în hub** (probabil contează doar că fișierul există). Unealta pune un rând de recunoaștere (proba, candidatul, mărimea și suma scurtă a listei); dacă paznicul de pe stație cere alt text, se schimbă un singur `printf`.
- `proba-pregateste` cere depozitul OS clonat local (al patrulea parametru sau `OS=<cale>`), cu `rustc` la îndemână (îl folosește `verifica-rand.py`). Rândul nou din `DECIZII.md` e pus la sfârșitul fișierului, ca la `nota decizie`.
- Rândul „Istoria până la …” e pus sub titlu (cum e azi în `placa/COADA.md`), nu chiar pe primul rând.
- Probat doar aici, pe procesor, pe o copie: nimic din toate astea nu a rulat pe stație sau cu stickul.
