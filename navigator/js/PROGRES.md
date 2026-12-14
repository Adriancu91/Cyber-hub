# Progresul motorului `cyber_js` (test262)

Măsura: `navigator/CLAUDE.md` §5 — test262 `e4a5a93b`, `test/language` + `test/built-ins` + `test/annexB`, fără `_FIXTURE`.
Comanda: `cargo run --release --example test262 -- <copia test262>` (din `navigator/js/`).

## Ultima măsurătoare
2026-12-14 · **33 488 / 48 974 = 68,4 %** · language 22 485 / 23 979 (93,8 %) · built-ins 10 156 / 23 909 (42,5 %) · annexB 847 / 1 086 (78,0 %)
(0 căderi; 2 teste opresc bugetul de pași — numărate ca picate)
(ce lipsește, după numărul de teste: `Temporal` ~4 200, tablourile tipate / `ArrayBuffer` / `DataView` ~3 000, `RegExp` (motorul de potrivire) ~1 900, modulele ~1 160, `Date` ~750, `Iterator` (ajutoarele) ~440, `Proxy` / `Reflect` ~420, `await using` / `DisposableStack` ~230)

## Loturile
| Data | Treaptă | Lot | Stare |
|---|---|---|---|
| 2026-12-13 | J0 | scheletul crate-ului, `ARHITECTURA.md`, `PROVENIENTA.md`, rulatorul test262, prima măsurătoare | gata |
| 2026-12-13 | J1-1 | lexerul complet (tabele Unicode 17 generate, jetoane, numere, șiruri, șabloane, RegExp ca text, comentarii) + parserul de scripturi: instrucțiunile și expresiile, funcții, săgeți, clase, generatoare, `async`, destructurare + erorile timpurii de bază (`check_syntax`); ce nu e scris → `Unsupported`, niciodată SyntaxError fals | gata: 0 respingeri false pe testele valide, 0 căderi |
| 2026-12-13 | J1-2 | sintaxa expresiilor regulate (`src/regexp.rs`: modurile fără u, u, v, grupuri cu nume, modificatori, `\p{…}` cu numele din Unicode 17, anexa B) + sintaxa propunerilor `import defer` / `import source` testate de test262 | gata: 0 respingeri false, 0 acceptări false la parsare |
| 2026-12-13 | J1-3 | încărcarea și legarea modulelor fără execuție (`src/module.rs`: înregistrările de modul, ResolveExport, exporturi ambigue / circulare, atribute `with { type: "json" }`, module JSON validate) | gata: toate cele 4 632 de teste negative de parsare / rezolvare din `test/language` trec → **pragul J1 atins** |
| 2026-12-13 | J2-1 | nucleul de execuție, partea 1: valorile, șirurile UTF-16, obiectele în arenă cu proprietăți și descriptori, mediile, compilatorul la cod intermediar, mașina cu cadre explicite (buget de pași, limită de adâncime), funcțiile și închiderile, `this`, excepțiile cu try / catch / finally, obiectele de bază cât cere harness-ul (`Object`, `Function`, erorile, `Array` / `String` minime) | gata: harness-ul rulează; încă lipsesc clasele, generatoarele / `async`, `eval`, `RegExp`, `Date`, `Promise`, `Map` / `Set`, `JSON`, tablourile tipate |
| 2026-12-13 | J2-2 | `eval` direct și indirect (codul compilat în contextul apelantului, `var`-urile adăugate la rulare în mediul funcției, `this` / `new.target` / `super` găsite prin medii), constructorul `Function` | gata |
| 2026-12-13 | J2-3 | obiectul `arguments` legat de parametri (modul nestrict), funcțiile din blocuri după anexa B.3.3, valorile de completare ale instrucțiunilor, numele funcțiilor anonime prin paranteze, `$262` pentru rulator (`global`, `evalScript`, `gc`) | gata |
| 2026-12-13 | J2-4 | obiectele gazdei (pentru DOM la N3b): `HostValue`, `Host::host_get` / `host_set` / `host_call`, `Engine::define_host_global`, `keep_alive`, `call_js`; test propriu `tests/host.rs` | gata (nu schimbă cifra test262) |
| 2026-12-14 | J2-6 | corecturi J2 (fără clase / generatoare / module): referințele la nume rezolvate o singură dată (`with`, `eval`, `delete`, atribuirile compuse / logice, `var x = …`), numele funcțiilor-expresie, apelurile în poziție de coadă (mod strict), verificările declarațiilor globale și din `eval`, mediul separat al corpului când parametrii au expresii (+ TDZ), `super[x]` după standard, valorile de completare din `finally`, erorile chemate fără `new`, `this` la apelurile din `with`, `eval(...x)`, ridicarea la putere, anexa B.3.3 în `eval` / cod global / `switch`, B.3.5 | gata: language 45,7 → 46,5 %, annexB 51,7 → 76,3 %
| 2026-12-14 | J2-7 | anexa B.3.6: obiectul `[[IsHTMLDDA]]` al gazdei test262 (`$262.IsHTMLDDA`: fals la ToBoolean, `typeof` „undefined”, `== null`) | gata: annexB 77,5 %
| 2026-12-14 | J2-8 | corecturi J2 (fără clase / generatoare / module): BigInt în toți operatorii (împărțire, rest, putere, deplasări, operații pe biți, comparații exacte cu numere și șiruri, `StringToBigInt`, obiectele-înveliș `Object(1n)` cu `BigInt.prototype` minim), declarațiile `using` (eliberarea resurselor la ieșirea din bloc / `for` / funcție, `SuppressedError`), numele funcțiilor la `(x) = function(){}`, `for (using of …)` după standard | gata: language 46,5 → 46,8 %, total 40,0 → 40,2 %
| 2026-12-14 | J3-1 | clasele (nota centrului 04:30: J2 închis, J3 acum): declarații și expresii `class`, constructorul (de bază și derivat, `super(...)`, `this` legat după `super`), metodele / getterele / setterele de instanță și statice, `extends` (inclusiv `null`), câmpurile publice, blocurile `static`, `super.x` în metode, numele claselor, TDZ-ul numelui clasei; elementele private (`#x`, metode / gettere / settere private, `#x in o`, și din `eval`) | gata: language 46,8 → 61,0 %, total 40,2 → 47,1 %
| 2026-12-14 | J3-2 | generatoarele: funcțiile și metodele `function*`, `yield`, `yield*` (cu `throw` / `return` trimise mai departe), obiectele generator (`next` / `return` / `throw`, cu blocurile `finally` rulate la `return`), `%GeneratorFunction%` și prototipurile lui | gata: language 61,0 → 73,3 %, total 47,1 → 53,4 % — **pragul J3 (total ≥ 50 %) atins**
| 2026-12-14 | J3-3 | `Promise` și coada de sarcini: constructorul, `then` / `catch` / `finally`, `resolve` / `reject` / `all` / `allSettled` / `any` / `race` / `withResolvers` / `try`, `AggregateError`; funcțiile `async` (declarații, expresii, săgeți, metode) cu `await`, `%AsyncFunction%` | gata: language 73,3 → 75,7 %, built-ins 32,2 → 35,0 %, total 53,4 → 55,9 %
| 2026-12-14 | J3-4 | generatoarele `async` (`async function*`, `yield` / `yield*` / `await` în ele, coada de cereri `next` / `return` / `throw`), `for await`, iteratorul async peste unul obișnuit (CreateAsyncFromSyncIterator), `%AsyncGeneratorFunction%` | gata: language 75,7 → 93,6 %, total 55,9 → 64,9 %
| 2026-12-14 | J4-1 | colecțiile: `Map`, `Set` (cu metodele noi `union` / `intersection` / `difference` / `symmetricDifference` / `isSubsetOf` / `isSupersetOf` / `isDisjointFrom`), `Map.groupBy`, iteratorii lor, `WeakMap`, `WeakSet`, `WeakRef`, `FinalizationRegistry` (J3 a cerut `Map` / `Set`, J4 pe cele slabe), plus `getOrInsert` / `getOrInsertComputed` (propunere testată de test262) | gata: built-ins 35,4 → 39,2 %, total 64,9 → 66,8 %
| 2026-12-14 | J3-5 | ce lipsea din `Array` (J3): `reduceRight`, `copyWithin`, `flat`, `flatMap`, `findLast`, `findLastIndex`, `at`, `with`, `toSorted`, `toReversed`, `toSpliced`, `@@unscopables`; ArraySpeciesCreate în `map` / `filter` / `slice` / `splice` / `concat`; `Array.from` / `Array.of` după standard (constructorul `this`, închiderea iteratorului) | gata: built-ins 39,2 → 41,3 %, total 66,8 → 67,8 %
| 2026-12-14 | J3-6 | `JSON` (J3): `JSON.parse` (cu `reviver`) și `JSON.stringify` (cu `replacer` funcție sau listă, `space`, `toJSON`, cicluri, surogate singure scrise ca `\uXXXX`), `JSON[@@toStringTag]` | gata: built-ins 41,3 → 42,1 %, total 67,8 → 68,2 %
| 2026-12-14 | J4-2 | `BigInt` ca funcție globală (conversia după standard), `BigInt.asIntN`, `BigInt.asUintN` | gata: built-ins 42,1 → 42,5 %, total 68,2 → 68,4 %
| 2026-12-14 | J4-3 | memoria binară: `ArrayBuffer` (și redimensionabil, `transfer`, `detached`), `SharedArrayBuffer`, `%TypedArray%` cu cele 12 tablouri tipate (`Int8Array` … `Float16Array`, `BigInt64Array`) ca obiecte exotice, toate metodele lor, `DataView`; `$262.detachArrayBuffer`; `Object.freeze` / `seal` după standard | în lucru

