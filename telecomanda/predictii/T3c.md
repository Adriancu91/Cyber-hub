# Predicția pentru T3-c: telefonul (imitat) și desktopul nou al OS-ului — scrisă înainte de cod și de orice cifră

**Când:** 30 dec 2026, 20:36. **Unde:** SIMULARE în cloud, cu OS-ul adevărat (`cyber-universe`, `main` la `13efb1b`) pornit în QEMU fără KVM, pe 2 procesoare virtuale; telefonul e tot Chromium (390 × 844, doar degete). **Nu e un pas nou din coadă:** l-a găsit sesiunea.
**De ce acum:** de la T3-b (`48e9b5b`) desktopul OS-ului s-a schimbat: ferestrele deschise au etichete pe bara de jos (P6-696), „kronos” + Enter ar trebui să deschidă fereastra (P6-698, predarea mea), colțul tras face mărimi din 8 în 8 puncte (P6-704). Foaia dată Laboratorului (`../predare/T3b-laborator-tuf.md`) promite „proba: OK” pe `main`, deci trebuie să mai fie adevărat. Și nimeni n-a pus încă pagina cu OS-ul adevărat la 1920 × 1080, mărimea workstation-ului.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| S1 | `proba_t1g.py`, neschimbată, pe `main` de azi | O1–O11 trec | DA 85 % |
| S2 | `proba_t3b.py`, neschimbată, pe `main` de azi | F1–F11, F13 trec (F5 judecat ca la T3-b) | DA 75 % |
| S3 | „kronos” + Enter în căutare, de pe telefon | se deschide „Vorbeste cu Kronos” | DA 92 % |
| S4 | două ferestre deschise, ecranul încape tot, o atingere în mijlocul etichetei din spate | fereastra ei vine în față; pagina rămâne „cu control” | DA 88 % |
| S5 | degetul nu nimerește mijlocul: 20 de atingeri pe etichetă, alături cu până la ± 6 pixeli de telefon pe înălțime | la 1280 × 800 cel mult 14 din 20 nimeresc (eticheta are 24 de puncte = 7 pixeli); mărit la „Citeț”: 20 din 20 | DA 75 % |
| S6 | atins chiar pe marginea de jos a ecranului sau puțin sub ea (pagina primește până la 16 pixeli în afară) | nimic: în `user/src/bin/desktop.rs` (`click`) zonele barei se opresc cu 4 puncte înainte de margine, deci nici „Start”, nici „Cauta”, nici eticheta nu răspund | DA 85 % |
| S7 | fereastra Kronos mărită din colț: ținut apăsat și tras cu degetul | mărimea se schimbă cu cât s-a tras, ± 4 puncte | DA 65 % |
| S8 | OS-ul la 1920 × 1080: legarea, „Verifică”, controlul, un rând scris și citit înapoi | `CEC3`, copia identică, textul întreg | DA 75 % |
| S9 | la 1920 × 1080: de la atingere la imagine, mediana | ≤ 300 ms; procesorul e emulat, cifra nu spune nimic despre workstation | DA 60 % |
| S10 | la 1920 × 1080, ecranul întreg pe telefon: eticheta are ~5 pixeli înălțime; la „Citeț” | la „Citeț” ≥ 14 pixeli, și atingerea o nimerește din prima | DA 70 % |
| S11 | **adăugat la 20:49, după prima rulare** (văzut întâmplător la S6: Esc cu meniul Start deschis a închis fereastra Kronos). Cu o fereastră deschisă: atins „Start”, apoi butonul Esc al paginii | meniul rămâne, fereastra se închide: tastele merg la fereastra din față (`focus_index` în `kernel/src/ui/server.rs`), iar meniul e desenat în fereastra de fundal a desktopului | DA 95 % |
| S12 | **adăugat la 20:49, nevăzut încă, prezis din cod:** fereastra Kronos mărită pe tot ecranul, atins „Start” | OS-ul scrie „meniu deschis”, dar meniul nu se vede: e desenat dedesubtul ferestrei | DA 85 % |
| S13 | **adăugat la 20:58, înainte de cod:** două schimbări mici în OS, probate aici pe o copie — zonele barei până la marginea ecranului; meniul Start deasupra ferestrelor, cu tastele la el | S6, S11, S12 se întorc (marginea răspunde; Esc închide meniul; meniul se vede peste fereastra mărită); scenariile `desktop`, `windows`, `appwindow`, `lansator`, `telecomanda`, `telecomanda-cec3` trec | DA 75 % |

**Regula de judecată (nu se schimbă după cifre):** ce iese NU din pricina paginii se repară în pagină și se rulează din nou proba întreagă și cele vecine; ce iese NU din pricina OS-ului (și S6, dacă iese cum am prezis) se dă sesiunii OS ca notă cu rândul de cod și, dacă e mic, cu un `diff` probat aici; ce iese NU din pricina probei se repară în probă și se spune.
**Ce nu pot proba aici:** iPhone-ul, degetele adevărate (cei ± 6 pixeli sunt o presupunere a mea, nu o măsurătoare), releul adevărat, placa, viteza adevărată.
