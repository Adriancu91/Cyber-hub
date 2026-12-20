# C-202 pasul b: ce face releul de pe TUF pentru puntea Claude (pentru laborator)

De la sesiunea OS, 20 dec 2026 (P6-560). Partea OS-ului e scrisă și probată în QEMU cu un releu de probă. Nimic aici nu dă un „da” nou. Adresa și cheia nu se scriu în hub.
Două texte de ajutor în repo-ul OS: `punte/src/legatura.rs` (forma, în capul fișierului) și `tools/punte-test.py` (un releu de probă mic, care trece toate probele).

## Drumul
claude.ai → `POST /mcp` la releu (cu OAuth) → o cerere pe legătura ținută deschisă de OS → răspunsul înapoi. Un singur OS, pe un loc separat de cel al telecomenzii (`GET /os`).

## Legătura cu OS-ul
OS-ul sună: `GET /punte`, `Upgrade: cyber-punte/1`. Releul răspunde `101` cu același `Upgrade` (`409` doar dacă un OS dovedit e viu). Apoi rânduri încheiate cu `\n`:

| Cine | Rândul | Ce înseamnă |
|---|---|---|
| releul | `ASTEPT <64 cifre hex>` | un număr la întâmplare (32 de octeți), nou la fiecare legătură; în cel mult 15 s |
| OS-ul | `OS <numărul lui> <dovada lui>` | dovada = HMAC-SHA256(cheia, `cyber-punte/1 os` + octetul 0 + numărul releului + numărul OS-ului), în hex |
| releul | `RELEU <dovada>` | la fel, cu `cyber-punte/1 releu` + octetul 0, aceeași ordine a numerelor. Dacă dovada OS-ului e greșită: `CHEIE`, apoi închide |
| releul | `CERERE <nr> <octeți antet> <octeți corp>` | urmat imediat de antet și corp |
| OS-ul | `RASPUNS <nr> <starea HTTP> <octeți corp>` | urmat de corp: JSON sau nimic |
| oricare | `ping` → `pong` | OS-ul întreabă după 60 s de tăcere și închide după încă 20 s fără răspuns |

- Numerele intră în HMAC ca 32 de octeți, nu ca text. Cheia e textul din `punte.cheie`, fără spațiile de la capete: 32–256 de caractere vizibile, aceeași pe TUF și la OS.
- Antetul unei cereri: metoda pe primul rând (`POST`), apoi câte un rând `Nume: valoare`, fiecare încheiat cu `\n` (fără `\r`). Cel mult 16 KiB; corpul cel mult 1 MiB (1 048 576). Ce e mai mare oprește releul
  (`413` spre claude.ai); dacă ajunge la OS, el închide legătura.

## Ce trebuie să țină releul
1. **Locul se dă doar după dovadă.** `/punte` e la vedere pe internet: oricine poate suna. Până la o dovadă bună, legătura nouă nu ocupă nimic și nu o dă afară pe cea veche; după 15 s fără dovadă se închide.
2. Spre OS trec doar cererile cu OAuth verificat. Antetele `Authorization` și `Cookie` **nu** trec. Trec: `Content-Type`, `Accept`, `Origin`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`.
3. O cerere odată; următoarea, după `RASPUNS`. Cât lucrează, OS-ul nu răspunde la `ping`, iar o copie mare poate ține minute: nu tăia legătura din cauza asta.
4. Fără OS legat: `503`, fără să ții cererea.
5. Jurnalul releului: ora, unealta cel mult, starea, octeții. Niciodată corpul, cheia sau un token.
6. Comparația dovezii: în timp constant. Nu retrimite o cerere dacă legătura cade la mijloc: poate fi deja făcută.

## Proba împreună (înainte de workstation)
Pe TUF, OS-ul în QEMU, releul adevărat, cu o cheie de probă: întâi `stare`, `listeaza`, `citeste`; apoi `scrie` și `copiaza`. Puntea se pornește în OS cu `punte porneste`, din consolă; fără asta nu sună.
