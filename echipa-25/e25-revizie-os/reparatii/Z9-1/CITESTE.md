# Z9-1 · `recover` după o redenumire tăiată nu mai șterge ambele versiuni

**Constatarea:** `../../CONSTATARI-2.md` Z9-1 (pierdere de date, sigur). Baza `6a08c8b1`. Diferențele: `reparatie.diff`.

## Ce schimbă
- `fs/vfs.rs`: o operație nouă în `FileSystem`, `drop_name_if_shared(name, other)`, cu răspunsul implicit „nu” (`Ok(false)`).
- `fs/fat32.rs`: implementarea ei: dacă `name` și `other` sunt fișiere cu **același prim cluster** (nenul) și intrări
  diferite, marchează libere doar intrările din dosar ale lui `name` (fără lanț) și spune „da”.
- `fs/mod.rs`: `fs::drop_name_if_shared` (cu `acasa::check` pe ambele căi, ca `rename`).
- `fs/bucati.rs` `recover`: (1) `.vechi` + `path` care arată spre aceleași date (prima redenumire tăiată) → se scoate doar
  numele `.vechi`, rezultatul `OldBack`; (2) `path` + `.nou` care arată spre aceleași date (a doua redenumire tăiată; `path`
  poate avea încă mărimea 0) → se scoate numele `path` și redenumirea `.nou → path` se face din nou, întreagă
  (`OldRemoved`). `.nou` e întreg în acest caz: a fost golit înainte de prima redenumire.

## Ce NU schimbă
- Ordinea scrierilor din `write_safe` și din `rename` (aceea e Z9-2); verificarea la pornire (Z9-3); fișierele cu două
  nume lăsate de alte redenumiri decât `write_safe` (le-ar prinde Z9-3).
- Cazurile vechi ale lui `recover` (testul din `main.rs:1636-1648` dă aceleași răspunsuri: `.vechi` gol are clusterul 0).

## Testul pe procesor
`../teste/` → `../IESIRE-TESTE.txt`, rândurile „Z9-1 … disc in ordine”: azi **4 din 20** tăieri lasă `punct.ck` fără
nicio versiune bună; cu reparația **0 din 20**.

## Proba în QEMU care mai trebuie (sesiunea OS)
1. Un scenariu nou (de exemplu `disc-redenumire-taiata`, cu `test-disc-propriu`): pe `/disk` se scrie `sigur.txt`
   („versiunea 1”), apoi se lasă starea primei redenumiri tăiate: o intrare a doua `sigur.txt.vechi` spre același prim
   cluster (fie printr-un comutator de test în `rename` care se oprește după `update_entry`, fie imaginea pregătită din
   Linux cu un script mic) și un `sigur.txt.nou` întreg cu „versiunea 2”. `recover` → `fs::read_all` = „versiunea 1”;
   `fsck.fat -n` pe imagine după oprire: fără „cluster folosit de două ori” și fără lanțuri spre clustere libere.
2. La fel pentru a doua redenumire (`sigur.txt` cu mărimea 0 și `sigur.txt.nou` spre același cluster): rezultatul
   „versiunea 2”, cu mărimea corectă.
3. Toată suita existentă de disc (`disc-propriu`, `disk`, `nvme`) trebuie să rămână verde.
