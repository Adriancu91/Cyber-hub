# istoric_forma — istoricul filei Kronos din panou → fișierul „original” al ferestrei de chat

Cerut de centru: C-220, nota din 1 ian 2027, ora 17:54, punctul (c).

Unealta ia întrebările și răspunsurile din `kronos-istoric.jsonl` (fila Kronos a panoului de pe TUF). Le scrie în forma din `echipa-25/e25-chat-unelte/FORMA.md`, cu numele și titlul pe care le cere rețeta `biblioteca/retete/chat-kronos/RETETA.md` §1–2. Rezultatul e fișierul `AAAA-LL-ZZ_<model>_<suma8>-original.txt`. Astfel chatul de pe telefon intră pe același drum ca cel din fereastra OS-ului.

## Ce face
- **Nu schimbă niciun cuvânt.** Pune doar `Întrebare: ` și `Răspuns: ` în fața textului, un titlu sus și o linie goală între discuții. O discuție nouă începe după o pauză de cel puțin 30 de minute, pentru că panoul nu are buton de ștergere a conversației.
- **Alege perechile după oră** (`--de-la`, `--pana-la`). Panoul nu scrie ce model a răspuns, așa că fereastra de timp spune asta: de la minutul în care modelul a fost pus pe stick. Întrebarea de probă a Laboratorului rămâne în afara ferestrei.
- **Scrie un fișier pe zi.** Ziua și ora din titlu sunt ale primei întrebări din ziua aceea.
- **Se oprește cu cod 2 și nu scrie nimic** dacă:
  - un text nu poate fi scris fără să-i schimbe forma (are o linie goală în mijloc, sau un rând care s-ar citi ca `Întrebare:` sau `Răspuns:`);
  - fișierul zilei există deja și nu e începutul celui nou. Fișierele doar cresc.
- **Nu scrie fișierul îndreptat.** Acela e al lui Adrian.

## Unde stă
Textul rămâne doar pe TUF, lângă istoric, în `~/.local/share/cyber-panou/discutii/`. Nu intră în hub.

## Probă
`python3 -I test_istoric_forma.py` rulează 7 teste, numai pe texte inventate. Unul dintre ele dă fișierul lui `compara_chat` 0.3.0, care îl citește cu cod 0: 3 perechi în original, 1 lăsată.
