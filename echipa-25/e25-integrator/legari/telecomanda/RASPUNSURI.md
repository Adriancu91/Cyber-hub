# Răspunsuri din codul OS-ului la întrebările `telecomanda` (1–10)

Citite de `e25-integrator` în `Adriancu91/cyber-universe`, `main` la `bb77acc6` (24 dec 2026). E **citire de cod**, nu probă.
„Sigur” = drumul urmărit de două ori. Unde trebuie o hotărâre, răspunsul rămâne al sesiunii OS sau al centrului.

| Nr. | Răspunsul | De unde |
|---|---|---|
| **1. Mouse** | **Apăsat și ridicat separat: da.** Un eveniment = mișcarea + starea celor 3 butoane după ea; „tras” merge deja la mutarea ferestrelor. **Rotița: nu există nicăieri** (nici în coadă, nici la mouse-ul PS/2 sau USB). **Programele primesc doar clicul din stânga**, în clipa apăsării (`Event::Click`); nu primesc mișcarea, ridicarea, butonul din dreapta sau rotița. Butoanele dreapta și mijloc ajung în coadă, dar serverul de ferestre se uită numai la trecerea butonului stâng. Coada ține 63 de evenimente, golită la ~10 ms; ce trece peste se pierde. (sigur) | `kernel/src/input/mod.rs` r. 9–33; `ui/server.rs` r. 65–69, 443–501; `ui/mod.rs` r. 334–376 |
| **2. Taste** | Doar: caractere, Enter, Backspace, Tab, Esc, cele 4 săgeți, Home, End, Delete, **F1** și Ctrl + literă mică. **Nu există:** Page Up / Down, Insert, F2–F12, Alt, Meta, Shift + săgeți, Ctrl + altceva decât o literă, tastă ridicată. O tastă e un singur eveniment, la apăsare. (sigur) | `kernel/src/drivers/keyboard.rs` r. 14–31, 142–222 |
| **3. Mutări** | **Nu le spune nimeni azi, dar pentru ferestre serverul știe:** `drag_to` are locul vechi și cel nou în aceeași clipă. Indiciul ar cere un loc unde să-l lase pentru sesiune, cu grijă la ce era acoperit de alte ferestre. La text derulat nu știe nimic: programul dă doar pixeli. Legarea de aici trimite lista goală; codorul găsește singur derularea. (sigur) | `ui/server.rs` r. 504–519 |
| **4. Ce s-a schimbat** | **Există, dar nu iese afară:** serverul ține un dreptunghi `damage` (unul singur, reuniunea tuturor) și îl consumă la fiecare `present`. Pentru telecomandă ar trebui o a doua reuniune, golită de sesiune. Atenție: consola fără desktop scrie direct, fără `damage`. (sigur) | `ui/server.rs` r. 126–127, 190–192, 557–582 |
| **5. Cursorul** | **Poziția: da** (`ui::cursor()`). **Imaginea fără săgeată: există doar pentru capturi** (`ui::capture`), care redesenează toate ferestrele la fiecare apel și lasă afară ferestrele de deasupra tuturor. Telecomanda ia azi copia ecranului, cu săgeata desenată în ea. `CUR ` cere deci lucru în serverul de ferestre, nu doar o legare. (sigur) | `ui/mod.rs` r. 138–142, 244–246; `ui/server.rs` r. 584–608, 656–681; `gfx/console.rs` r. 312–317 |
| **6. Codorul ca bibliotecă** | **Da, așa se leagă:** vezi `cec3/` de lângă fișierul acesta. | `legari/telecomanda/cec3/legare.diff` |
| **7. Rând necunoscut** | Răspunde `TXT REFUZAT: cerere necunoscuta` și **sesiunea merge mai departe**. O pagină nouă poate trimite deci `salut` unui OS vechi. (sigur) | `net/telecomanda.rs` r. 894–897 |
| **8. Text compus** | **Da:** `Key::Char` ține orice caracter Unicode, iar rândul `text` de azi trimite literele una câte una, cu ă â î ș ț cu tot (scenariul `telecomanda` cere exact „salut de pe telefon ăîșțâ”). Cel mult 200 de caractere pe rând. (sigur) | `net/telecomanda.rs` r. 1273–1287; `main.rs` r. 4757 |
| **9. `copiaza` / `lipeste`, `primeste` / `trimite`** | Forma lor: `copiaza` → `CLP ` + text; `lipeste <base64>` → `TXT LIPIT`; `primeste <nume> <octeti> <sha256>`, apoi `bucata <base64>` → `TXT PRIMIT`; `trimite <cale>` → `FIS ` + mărime + SHA-256 + cale, apoi `FIB ` + loc + octeți, apoi `TXT TRIMIS`. Memoria de copiere ține cel mult **64 KiB**, deci sub cei 256 KiB din protocolul §10. Una sau două forme: hotărârea sesiunii OS. (sigur) | `net/telecomanda.rs` r. 32–39, 903–944, 1202–1224; `ui/clip.rs` r. 10 |
| **10. Semn pe ecran, tastă de oprire** | **Nu există niciunul.** Cine e legat se vede doar cu comanda `telecomanda stare`; legătura se oprește cu `telecomanda opreste`, controlul se ia înapoi cu `telecomanda vedere`. Pe ecran apare singură doar fereastra parolei unice. (sigur) | `shell/mod.rs` r. 720–839; `net/telecomanda.rs` r. 355–382 |

## Ce înseamnă pentru T2
- La `SAL ` se poate spune azi, fără lucru în serverul de ferestre: `text`. `mouse` merge pentru clic stânga și ferestre trase.
  `rotita` nu se poate spune până nu există în coadă și la programe. `taste` doar parțial: ce lipsește la nr. 2 s-ar pierde fără semn.
- `m` are loc absolut, iar coada OS-ului are mișcări relative: legarea lui `intrari/` trebuie să facă diferența față de `ui::cursor()`,
  cum face azi `clic`.
