# Șabloane ale centrului — texte gata făcute (se folosesc prin nume, nu se rescriu)

## Treziri (mesajul din send_later rămâne de un rând)
- **ZI** — „CENTRU ZI: citește `centru/PREDARE.md`, rulează `centru/unelte/stare`, deblochează ce așteaptă, rând în COADA dacă s-a schimbat ceva, următoarea trezire în 2 h. Lui Adrian: doar câștiguri / întrebări.”
- **NOAPTE** — la fel, următoarea trezire în 3 h; lui Adrian abia dimineața, dacă nu e urgent.
- **REZULTAT <Q-N> <prag>** — „CENTRU REZULTAT: `unelte/stare`; citește nota lui Q-N; ≤ prag → TRECE: `nota coada`, pasul următor din listă; altfel `nota coada` + cerere către sesiunea în cauză. Lui Adrian: un rând cu nota.”
- **STICK <tag>** — „CENTRU STICK: `unelte/candidat <tag>` → SendUserFile → commit pe D: → re-stage → `unelte/verifica-stick <tag>` → `laborator-ocupat` LIBER → `porneste-test.txt`.”

## Butoane (scripturi, `centru/unelte/`)
- `stare` — tot ce se citește la o trezire, într-un apel.
- `nota coada|decizie|urgenta "text"` — rând cu ora României + commit + push.
- `candidat <tag>` — descarcă versiunea OS și verifică sumele.
- `verifica-stick <tag>` — compară stickul (după re-stage) cu versiunea, octet cu octet.
- `coada <candidat>` (rândurile pe stdin) — adaugă următorul Q-N.

## Regula
Când centrul scrie a treia oară aceeași comandă sau același text: îl face buton sau șablon aici.
- **Butonul `control`** (22 dec): verifică singur datoriile centrului (hub împins, limite de rânduri, sesiuni căzute, cereri noi `??`, Q-N și urgența următoare, ora). `control --vazut` după ce ai tratat cererile. Regulile de hotărâre: `centru/JUDECATA.md`.
- **Trezirea sesiunilor din cloud de către centru** (verificat 23 dec 00:25): centrul pornește pe loc o sesiune programată, cu un mesaj lipit la sfârșitul ordinului ei (`fire_trigger`, câmpul `text`). Merge pentru: OS `trig_013Cz8UqeQ5pTGWmwtzpacJb` · Cyber-GPU `trig_01CGHouV7JD5VqEn1ujYTBu4` · Navigator `trig_01DdKocQAZmcixrxf31zHxeD` · Examene `trig_017EZSgnh9EQkZWS7CcqwqCY` · supraveghetorul Kronos `trig_012SAxoeV5CX1vCdUpAzCvbT` · Suita → OS `trig_01UMGkuX6n3VEVAP4MSdZrAq`. NU merge pentru Laboratorul TUF și executantul Kronos (sesiuni de pe calculatoare: pe ele le trezește Dispecerul). Fiecare pornire e o sesiune nouă, care își citește hub-ul; dacă una lucrează deja, cea nouă se oprește singură. **Voie permanentă de la Adrian (23 dec 00:27):** când un mesaj nu poate aștepta ora programată; în mod obișnuit cel mult 6 pe zi, mai mult doar la nevoie adevărată (fiecare pornire consumă din plan). Fiecare pornire se notează cu `nota coada`.
- **`nota comanda C-NNN "text"`** (23 dec): ordinul centrului către o sesiune, pus ca notă la comanda ei din `COMENZI.md` — singurul loc pe care îl citesc toate sesiunile.
- **Dispecerul (comenzi), legat 23 dec 05:14:** `trimite` (sesiune, text ≤ 1.500, `urgent`) → `posta/<sesiune>.md`, `M-<n>`; `trezeste` (doar `kronos-exec`, `laborator-tuf`); `posta` (stările; `centru` = răspunsurile). Paza refuză orice seamănă cu o cheie — **nici sume SHA-256 în text** (trimite la fișierul din hub care o are). Un mesaj nu e aprobare. Cloud-ul: `trimite` + pornire pe loc (`fire_trigger`).