## Un rând pe sesiune
| Data | Lot | Trecute / total | Procent |
|---|---|---|---|
| 2026-12-13 | J0 (schelet + rulator; motorul încă nu parsează) | 0 / 48 974 | 0,0 % |
| 2026-12-13 | J1-1 (lexer + parser + erorile timpurii) | 4 225 / 48 974 | 8,6 % |
| 2026-12-13 | J1-2 (sintaxa RegExp + import defer / source) | 4 797 / 48 974 | 9,8 % |
| 2026-12-13 | J1-3 (legarea modulelor) — J1 gata | 4 831 / 48 974 | 9,9 % |
| 2026-12-13 | J2-1 (nucleul de execuție, partea 1) | 17 772 / 48 974 | 36,3 % |
| 2026-12-13 | J2-2 (`eval`, `Function`) | 18 769 / 48 974 | 38,3 % |
| 2026-12-13 | J2-3 (`arguments`, anexa B, `$262`) | 18 945 / 48 974 | 38,7 % |
| 2026-12-13 | J2-4 + J2-5 (obiectele gazdei, corecturi) — sfârșitul sesiunii 1 | 19 084 / 48 974 | 39,0 % |
| 2026-12-14 | J2-6 + J2-7 (corecturi J2, anexa B) — sfârșitul sesiunii 2 | 19 570 / 48 974 | 40,0 % |
| 2026-12-14 | J2-8 (BigInt în operatori, `using`, `SuppressedError`) — sesiunea 3 | 19 675 / 48 974 | 40,2 % |
| 2026-12-14 | J3-1 … J3-6, J4-1, J4-2 (clase, generatoare, `Promise` + `async`, generatoare `async` + `for await`, colecțiile, restul lui `Array`, `JSON`, `BigInt`) — sesiunea 4 | 33 488 / 48 974 | 68,4 % |
