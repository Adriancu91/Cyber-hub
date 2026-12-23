# Z9-2 · Goliri în `rename` și `remove`, ca ordinea să țină și pe un SSD cu cache volatil

**Constatarea:** `../../CONSTATARI-2.md` Z9-2 (pierdere de date, probabil: depinde de SSD). Baza `6a08c8b1`.
Diferențele: `reparatie.diff`. **Se aplică împreună cu Z9-1** (singură ajută puțin: vezi testul).

## Ce schimbă
- `fs/fat32.rs` `rename`: o golire (`dev.flush`) după intrarea nouă și mărimea ei, înainte ca intrarea veche să fie
  liberă, și una după (ca a doua redenumire să nu ajungă pe disc înaintea eliberării primei).
- `fs/fat32.rs` `remove`: o golire după ce intrarea e liberă, înainte ca lanțul să fie eliberat.

## Ce NU schimbă
- `write` (date → FAT → intrare) rămâne fără goliri între pași: pe un cache volatil, un fișier la care se adaugă (un
  raport) poate avea după o pană mărimea nouă cu date vechi la coadă. Pentru `write_safe` nu contează: `.nou` e golit
  înainte de redenumiri. Scrierile cu FUA și rândul `hw` despre cache-ul volatil (din constatare) nu sunt făcute.
- Costul: 3 goliri pe redenumire + ștergere. La NVMe fără cache volatil golirea nu face nimic (`nvme.rs:53`); pe stick
  (copiile `.punte-nou`, `actualizeaza`) câteva comenzi în plus, nimic față de copia în sine.

## Testul pe procesor
`../IESIRE-TESTE.txt`, rândurile „cache volatil” (orice submulțime de scrieri de după ultima golire ajunge pe disc):
azi 42 din 1 097 stări fără versiune bună; doar Z9-1: 12; doar Z9-2: 8; **Z9-1 + Z9-2: 0 din 1 044** (și 0 pe discul în
ordine).

## Proba în QEMU care mai trebuie (sesiunea OS)
NVMe în QEMU cu `cache=writeback` (cache volatil anunțat), un `write_safe` în buclă și mașina oprită brutal la momente
întâmplătoare (de exemplu din monitorul QEMU, `quit` după un timp aleator), de câteva zeci de ori; după fiecare: `fsck.fat
-n` pe imagine și fișierul citit = una dintre versiuni. Plus numărul de goliri NVMe (`FLUSHES`) înainte / după, ca să se
vadă costul.
