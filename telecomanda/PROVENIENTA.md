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
