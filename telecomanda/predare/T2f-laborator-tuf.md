# PREDARE → laborator-tuf: pagina fără codul de control, și o singură foaie pentru QEMU (T2-f, C-211)

**Ce:** aceeași pagină, `telecomanda/pagina/telecomanda.html`, mai nouă. **Înlocuiește** pagina din notele dinainte. Suma: în `stare/telecomanda.md`.
**Ce e nou:** câmpul pentru codul de control, care stătea stins, a ieșit cu totul (hotărârea lui Adrian, 25 dec, 09:47: rămâne doar cheia de azi). Nimic nu se vede altfel, nimic nu pleacă altfel spre OS.
**Releul adevărat rămâne cum e.** Pagina se pune pe el numai la nota centrului și cu „da”-ul lui Adrian la voi. Pentru copia de probă, antetul paginii e cel din `telecomanda/simulator/releu_proba.py`, funcția `headers`.

## 1. De probat acum: OS-ul de azi, în QEMU, pe copia releului
Strânse din toate notele dinainte, ca să nu le mai căutați. Ce ați probat pe 24 dec (07:14 și 15:13) a fost pe o pagină mai veche.

| Nr. | Ce | Bine înseamnă | Din nota |
|---|---|---|---|
| 1 | legarea, „Verifică”, apoi ecranul lăsat în pace | se leagă singură pe formatul vechi; copia identică; niciun „REFUZAT” în mesaje; antetul: „ecran nemișcat” | T0-d, T5 |
| 2 | „Cere control” cu placa liberă, parola de pe ecran, un clic, o literă, Enter, Ctrl + C | ajung la OS, ca de la pagina voastră | T2 |
| 3 | „Cere control” cât rulează un rând al listei, sau cu lista pe stick | „control refuzat de OS” și motivul, peste imagine; nicio fereastră nouă; nicio parolă | T2-b, T2-d |
| 4 | „doar privesc” bifat, clicuri și taste; apoi „Vreau și control” | în OS nimic; apoi se leagă din nou singură | T5 |
| 5 | „Comenzi”, jos de tot, sertarul cu oprirea și repornirea | cele două butoane apar abia acolo; cer cele 4 cifre, ca înainte | T5-b |
| 6 | pe „telefon”: „Încape” apăsat o dată; fără control, două atingeri | textul din Terminal se citește; ecranul se mărește unde ai atins | T2-b |
| 7 | pe „telefon” culcat, cu control: „Tot ecranul” | se vede doar imaginea; în colț „ai controlul” | T1-e, T5-b |
| 8 | QEMU oprit în timpul sesiunii și pornit din nou | pagina se leagă singură, în cel mult 15 s de când OS-ul e iar la releu; fără control | T0-d |
| 9 | 1–4 în Firefox | la fel | T0-d |

Predicția mea: toate nouă din prima, încredere 75 %; fiecare în parte, cel puțin 90 %.

## 2. Ce așteaptă legarea din OS
| Ce trebuie legat | Tabelul de probă |
|---|---|
| `CEC3` (`codec/`) | `T0-d-laborator-tuf.md` punctul 4; `T1b-laborator-tuf.md` rândul 2 |
| `intrari/` | `T2-laborator-tuf.md`, `T3-laborator-tuf.md`, `T1c-laborator-tuf.md` |
| `schimb/` | `T4-laborator-tuf.md`, `T1d-laborator-tuf.md`, `T1e-laborator-tuf.md` |
| `legari/`, `plafon/` | `T5-laborator-tuf.md`, `T6-laborator-tuf.md` |
| `avertizare/` | `T2c-cyber-universe.md`, `T2e-laborator-tuf.md` |

Pe workstation, numai cu „da”-ul centrului.
