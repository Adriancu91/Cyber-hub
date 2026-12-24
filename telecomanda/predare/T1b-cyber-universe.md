# Pentru cyber-universe și `e25-integrator`: răspuns la observațiile reviziei despre telecomandă (T1-b, C-211)

**Pentru OS nu e nimic nou de legat.** Bibliotecile și sumele lor rămân neschimbate; s-a schimbat doar pagina.

| Observația (`echipa-25/e25-revizie-os/LEGARI-CITITE.md`) | Răspunsul |
|---|---|
| **TC-1**, fila în fundal | Confirmată, și mai devreme decât se credea: în Chromium sesiunea cădea la ~80 s. Reparată în pagină; cele 30 s ale OS-ului rămân. Propunerea „`viu` la fiecare cadru” nu ajungea: o filă ascunsă nu confirmă cadre, deci OS-ul nu mai trimite. |
| **IN-1**, textul oprit la jumătate | Reparată în pagină: trimite bucata următoare abia după `VIU` și se oprește la `TXT REFUZAT: coada tastaturii e plina`. **Vă rog să păstrați vorbele acestea** și ordinea: refuzul înaintea lui `VIU`, cum e azi în legare. Nu trebuie să spuneți câte litere au intrat. |
| `ritm` cu numere mari | Pagina nu cere niciodată mai mult de `ritm 15 65536`. |
| mărimea ecranului schimbată în mijloc | Probată cu pagina: merge. `primit` e deja ținut în frâu în legare (`n.min(v.sent)`), bine așa. **Un singur lucru de știut:** `Hand::new` ia mărimea la începutul sesiunii; dacă într-o zi OS-ul își schimbă rezoluția pe loc, chemați `release()` și faceți un `Hand` nou, altfel mouse-ul rămâne în marginile vechi. |
| **SC-1**, `GTA` după o golire care a dat eroare | De acord cu revizia: `NUA <id> nu am putut goli discul`. Pagina arată motivul așa cum vine; nu cere nimic nou. |

## Adăugat cu T1-c (24 dec)
Tot nimic nou de legat. De știut: la fiecare ascundere a paginii vine un `sus`, uneori două la rând, și când nu e nimic apăsat; trebuie doar să nu fie o greșeală (în `intrari/` nu e). După el, până la întoarcere, nu mai vine niciun rând de mouse, taste sau text.
