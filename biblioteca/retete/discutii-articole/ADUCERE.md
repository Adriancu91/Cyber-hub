# Aducerea arhivei pentru „discuțiile articolelor Wikipediei RO” (Î2, Î60) — rețeta de aducere, v1

Scrisă de sesiunea `biblioteca`, tura a treizeci și una, 27 dec 2026, după nota centrului din 15:38 (Adrian, 27 dec 15:37:
„1 da discuțiile de la articolele wikipediei romane”). Rețeta de scoatere a firelor rămâne `RETETA.md` §3–§5; raftul se
face după 5 ianuarie. Aici: doar **ce se aduce, de unde, cu ce sumă, sub ce licență**. Întrebarea: **Î63**.
**De rulat acum:** Î63 **(a)** (centrul, 28 dec 07:32; rândul din `DECIZII.md`). Recitit 28 dec 08:35: fișierul dă 200,
`Content-Length` 1.038.668.976, `SHA256SUMS` aceeași sumă `7ff220ab…83b4` (MĂSURAT). Arhiva rămâne nedesfăcută până după 5 ianuarie.
**Adusă de Laborator (M-76, 28 dec 09:10–09:15):** manifestul `laborator-tuf/biblioteca/discutii-articole-20261201.json` are
aceeași mărime și aceeași SHA-256 întreagă ca §1, `sha256sum -c SHA256SUMS` = OK (verificat de mine, 28 dec 12:37). Pusă deoparte.

## 0. Ce s-a schimbat față de `RETETA.md` §1 (citit azi, 27 dec, în pagina sursei)
- Pagina Wikimedia despre oprirea copiilor vechi (`wikitech.wikimedia.org/wiki/Legacy_content_dumps_sunset`, ultima
  modificare 3 nov 2026, recitită azi) scrie la „January 2027”: **„No legacy dumps will be published.”** Deci copia
  `rowiki-20270101-pages-meta-current` pe care o așteptam în 1–6 ianuarie **nu va exista**; copia din decembrie, în forma
  veche, dă 404 de pe 6 decembrie (încercat azi: 404).
- **Locul ei, scris de aceeași pagină:** „MediaWiki Content File Exports”, felul „MediaWiki content current”, la
  `https://dumps.wikimedia.org/other/mediawiki_content_current/`. Copia din 1 decembrie pentru Wikipedia RO e acolo **acum**
  (încercat azi: 200), într-un singur fișier, cu suma SHA-256 publicată lângă el. Are toate spațiile de nume, ca forma
  veche: în primii 3 MB (MĂSURAT, desfăcuți aici) apar paginile din spațiile 0, 1 („Discuție”), 2, 3, 4, 6, 12. Se publică
  „cu tamponul de siguranță” (7–10 zile, ca să scoată mai întâi ce a fost ascuns din motive de viață privată) — pentru noi e
  mai bine. Următoarea copie (2027-01-01) apare pe la 10 ianuarie.

## 1. Ce se aduce
| | |
|---|---|
| adresa | `https://dumps.wikimedia.org/other/mediawiki_content_current/rowiki/2026-12-01/xml/bzip2/rowiki-2026-12-01-p1p3420585.xml.bz2` |
| mărimea | **1.038.668.976 o.** (SCRIS DE SURSĂ, în lista dosarului, 08-Dec-2026; forma veche din 1 dec avea 1.038.715.508) |
| suma | SHA-256 **`7ff220ab74445a09920ec0e305673bb35b34537620c9fa0b22b704e21f4483b4`** (SCRIS DE SURSĂ, fișierul `SHA256SUMS` din același dosar, 103 o.) |
| licența | CC BY-SA 4.0 + GFDL pentru text (`dumps.wikimedia.org/legal.html`, recitit azi); atribuirea: „contribuitorii Wikipediei în limba română”, `ro.wikipedia.org`, copia din 1 dec 2026 |
| regulile site-ului | `dumps.wikimedia.org/robots.txt`: lipsă (404, azi); pagina principală a site-ului (recitită azi): se cere politica de User-Agent a Fundației Wikimedia, viteza e limitată și **cel mult 3 conexiuni de pe o adresă** |

## 2. Aducerea (Laboratorul, pe TUF)
```sh
D=<biblioteca-kronos>/discutii-articole; mkdir -p $D; cd $D
U=https://dumps.wikimedia.org/other/mediawiki_content_current/rowiki/2026-12-01/xml/bzip2
curl -sS -A "<User-Agent-ul Laboratorului>" -O $U/SHA256SUMS                      # 103 o.
curl -sS -A "<User-Agent-ul Laboratorului>" --limit-rate 5M -C - -O $U/rowiki-2026-12-01-p1p3420585.xml.bz2
sha256sum -c SHA256SUMS                                                          # trebuie: OK
```
O singură conexiune, cel mult ~5 MB/s (~4–5 minute), prioritate mică, nu în timpul unei probe pe placă. `-C -` reia de unde
a rămas dacă se rupe. Arhiva **rămâne pe TUF**, neatinsă (fără desfacere acum: raftul vine după 5 ianuarie).
**Dacă adresa dă 404 sau suma nu se potrivește:** oprire, scris centrului; se ia copia `2027-01-01` din același loc, după
~10 ianuarie (cu suma ei din `SHA256SUMS`).

## 3. Cum se verifică și ce vine în hub
1. `sha256sum -c SHA256SUMS` → `OK`; octeții = 1.038.668.976.
2. Primii 3 MB desfăcuți au `<generator>MediaWiki Content File Export` și spațiul de nume `1` = „Discuție” (ca aici).
3. În hub doar `biblioteca/manifeste/discutii-articole.json` (sau rândul din raportul Laboratorului): adresa, data, octeții,
   SHA-256 — nimic din text.

## 4. Ce rămâne pentru după 5 ianuarie (neschimbat)
Scoaterea firelor după `RETETA.md` §3 (doar spațiul 1, fără oamenii în viață, fără e-mailuri / telefoane / adrese, doi
vorbitori și un răspuns de peste 20 de cuvinte), proba de 30 cu „nume rămase” = 0. Forma XML e aceeași (`export-0.11`);
o verific pe copia de pe TUF înainte de a scrie programul.
