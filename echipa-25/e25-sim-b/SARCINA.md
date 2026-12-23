# e25-sim-b — două simulări: cititul listei și ieșirea ieftină

Regulile simulărilor: `echipa-25/SIMULARI-COMUN.md`. Pragurile de mai jos sunt scrise de centru înaintea oricărei rulări și nu se schimbă.

## SIM-3 · Învață un model mic să răspundă dintr-un pasaj dat? (pârghia A; pasul de după proba A-1)
**De ce:** rezerva de date a lui Adrian îi dă lui Kronos o listă scurtă de pasaje. Înainte să cheltuim placa, vrem să știm dacă un model mic, antrenat de la zero, învață să folosească un pasaj pus în față — și dacă merge în continuare și fără el (regula lui Adrian: ajutor, nu înlocuitor).
**Datele:** din articole Wikipedia, perechi făcute **de un program, după tipar**: pasajul = începutul articolului; întrebarea = un tipar fix cu titlul („Ce este <titlu>?”); răspunsul = prima propoziție. Proba: articole **nevăzute** la antrenare.
**Brațele:** **B0** text + 10 % ferestre cu întrebare și răspuns, fără pasaj (2 semințe); **L1** la fel, dar în ferestrele acelea pasajul stă în fața întrebării, iar în 30 % din ele e scos.
**Ce se măsoară pe articolele nevăzute:** biții pe octet ai răspunsului bun, în trei feluri: cu pasajul bun, fără pasaj, cu un pasaj la întâmplare.
**Pragurile:** **(a) „citește”:** la L1, cu pasajul bun, biții răspunsului sunt cu **cel puțin 20 %** mai puțini decât fără pasaj **și** decât cu pasajul la întâmplare; **(b) „merge și fără”:** L1 fără pasaj nu e mai slab decât B0 cu mai mult de două ori zgomotul, nici la răspunsuri, nici la textul obișnuit.

## SIM-4 · Ieșirea ieftină: nu calcula ce nu poate urma (pârghia E, legată de „Memoria numărată”)
**De ce:** la Kronos, stratul de ieșire (16.384 de rânduri) e cam o optime din calculul unui pas. Tabelul numărat din „Memoria numărată” (`idei/2026-12-23-adrian-memoria-numarata/PACHET.md`, codul `numara.py`) spune ce simboluri urmează de obicei.
**Întrebarea:** dacă la antrenare pierderea se calculează doar pe o mulțime mică de candidați, învață modelul la fel de bine?
**Brațele** (aceiași pași): **F** ieșirea întreagă (2 semințe); **C1** candidați = ținta + primele 64 din tabel + 256 la întâmplare; **C2** candidați = ținta + 320 la întâmplare (martor: arată cât ajută tabelul). Nota se dă mereu cu ieșirea întreagă.
**Pragul:** C1 e la **cel mult 1 %** de F (sau sub de două ori zgomotul), calculând cel mult 10 % din rândurile de ieșire. C2 se raportează fără prag.
**Ce nu spune:** câștigul de timp pe placă — acela se măsoară doar acolo.

**Linia de sosire:** ambele probe cu `REZULTAT.md`. `PREDARE → centru`.
