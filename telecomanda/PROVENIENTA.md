# De unde vine fiecare bucată

Tot codul din `telecomanda/` e scris de la zero de sesiunea `telecomanda`. Fără cod copiat sau tradus, fără biblioteci aduse.

| Bucata | Pe ce se sprijină |
|---|---|
| Plicul și cadrul `CEC2` | forma noastră, citită din `laborator-tuf/releu/pagina/ecran.js` (codul Laboratorului); aici doar se numără octeții `CEC2`, pentru comparație |
| Cadrul `CEC3`, jetoanele, căutarea derulării | gândite aici. Ideile de bază (doar ce s-a schimbat, serii, paletă, copierea unei zone mutate) sunt vechi și publice |
| Locul în tabela de culori | înmulțirea cu 2^32 / raportul de aur (metodă de manual) |
| Suma ecranului | FNV-1a pe 64 de biți (algoritm public), aceeași ca la `verifica` de azi |
| Numele tastelor | W3C, „UI Events KeyboardEvent code Values” |
| Ecranele de probă | făcute de program; „literele” sunt forme inventate, nu un font |
| Pagina, partea 1 (criptarea) | `laborator-tuf/releu/pagina/cripto.js` (codul Laboratorului), octet cu octet |
| Pagina, partea 2 (sesiunea) | salutul, cheile și recordurile: după `laborator-tuf/releu/pagina/ecran.js`; decodorul `CEC3`: după `codec/src/` de aici |
| Pagina, partea 3 (butoanele) | pornită de la `index.html` și `pagina.js` ale Laboratorului; W3C „Pointer Events”, „UI Events”, HTML (canvas) |
| Antetul paginii (semnul scriptului) | W3C „Content Security Policy Level 3” |
| Criptarea OS-ului de probă | FIPS 180-4, RFC 2104, RFC 5869, RFC 7748, RFC 8439; verificată pe exemplele lor |
