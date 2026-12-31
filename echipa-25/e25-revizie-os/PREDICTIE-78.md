# Predicția 78 — trecerea 80 (scrisă înainte de citirea codului, 2026-12-31 17:14)

Văzute înainte: mesajele commiturilor `bd33e06d..0a294a80` (P6-727 … P6-729) și `git show --stat` (P6-727: doar `docs/`; P6-728: `gfx/console.rs` +6, `net/telecomanda.rs` ±4, `net/telecomanda_cadre.rs` +30, `ui/server.rs` +17, testul telecomenzii; P6-729: `js/` — compilator, obiecte, mașina virtuală, +200). Starea OS: noaptea 1 rulează pe `cc24ac5` (centrul, 14:47); niciun raport al ei încă în hub.

1. P6-727 = RO79-2 și RO79-3 scrise cum le-am predat (cazul „pană în rândul 1 înaintea primului punct → lista nopții 1 din nou”). Cred: da (85 %).
2. Niciunul din P6-727 … P6-729 nu atinge placa, `/disk/antrenare`, lista automată sau codul nopții care rulează (`cc24ac5` e deja pe stick). Cred: da, sigur pe cod (90 %).
3. P6-728 (mutarea ferestrei trase ca „mutare” în loc de cadru întreg): găsesc cel puțin un caz în care ecranul de la distanță poate arăta greșit (de ex. mutare peste marginea ecranului, peste altă fereastră, sau două mutări în același cadru). Cred: da, „probabil” (55 %).
4. P6-729 (rezervarea dinainte a tabelelor claselor): o capacitate rezervată prea mare dintr-un număr venit din pagină poate cere multă memorie; găsesc un caz de alocare mare sau unul în care rezervarea greșită schimbă rezultatul. Cred: cel puțin „probabil” (45 %).
5. Constatări noi de pierdere de date: 0 (85 %).
6. Raportul nopții 1: încă nu e în hub la ora citirii (80 %).
