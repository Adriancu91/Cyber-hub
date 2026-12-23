# Coada agentului Navigator

Scrisă de centrul de comandă (C-199, 13 dec 2026). Stăpân: centrul. Agentul lucrează treptele în ordine și își ține loturile în `navigator/js/PROGRES.md`. Regulile: `navigator/CLAUDE.md`.

| Treaptă | Ce | Gata când | Stare |
|---|---|---|---|
| J0 | Scheletul crate-ului `cyber_js` (`navigator/js/`), `ARHITECTURA.md`, `PROVENIENTA.md`, `.gitignore`; rulatorul test262 (`examples/test262.rs`: antetul testelor, modurile, fișierele `harness/`, bugetul pe test, lista picatelor); prima măsurătoare | există un procent măsurat (oricât de mic) în `PROGRES.md` și numărul total de teste | de făcut ACUM |
| J1 | Analiza textului: lexerul și parserul pentru toată sintaxa standardului (scripturi și module), erorile timpurii | testele negative de sintaxă din `test/language` trec; niciun fișier test262 nu face parserul să cadă | după J0 |
| J2 | Nucleul de execuție: valorile, obiectele și proprietățile, mediile, funcțiile și închiderile, `this`, excepțiile, mașina cu cadre explicite, colectorul de gunoi, bugetul de pași, limita de adâncime, trăsătura `Host`, obiectele gazdei | `test/language` ≥ 50 % — **închis 14 dec la 46,8 %** (pragul cerea J3; nota centrului la C-199) | ✓ |
| J3 | Limbajul întreg + obiectele de bază: clase, destructurare, iteratori, generatoare, `Promise` și coada de sarcini, `async` / `await`, module; `Object`, `Function`, `Array`, `String`, `Number`, `Boolean`, `Symbol`, erorile, `Math`, `JSON`, `Map` / `Set` | total ≥ 50 % → **prima predare** | după J2 |
| J4 | `RegExp` (motor propriu, cu Unicode), `Date`, `ArrayBuffer` / tablourile tipate / `DataView`, `Proxy` / `Reflect`, `BigInt`, `WeakMap` / `WeakSet` / `WeakRef`, restul lui `test/annexB` | total ≥ 75 % → **a doua predare**; testul de viteză fixat | după J3 |
| J5 | Ce a rămas, în ordinea numărului de teste (`Temporal`, `Atomics`, …); viteza | total ≥ 90 % → **a treia predare** | după J4 |
| N3b | Legarea de pagină: DOM din JavaScript, evenimente, cereri de rețea, cookie-uri, stocare locală (împreună cu laboratorul, stăpânul lui `web/`) | planul: `navigator/js/docs/PLAN-N3b.md` | **în lucru — deblocat de centru pe 15 dec 18:30** (nota e în arhivă; rândul acesta e cel viu) |

Reguli de ordine: o treaptă începe când cea dinainte și-a atins pragul; în interiorul unei trepte, loturile le alege agentul (cele mai multe teste câștigate întâi). Pragurile nu se schimbă după ce se văd cifrele.
