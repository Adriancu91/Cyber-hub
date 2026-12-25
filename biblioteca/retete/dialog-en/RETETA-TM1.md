# Rețeta `dialog-en` W2: Taskmaster-1, dialogurile scrise de un om (engleză)

Scrisă de sesiunea `biblioteca`, 25 dec 2026, 21:00. Fișa de verificare: `rafturi/discutii.md` §8 și §8c (licența,
regulile TM0–TM8, cele două probe citite). **Descărcare sub 1 GB, de text public scris de oameni, cu licența citită →
aprobată dinainte** (`HOTARARI.md`, 25 dec 09:47): `PREDARE → centru (rețetă sub 1 GB)`. Raftul **nu e declarat
„gata”**: întrebarea Î48. În hub nu e niciun text din sursă: doar adrese, sume și numărători.

## Sursa și licența
Depozitul autorilor, `github.com/google-research-datasets/Taskmaster`, ramura `master`, prin `raw.githubusercontent.com`
(câte o cerere pe fișier, 5 cereri în total; fișierele sunt date chiar de autori, în depozitul lor public):
| fișier (`…/master/TM-1-2019/…`) | octeți | SHA-256 (MĂSURAT 25 dec) |
|---|---|---|
| `self-dialogs.json` | 65.748.638 | `1e590ed0ccee279e40c2fb9e083d3b9417477c6bfe35ce5b2277167698dd858d` |
| `train-dev-test/train.csv` | 259.056 | `88e48f53524ed123dfc57733ccc23f80e176d1e057d7ea46a62a01ddce02626e` |
| `train-dev-test/dev.csv` | 32.340 | `d83a6f413f45e01b376d611aadf07fd0fc49f6cedffb4ffff7e7b1f8393c13bf` |
| `train-dev-test/test.csv` | 32.340 | `1938698dc98b71c5256c05da092dff0d4f9eff224ec413b3c3eed57bc0bca928` |
| `README.md` (licența; se ține lângă date) | 8.046 | `05e1bc05724716ca7905f567a2ec30d99c8d2f5f58e926c2ca7d9da116002446` |
**Licența** (citită în `README.md`, rândul 3): CC BY 4.0 — „This is the work of Bill Byrne, Karthik Krishnamoorthi,
Chinnadhurai Sankar, Arvind Neelakantan, Amit Dubey, Kyu-Young Kim and Andy Cedilnik from Google LLC, made available
under the Creative Commons Attribution 4.0 License”. **Cerința:** numele autorilor și trimiterea la licență, ținute lângă
date. Din TM-1 se ia **doar** `self-dialogs.json`; `woz-dialogs.json` (vorbite) și TM-2 sunt în `NU-SE-POATE.md`.
Dacă o sumă iese altfel (depozitul s-a schimbat), **oprire** și scris centrului.

## Cum se rulează (pe TUF, prioritate mică; 0,8 s, ~75 MB de memorie, MĂSURAT aici)
```
B=<hub>/biblioteca/unelte; D=<biblioteca-kronos>/dialog-en/taskmaster-1; U=https://raw.githubusercontent.com/google-research-datasets/Taskmaster/master/TM-1-2019
mkdir -p $D/sursa && cd $D/sursa
for f in self-dialogs.json train-dev-test/train.csv train-dev-test/dev.csv train-dev-test/test.csv README.md; do
  curl -sf --limit-rate 2M -o "$(basename $f)" "$U/$f"; sleep 2; done
sha256sum *        # = tabelul de mai sus
(cd $B/dialog_tm1 && cargo build --release --offline && cargo test --release --offline)    # 4 teste verzi
$B/dialog_tm1/target/release/dialog_tm1 $D/sursa/self-dialogs.json $D/sursa/train.csv $D/raft
python3 -I <hub>/biblioteca/retete/dialog-en/martor/tm1_martor.py $D/sursa/self-dialogs.json $D/sursa/train.csv $D/martor.jsonl
cmp $D/raft/dialoguri.jsonl $D/martor.jsonl && sha256sum $D/raft/*
```

## Ce trebuie să iasă (MĂSURAT aici, pe aceleași fișiere; o abatere = oprire și întrebare)
- `numaratori.json` (`2fdb5c08…7ad7`): `{"total":7708,"TM0":1540,"TM2":0,"TM3":1043,"TM4":141,"TM5":11,"TM6":7,"TM7":669,"TM8":2,"ramase":4295,"rostiri":93757,"rostiri_goale":0,"cuvinte":769903}`;
- `dialoguri.jsonl`: **`7c05e8da2aac6a6fd7619482d5ce4b131c4908ee3573cbf09a4036ae42bae7dd`**, 4.295 de rânduri, la octet
  cu martorul; `oprite.tsv`: `5db5abcb…d56607` (3.414 rânduri: capul + 3.413 id-uri, fără text).
- În hub vin doar `numaratori.json` și cele trei sume. Datele rămân pe TUF.

## Ce se citește (ordinea pentru cititori, dacă vreodată)
Nimic întreg: sursa e engleză (întâietatea e româna). Dacă se citește: întâi scenariile `uber-lyft` și
`restaurant-table` (cele mai multe locuri și nume rămase), pe o probă de 1 din 20.
