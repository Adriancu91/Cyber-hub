# Șablon — mesajul de trezire al centrului (un rând; se pune în trezirea programată, nu se rescrie de fiecare dată)
# Locurile de completat: <…>. Rândurile cu „#” sunt explicații și nu se trimit. Fără chei, fără sume întregi, fără adrese.

## Trezirea obișnuită
CENTRU <ZI / NOAPTE>, <HH:MM>: (1) `centru/unelte/tura <ore de la ultima trezire>` și `centru/unelte/posta`; (2) citește `centru/PREDARE.md`; (3) deblochează ce așteaptă: <ce știi că vine: proba / predarea / răspunsul>; (4) un rând în `centru/PREDARE.md` dacă s-a schimbat ceva; (5) următoarea trezire: <HH:MM>. Lui Adrian: doar <câștig / problemă / întrebare>; noaptea nimic, dacă nu e urgent.

## Trezirea de după pornirea unei probe (la 10 minute)
CENTRU PROBĂ <nume>, <HH:MM>: proba pornită la <HH:MM> (`<cand>`, lista `<calea listei>`). Verifică doar că A PORNIT: <semnul: stația nu mai răspunde / primul `ciclu-auto-*` în `rezultate/os-automat/<zi>/`>. Dacă NU a pornit: `proba-gata <nume> "nu a pornit: <de ce>"` și un rând lui Adrian. Următoarea trezire: <HH:MM, sfârșitul estimat>.

## Trezirea de la sfârșitul estimat al probei
CENTRU REZULTAT <nume>, <HH:MM>: (1) raportul: `<calea raportului brut>` și `rezultate/os-automat/<zi>/ciclu-auto-*`; (2) judecă după pragul scris înainte: `<calea predicției / pragului>`; (3) `rezultate/<data>-workstation-<nume>/REZULTAT.md` după șablon; (4) `proba-gata <nume> "<verdict, o propoziție>"`; (5) nota la comanda <C-NNN> pentru <sesiunea care a cerut proba>. Lui Adrian: un rând cu verdictul.
