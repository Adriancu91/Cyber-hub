# Funcțiile modulului Notițe (Cyber Office Studio), în ordinea folosirii

Scris de agentul `suita-os`, 23 dec 2026 (pasul 4 din `suita-os/COADA.md`). Sursa: depozitul suitei, citit la commitul `56cb20f` (11 nov 2026), și inventarele lui interne. Doar descriere scrisă de noi; niciun rând de cod din suită.
Formatul fișierului: `suita-os/formate/notite.md`.

## Pe scurt
- 158 de funcții, în 12 etape, așezate cum le folosește un om: întâi ce face în prima oră, apoi în prima săptămână, apoi restul.
- În suită azi: da 136, parțial 9, nu 13 (scor (da + 0,5 × parțial) / total = 88,9 %).
- Treapta 1 (prima oră): 19 funcții · Treapta 2 (prima săptămână): 52 · Treapta 3 (restul): 87.
- Caietul e un singur fișier JSON care se salvează singur; aplicația din OS trebuie să-l scrie înapoi fără să piardă nimic din ce nu înțelege (câmpuri necunoscute, notițe blocate, desene), altfel strică datele omului.
- Formatarea stă în semne simple chiar în text (`**aldin**`, `☐`, `# titlu`, `{roșu:…}`): se poate începe cu text simplu și adăuga desenarea semnelor pe rând, fără să se piardă nimic.
- Căutarea trebuie să meargă fără diacritice și fără litere mari („sedinta” găsește „Ședința”), iar textul notițelor e în română: diacriticele ș ț ă î â la scris, la sortare (ordinea românească) și în fonturi.
- Notițele blocate folosesc criptare standard (cheie din parolă cu mulți pași + AES-256-GCM, vezi §5.9 din format); mementourile cer ceas local și notificări de sistem.

## Cum se citește
- **Cod**: stabil, nu se renumerotează niciodată (NOT-001 …). O funcție nouă primește următorul număr liber.
- **În suită**: da / parțial / nu — cum e azi în suită (după inventarele interne, verificat în cod unde era îndoială).
- **Treapta**: 1 = prima oră (fără ea omul se oprește), 2 = prima săptămână, 3 = restul.
- **Proba**: cum verifici în OS că funcția merge, într-o propoziție măsurabilă (ce faci, ce trebuie să vezi). Unde se potrivește, numește un fișier de probă din `suita-os/formate/probe/notite/`.

## Etapa 1 — Deschiderea caietului și prima notiță
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| NOT-001 | Caietul se deschide singur | Deschide Notițe și își găsește notițele de data trecută, fără să caute fișierul. | Acasă → Notițe | — | da | 1 | Deschizi `bogat.snotes`: apar notițele vii, fără cele arhivate și fără cele din coș. |
| NOT-002 | Notiță nouă | Începe o notiță goală în caietul și secțiunea deschise. | Pornire → Notiță → + Notiță nouă | Ctrl+N | da | 1 | Ctrl+N pe `gol.snotes`: lista are o notiță, cu cursorul în text. |
| NOT-003 | Titlu și text | Scrie titlul și textul notiței, pe mai multe rânduri, cu diacritice. | câmpurile notiței deschise | — | da | 1 | Scrii „Ședință” și trei rânduri; după redeschidere sunt la fel, cu ș și ț. |
| NOT-004 | Lista notițelor | Vede toate notițele și o deschide pe cea dorită cu un clic. | coloana din stânga | — | da | 1 | Pe `bogat.snotes`: fixatele sus, apoi cea schimbată mai recent; clic deschide notița. |
| NOT-005 | Titlu din primul rând | O notiță fără titlu apare în listă după primul ei rând. | lista notițelor | — | da | 2 | Notiță fără titlu cu textul „Apel la bancă”: în listă scrie „Apel la bancă”. |
| NOT-006 | Notiță rapidă din orice loc | Apasă o tastă oriunde în sistem și scrie imediat o notiță nouă. | oriunde, cât e pornită suita | Ctrl+Alt+N | da | 2 | Din altă aplicație, Ctrl+Alt+N: apare Notițe cu o notiță nouă, gata de scris. |
| NOT-007 | „Ia o notiță…” peste carduri | Scrie un rând deasupra cardurilor și Enter; primul rând devine titlul. | Vizualizare → ▦ Carduri → „Ia o notiță…” | Enter | da | 2 | Scrii „Pâine\nlapte” și Enter: card nou cu titlul „Pâine” și textul „lapte”. |
| NOT-008 | Ștergerea unei notițe | Șterge notița deschisă; ea pleacă în coș, nu dispare. | Pornire → Notiță → Șterge | — | da | 1 | Ștergi o notiță: dispare din listă și apare în 🗑 Coș. |
| NOT-009 | Anulare și refacere | Își anulează greșeala: text, ștergere, mutare, culoare, bifă. | ↶ / ↷ în bară | Ctrl+Z / Ctrl+Y | da | 1 | Ștergi o notiță, Ctrl+Z (în afara textului): notița revine; Ctrl+Y o șterge iar. |
| NOT-010 | Copia unei notițe | Face o copie a notiței (text, poze, fișiere), de folosit ca model. | Pornire → Notiță → ⧉ Copie | Ctrl+Shift+D | da | 2 | Copiezi notița cu poză din `bogat.snotes`: apare a doua cu același titlu și poza. |
| NOT-011 | Notiță din șablon | Pornește din unul din 112 șabloane românești: ședință, cumpărături, jurnal, rețetă, călătorie, firmă… | Pornire → Notiță → Notiță nouă din șablon | — | da | 2 | Alegi șablonul de plan săptămânal: notița are zilele săptămânii curente, începând de luni. |
| NOT-012 | Deschide o notiță veche (.snote) | Aduce în caiet o notiță salvată separat, din varianta veche. | Fișier → Deschide .snote… | Ctrl+O | da | 3 | Deschizi `minim.snote`: notița intră în caiet cu titlul, textul și data ei; a doua oară nu se dublează. |
| NOT-013 | Înapoi și înainte între notițe | Se întoarce la notița deschisă înainte, ca într-un istoric. | ◀ / ▶ în bară | Alt+← / Alt+→ | da | 3 | Deschizi A, apoi B, Alt+←: e deschisă A; Alt+→: din nou B. |
| NOT-014 | Trecerea la notița vecină | Trece la notița următoare / dinainte sau la prima / ultima din listă. | din tastatură | Ctrl+PageUp/PageDown, Alt+PageUp/PageDown | da | 3 | Pe prima notiță, Ctrl+PageDown: e deschisă a doua; Alt+PageDown: ultima. |

## Etapa 2 — Scrisul și formatarea de bază
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| NOT-015 | Aldin | Îngroașă cuvintele alese. | Pornire → Text de bază → B | Ctrl+B | da | 1 | Alegi „preț”, Ctrl+B: se vede îngroșat, iar în fișier e `**preț**`. |
| NOT-016 | Cursiv | Înclină cuvintele alese. | Pornire → Text de bază → I | Ctrl+I | da | 1 | Ctrl+I pe un cuvânt: se vede înclinat și e scris `*cuvânt*`. |
| NOT-017 | Subliniat | Subliniază cuvintele alese. | Pornire → Text de bază → U | Ctrl+U | da | 1 | Ctrl+U pe un cuvânt: se vede subliniat și e scris `++cuvânt++`. |
| NOT-018 | Tăiat | Taie cu o linie ce nu mai e valabil. | Pornire → Text de bază → S | Ctrl+Shift+X | da | 2 | Ctrl+Shift+X pe „scrie”: se vede tăiat, ca în notița de ședință din `bogat.snotes`. |
| NOT-019 | Evidențiere | Marchează cu galben un cuvânt important. | Pornire → Text de bază | Ctrl+Shift+H | da | 2 | Ctrl+Shift+H pe un cuvânt: fundal galben, scris `==cuvânt==`. |
| NOT-020 | Culoarea textului și a fundalului | Colorează textul sau fundalul lui (8 culori fiecare) ori scoate culoarea. | Pornire → Text de bază → 🎨 Culoare | — | da | 2 | Pe `bogat.snotes`, „roșu” se vede roșu și „evidențiat galben” pe galben. |
| NOT-021 | Titluri 1–6 | Face din rând un titlu mare, mijlociu sau mic. | Pornire → Stiluri | Ctrl+Alt+1…6, Ctrl+Alt+0 | da | 1 | Ctrl+Alt+1 pe un rând: devine titlu mare, scris `# rând`. |
| NOT-022 | Stiluri Citat, Sursă, Cod | Pune un rând ca citat, ca sursă sau ca text de cod. | Pornire → Stiluri | — | da | 3 | „Un citat scurt.” din `bogat.snotes` apare cursiv și gri. |
| NOT-023 | Golire formatare | Readuce rândul la text obișnuit, fără titlu, culori sau aliniere. | Pornire → Text de bază → ⌫ Golire formatare | Ctrl+Shift+N | da | 2 | Pe un titlu colorat, Ctrl+Shift+N: rămâne doar textul simplu. |
| NOT-024 | Mărimea textului | Face o bucată de text mai mare sau mai mică (5 mărimi). | Pornire → Text de bază → Aa Mărime | — | parțial | 3 | `{mare:mare}` din `bogat.snotes` se vede de 1,3 ori mai mare la Lectură. |
| NOT-025 | Fontul | Alege fontul unei bucăți sau al întregii notițe (14 fonturi). | Pornire → Text de bază → 𝐅 Font | — | parțial | 3 | Notița „Formule de arii” din `bogat.snotes` e cu serife; „alt font” din ședință la fel. |
| NOT-026 | Listă cu buline | Face o listă cu buline; Enter continuă lista. | Pornire → Text de bază → • Listă | Ctrl+Shift+8 / Ctrl+. | da | 1 | Trei rânduri, Ctrl+Shift+8: încep cu „• ”; Enter pe ultimul pune bulina următoare. |
| NOT-027 | Listă numerotată | Face o listă 1., 2., 3.; numerele se refac la Enter. | Pornire → Text de bază → 1. Numerotată | Ctrl+Shift+7 / Ctrl+/ | da | 1 | Trei rânduri, Ctrl+Shift+7: 1., 2., 3.; Enter după 2 dă un 3 nou și renumerotează. |
| NOT-028 | Retragere și sub-liste | Mută rândul mai la dreapta sau înapoi, ca sub-listă. | în text | Tab / Shift+Tab | da | 2 | Tab pe un rând de listă: se retrage 4 spații; Shift+Tab îl aduce înapoi. |
| NOT-029 | Aliniere | Pune rândul la stânga, la mijloc, la dreapta sau la ambele margini. | Pornire → Text de bază → ⇔ Aliniere | Ctrl+L / Ctrl+R / Ctrl+J | da | 2 | Rândul „Proiectul nou” din `bogat.snotes` apare centrat. |
| NOT-030 | Formatarea văzută pe loc | Vede aldinul, culorile și titlurile direct cât scrie, cu semnele estompate. | Vizualizare → 𝐁 Formatare la vedere | — | da | 2 | Cu ea pornită, `**preț**` se vede îngroșat în câmpul de scris, iar literele nu se mută. |
| NOT-031 | Verificare ortografică | Vede cuvintele greșite subliniate și alege o corectură din clic dreapta. | automat în text; Revizuire → Verificare | — | da | 2 | Scrii „sedinta greșeală”: „sedinta” e subliniat; clic dreapta arată „ședința”. |
| NOT-032 | Diacritice automate | Pune diacriticele lipsă în textul ales sau în toată notița. | Revizuire → Verificare → Diacritice | — | da | 2 | „sedinta de sambata” devine „ședința de sâmbătă”. |
| NOT-033 | Gramatică | Vede greșelile de gramatică ale notiței și le corectează cu un clic. | Revizuire → Verificare → ✓ Gramatică | — | da | 3 | „merg merg acasa” arată cuvântul repetat; Corectează lasă unul. |
| NOT-034 | Legătură web | Pune o adresă web în text și o deschide cu Ctrl+clic. | Inserare → Linkuri → 🔗 Legătură | Ctrl+K | da | 2 | Ctrl+clic pe adresa din notița de ședință din `bogat.snotes` deschide pagina în navigator. |
| NOT-035 | Legături între notițe | Scrie `[[Titlu]]` ca să sară la altă notiță. | în text | — | da | 3 | În `bogat.snotes`, clic pe `[[Lista de cumpărături]]` deschide lista de cumpărături. |
| NOT-036 | Data și ora | Scrie data de azi sau ora la cursor. | Inserare → Marcaj de timp → 📅 Dată / 🕐 Oră | Alt+Shift+D / Alt+Shift+T | da | 2 | Alt+Shift+D scrie data de azi în forma zz.ll.aaaa. |
| NOT-037 | Simboluri | Pune un semn care nu e pe tastatură (€, °, →, ±…). | Inserare → Simboluri → Ω | — | da | 3 | Alegi „€”: apare la cursor. |
| NOT-038 | Ecuații | Scrie o formulă (fracții, puteri, radicali, sume) desenată frumos. | Inserare → Simboluri → √x Ecuație | — | parțial | 3 | `{ecuație:a/b + x^2}` din `bogat.snotes` se vede ca fracție cu putere la Lectură. |

## Etapa 3 — Liste de bifat
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| NOT-039 | Listă de bifat | Face din rânduri o listă cu căsuțe ☐. | Pornire → Etichete → ☐ De făcut | Ctrl+1 / Ctrl+Shift+L | da | 1 | Trei rânduri, Ctrl+Shift+L: fiecare începe cu ☐. |
| NOT-040 | Bifare cu clic | Bifează sau debifează un element cu un clic pe căsuță. | căsuța ☐ din text | — | da | 1 | Clic pe „☐ pâine” din `bogat.snotes`: devine ☑, restul textului neschimbat. |
| NOT-041 | Câte sunt gata | Vede câte elemente sunt bifate din câte (☑ 2/5). | lângă notiță și în listă | — | da | 2 | Lista de cumpărături din `bogat.snotes` arată 1 din 4 bifate. |
| NOT-042 | Sub-elemente | Pune elemente sub alt element, retrase. | în text | Tab / Shift+Tab | da | 2 | „lapte fără lactoză” din `bogat.snotes` apare sub „lapte”, retras. |
| NOT-043 | Mutarea elementelor | Mută un element (cu sub-elementele lui) mai sus sau mai jos. | tragere de căsuță | Alt+↑ / Alt+↓ | da | 2 | Alt+↑ pe „mere”: urcă deasupra lui „lapte” cu tot cu sub-element. |
| NOT-044 | Bifatele jos | Coboară elementele bifate la capătul listei, o dată sau mereu. | Pornire → Etichete → Elementele bifate | — | da | 2 | „Mută bifatele jos” pe `bogat.snotes`: „lapte” ajunge ultimul, cu sub-elementul lui. |
| NOT-045 | Debifează tot / șterge bifatele | Începe lista din nou sau scoate ce e gata. | Pornire → Etichete → Elementele bifate | — | da | 3 | „Șterge elementele bifate”: din lista de cumpărături dispare „lapte” cu sub-elementul. |
| NOT-046 | Semne pe rând | Marchează un rând ca Important, Întrebare, Idee, De sunat, De ținut minte. | Pornire → Etichete → Semn pe rând | Ctrl+2…Ctrl+6 | da | 3 | Ctrl+2 pe un rând pune ⭐ la început; din nou îl scoate. |
| NOT-047 | Rezumatul a ce e de făcut | Vede, din toate notițele, ce e de făcut și rândurile cu semne. | Pornire → Etichete → 🏷 Găsire etichete | — | da | 3 | Pe `bogat.snotes`: apar ☐ pâine, ☐ mere, ⭐ Termenul, ❓ Cine; clic deschide notița. |

## Etapa 4 — Tabele, poze și fișiere în notiță
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| NOT-048 | Tabel | Pune un tabel cu cap în notiță. | Inserare → Tabel | — | da | 2 | Tabelul „Lună / Cheltuieli” din `bogat.snotes` apare ca tabel cu cap și două rânduri. |
| NOT-049 | Lucrul în tabel | Trece între celule cu Tab, adaugă sau scoate rânduri și coloane. | fila Tabel | Tab / Shift+Tab, Enter | da | 2 | Tab în ultima celulă face rând nou; „− Coloană” scoate coloana cu cursorul. |
| NOT-050 | Sortarea tabelului | Ordonează rândurile după o coloană, A→Z sau Z→A. | fila Tabel | — | da | 3 | Sortare Z→A pe coloana Cheltuieli: „1.200” trece înaintea lui „950”. |
| NOT-051 | Poze | Pune poze cu butonul, cu lipire sau trăgându-le în notiță. | Inserare → Imagini → 🖼 Poză | Ctrl+V | da | 1 | Lipești o poză: apare sub text; după redeschiderea caietului e tot acolo. |
| NOT-052 | Mărimea pozelor | Alege poze mici, mijlocii sau mari pe notiță. | fila Poză | — | da | 2 | Notița „Formule de arii” din `bogat.snotes` arată poza mare. |
| NOT-053 | Rotire și decupare | Întoarce o poză sau îi taie marginile. | fila Poză → ⟳ / ✂ | — | da | 2 | Rotești o poză lată: devine înaltă; decupezi jumătate: rămâne jumătatea aleasă. |
| NOT-054 | Poza mărită | Dă clic pe o poză ca s-o vadă mare; Esc o închide. | clic pe poză | Esc | da | 3 | Clic pe poza din „Formule de arii”: se vede pe ecran mare; Esc revine. |
| NOT-055 | Captură de ecran | Pune în notiță o fereastră sau o bucată din ecran. | Inserare → Imagini → 📸 Captură | — | da | 2 | Alegi o fereastră: poza ei apare în notiță. |
| NOT-056 | Textul din poze | Copiază textul citit dintr-o poză sau îl pune în notiță. | fila Poză → ↧ Pune în notiță | — | da | 3 | Pe poza din „Formule de arii”, ↧ scrie la cursor „arie = l × L”. |
| NOT-057 | Atașarea fișierelor | Atașează un fișier de orice fel (contract, tabel, PDF). | Inserare → Fișiere → 📎 Fișier | — | da | 2 | „Anexe la ședință” din `bogat.snotes` arată „Anexa 1.pdf”, din `Notițe-atașamente/`. |
| NOT-058 | Deschiderea atașamentului | Deschide fișierul atașat în aplicația lui din suită sau salvează o copie. | butonul de lângă atașament | — | da | 3 | Clic pe „Anexa 1.pdf”: se deschide PDF-ul; dacă lipsește din dosar, apare numele, fără cădere. |
| NOT-059 | Paginile PDF-ului în notiță | Vede paginile unui PDF atașat ca poze, direct în notiță. | 🖨 Pagini, lângă PDF-ul atașat | — | da | 3 | La „Anexa 1.pdf”: pagina apare ca poză sub notiță. |
| NOT-060 | Înregistrare audio | Înregistrează de la microfon și ascultă în notiță. | Inserare → Înregistrare → 🎙 Înregistrează | — | da | 3 | 5 secunde înregistrate: apare un fișier sunet de ~5 s, care se aude. |
| NOT-061 | Înregistrare video | Filmează cu camera (cu sunet) și vede clipul în notiță. | Inserare → Înregistrare → 📹 Video | — | da | 3 | 5 secunde filmate: clipul apare în notiță și se redă după repornire. |
| NOT-062 | Tabel dintr-o foaie de calcul | Aduce o foaie .xlsx / .ods / .csv ca tabel și îl reîmprospătează. | Inserare → Tabel → ▦ Foaie de calcul… | — | parțial | 3 | Pui un .csv de 3 × 3: apare tabelul; schimbi o celulă în fișier, ↻ arată valoarea nouă. |
| NOT-063 | Schemă | Pune o schemă gata făcută (proces, ciclu, piramidă… 16 feluri) și o schimbă. | Inserare → ◇ Schemă… | — | parțial | 3 | Pui un proces cu 3 pași: apare poza schemei; ◇ pe ea redeschide cei 3 pași. |
| NOT-064 | Model 3D ca poză | Rotește un model .obj / .stl și îl pune în notiță ca poză. | Inserare → 🧊 Model 3D… | — | da | 3 | Un cub .obj rotit: în notiță apare poza lui, iar numele fișierului se găsește la căutare. |
| NOT-065 | Pictograme | Pune o pictogramă mică în notiță. | Inserare → Imagini → ☺ Pictograme | — | da | 3 | Alegi o pictogramă: apare în notiță. |
| NOT-066 | Fișa legăturilor web | Vede sub notiță titlul, descrierea și poza paginilor din text. | 🔍 Previzualizare, sub notiță | — | parțial | 3 | Notița de ședință din `bogat.snotes` arată fișa „Un articol de probă”, fără să intre pe internet. |
| NOT-067 | Clip video de pe internet | Vede fișa unui clip cu ▶; clipul pornește în navigator. | 🔍 Previzualizare | — | parțial | 3 | La o adresă de clip, fișa are ▶; clic deschide clipul în navigator, nu în notiță. |

## Etapa 5 — Organizarea
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| NOT-068 | Fixare sus | Fixează notițele importante deasupra listei. | 📌 pe notiță sau pe card | — | da | 2 | În `bogat.snotes` lista de cumpărături e prima, deși nu e cea mai nouă. |
| NOT-069 | Culoarea notiței | Colorează cardul notiței (7 culori). | Pornire → Notiță → Culoarea notiței | — | da | 2 | Lista de cumpărături din `bogat.snotes` e galbenă, „Pânză liberă” albastră. |
| NOT-070 | Fundal ilustrat | Pune sub notiță un model discret (cumpărături, călătorie, idei…). | Vizualizare → Configurare pagină → Fundalul notiței | — | da | 3 | Lista de cumpărături din `bogat.snotes` are fundalul de cumpărături, și în listă. |
| NOT-071 | Foaie cu linii sau pătrățele | Pune sub text (și sub desen) linii sau pătrățele, ca într-un caiet. | Vizualizare → Configurare pagină → Foaia notiței | — | da | 3 | „Formule de arii” din `bogat.snotes` are pătrățele la pasul rândurilor. |
| NOT-072 | Secțiuni | Împarte notițele în secțiuni (Serviciu, Casă…), le redenumește și le șterge. | + Secțiune; dublu clic pe secțiune | — | da | 2 | `bogat.snotes` arată secțiunile, inclusiv una goală; clic pe „Lucru” lasă doar notițele ei. |
| NOT-073 | Grupuri de secțiuni | Strânge secțiunile într-un grup care se deschide și se închide. | „Grup / Secțiune” la + Secțiune | — | da | 3 | Grupul din `bogat.snotes` se strânge cu un clic și își ascunde secțiunile. |
| NOT-074 | Mai multe caiete | Ține caiete separate (Serviciu, Școală, Casă), fiecare cu secțiunile lui. | lista 📓 → ＋ Caiet | — | da | 2 | `bogat.snotes` are caietul „Școală” cu „Formule de arii”, separat de „Caietul meu”. |
| NOT-075 | Culoarea secțiunilor și a caietelor | Dă culori secțiunilor și caietelor, ca să le recunoască repede. | dublu clic pe secțiune; ✎ la caiet | — | da | 3 | Caietele din `bogat.snotes` apar cu culorile lor în lista 📓. |
| NOT-076 | Mutare și copiere în altă secțiune sau caiet | Mută notița (cu subpaginile) sau face o copie în altă secțiune ori caiet. | Pornire → Notiță → Secțiunea / Caietul notiței | — | da | 2 | Muți „Ședința de luni” în alt caiet: pleacă și „Anexe la ședință”, subpagina ei. |
| NOT-077 | Subpagini | Pune o notiță sub alta, pe cel mult două niveluri. | Pornire → Notiță → Pagini și subpagini | Ctrl+Alt+Shift+N, Ctrl+Alt+] / [ | da | 3 | În `bogat.snotes`, „Anexe la ședință” stă retrasă sub „Ședința de luni”. |
| NOT-078 | Ordinea mea | Trage notițele în listă sau în carduri, în ordinea dorită. | tragere în listă | — | da | 2 | Tragi a treia notiță sus: rămâne sus și după redeschidere. |
| NOT-079 | Sortarea listei | Ordonează după modificare, după creare sau după titlu (A–Z românesc). | lista ↕ sub căutare | — | da | 2 | Sortare după titlu: „Anexe” înaintea lui „Ședința”, „Ș” după „S”. |
| NOT-080 | Etichete | Scrie `#cuvânt` în notiță și filtrează dintr-un clic. | în text; lista etichetelor | — | da | 2 | Clic pe `#casa` în `bogat.snotes`: rămâne doar lista de cumpărături. |
| NOT-081 | Redenumirea etichetelor | Schimbă numele unei etichete în toate notițele sau o scoate. | dublu clic pe etichetă | — | da | 3 | Redenumești `#sedinta` în `#intalnire`: titlul notiței de ședință se schimbă și el. |
| NOT-082 | Arhivă | Ascunde notițele vechi fără să le șteargă; se găsesc la căutare. | 🗄 Arhivează; filtrul 🗄 Arhivă | — | da | 2 | Notița arhivată din `bogat.snotes` lipsește din listă, dar apare în 🗄 Arhivă și la căutare. |
| NOT-083 | Carduri sau listă | Vede notițele ca niște cartonașe pe tot ecranul sau ca listă. | Vizualizare → ☰ Listă / ▦ Carduri | — | da | 2 | ▦ Carduri: fiecare notiță e un card cu primele rânduri și prima poză. |
| NOT-084 | Notițele fixate pe Acasă | Vede notițele fixate direct pe ecranul Acasă al suitei. | Acasă → 📌 Notițe fixate | — | da | 3 | Pe Acasă apare lista de cumpărături; clic o deschide în Notițe. |

## Etapa 6 — Căutarea
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| NOT-085 | Căutare în toate notițele | Scrie un cuvânt și vede pe loc notițele care îl au, fără grijă de diacritice. | căutarea de sus din listă | Ctrl+E | da | 1 | Cauți „sedinta” în `bogat.snotes`: apare „Ședința de luni”. |
| NOT-086 | Rezultatele evidențiate | Vede cuvântul căutat colorat în notiță. | automat la căutare | — | da | 2 | După „termenul”, cuvântul „Termenul” e evidențiat în notița de ședință. |
| NOT-087 | Găsește în notiță | Caută doar în notița deschisă și trece de la o potrivire la alta. | Găsește în notiță | Ctrl+F, F3 / Shift+F3 | da | 2 | Ctrl+F „lapte” în lista de cumpărături: „1 / 2”, F3 trece la a doua. |
| NOT-088 | Căutare în textul pozelor | Găsește o notiță după textul scris într-o poză (bon, act). | automat la căutare | — | da | 3 | Cauți „arie” în `bogat.snotes`: apare „Formule de arii”, din textul pozei. |
| NOT-089 | Căutare în atașamente | Găsește o notiță după textul PDF-ului atașat. | automat la căutare | — | da | 3 | Cauți „anexa de proba”: apare „Anexe la ședință”. |
| NOT-090 | Filtre | Lasă doar notițele cu liste, poze, PDF, memento, o culoare sau schimbate azi / în 7 zile. | lista ⚲ sub căutare | — | da | 2 | Filtrul „memento” pe `bogat.snotes` lasă doar lista de cumpărături. |
| NOT-091 | Căutare doar în secțiune | Caută numai în secțiunea aleasă. | căutarea, cu o secțiune aleasă | — | da | 3 | Cu „Lucru” aleasă, „cumpărături” nu găsește lista de cumpărături. |
| NOT-092 | Căutarea de pe Acasă | Găsește notițele din căutarea generală a suitei. | Acasă → căutare | — | da | 3 | Pe Acasă, „sedinta” arată notița de ședință printre rezultate. |

## Etapa 7 — Salvarea, coșul și siguranța
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| NOT-093 | Salvare automată | Nu apasă nimic: caietul se salvează singur la scurt timp după fiecare schimbare. | automat | — | da | 1 | Scrii un rând și închizi brusc după 3 s: la redeschidere rândul e acolo. |
| NOT-094 | Fișierul rămâne întreg | Lucrează liniștit: ce nu se schimbă rămâne neatins în caiet. | automat la salvare | — | da | 1 | Deschizi și salvezi `bogat.snotes` fără schimbări: același conținut JSON. |
| NOT-095 | Coșul de gunoi | Își readuce o notiță ștearsă sau golește coșul; după 30 de zile pleacă singură. | 🗑 Coș → ↩ Readu / Șterge definitiv / Golește coșul | — | da | 2 | În 🗑 Coș din `bogat.snotes` e o notiță; ↩ Readu o pune înapoi în listă. |
| NOT-096 | Versiuni | Deschide o variantă mai veche a caietului (ultimele 30, păstrate singure). | Revizuire → Istoric → Versiuni | — | da | 2 | Ștergi un paragraf, deschizi Versiuni: varianta de dinainte îl are. |
| NOT-097 | Caietul stricat nu se deschide | Primește un mesaj clar dacă fișierul nu e un caiet de notițe. | la deschidere | — | da | 2 | `refuzat-alt-format.snotes` și `refuzat-fara-lista.snotes`: mesaj, nicio cădere, nimic scris peste. |
| NOT-098 | Repararea valorilor greșite | Deschide un caiet cu valori ciudate fără să piardă textul. | la deschidere | — | da | 3 | `ciudat.snotes` citit și salvat dă exact `ciudat.asteptat.snotes`. |
| NOT-099 | Notiță blocată cu parolă | Ascunde o notiță cu parolă (text, poze, fișiere criptate) și scoate parola. | Revizuire → Protecție → 🔒 Blochează / Scoate parola | — | da | 3 | În `bogat.snotes`, parola `parola-de-proba` arată „Text ascuns de probă.”; altă parolă e refuzată. |
| NOT-100 | Blocare singură | Notița deblocată se închide singură după 5 minute fără mișcare. | automat | — | da | 3 | Deblochezi, aștepți 5 minute fără tastă: notița cere din nou parola. |

## Etapa 8 — Desenul de mână și pânza liberă
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| NOT-101 | Desen de mână | Desenează cu mausul, creionul sau degetul; desenul intră în notiță. | Desenare → Desen → Pânză de desen | — | da | 3 | Tragi o linie și închizi: desenul apare ca poză în notiță. |
| NOT-102 | Culori și grosimi | Alege culoarea și grosimea creionului. | Desenare → Stilouri | — | da | 3 | Creion roșu gros: linia nouă e roșie și mai lată decât cea subțire. |
| NOT-103 | Apăsarea creionului | Linia e mai groasă unde creionul tabletei apasă mai tare. | Desenare → Stilouri | — | da | 3 | Desenul din `bogat.snotes` are apăsări 0,5–0,6: linia își schimbă grosimea. |
| NOT-104 | Radieră | Șterge bucăți din desen. | Desenare → Unelte → Radieră | — | da | 3 | Radiera din desenul din `bogat.snotes` lasă o pată albă peste linia albastră. |
| NOT-105 | Anularea ultimei linii | Scoate ultima linie trasă. | fereastra Desen | Ctrl+Z | da | 3 | Trei linii, Ctrl+Z: rămân două. |
| NOT-106 | Marker transparent | Evidențiază cu o culoare prin care se vede ce e dedesubt. | Desenare → Stilouri → 🖍 Marker | — | da | 3 | Marker galben peste text: textul se vede, culoarea nu se închide la treceri repetate. |
| NOT-107 | Lasou | Încercuiește linii ca să le mute sau să le șteargă. | Desenare → Unelte → ➰ Lasou | Delete, Esc | da | 3 | Încercuiești o linie și o tragi: se mută; Delete o șterge. |
| NOT-108 | Forme | Trage linii drepte, dreptunghiuri și cercuri. | Desenare → Forme | Shift (cerc rotund) | da | 3 | Dreptunghiul roșu din desenul din `bogat.snotes` se vede cu colțurile drepte. |
| NOT-109 | Din mâzgălitură în formă | Un cerc tras de mână devine un cerc curat. | Desenare → Forme → ◇ Forme | — | da | 3 | Cu ◇ pornit, un oval strâmb tras de mână devine elipsă curată. |
| NOT-110 | Riglă și raportor | Trage linii drepte de-a lungul riglei sau arce după raportor. | Desenare → 📏 Riglă / ◠ Raportor | — | da | 3 | Rigla la 45°: linia trasă lângă ea iese exact la 45°. |
| NOT-111 | Desen peste poză | Desenează peste o poză (încercuiri, săgeți) și o înlocuiește. | Desenare → Desen → ✎ Peste poza aleasă | — | da | 3 | Încercuiești ceva pe o poză: poza din notiță are cercul pe ea. |
| NOT-112 | Desenul rămâne editabil | Redeschide desenul pus în notiță, linie cu linie, și îl schimbă. | ✎ pe desen | — | da | 3 | ✎ pe desenul din `bogat.snotes`: apar cele 3 linii, fiecare de mutat sau șters. |
| NOT-113 | Reluarea desenului | Vede desenul refăcându-se în ordinea în care a fost tras. | fila Poză → ▶ Reluare | — | da | 3 | ▶ pe desenul din `bogat.snotes`: întâi linia albastră, apoi dreptunghiul, apoi radiera. |
| NOT-114 | Scris de mână → text | Scrisul de mână citeț se citește și se pune în notiță ca text. | fila Poză → ↧ Pune în notiță | — | parțial | 3 | Scrii de mână „casa” citeț: ↧ pune „casa” la cursor. |
| NOT-115 | Pânza liberă | Pune casete de text oriunde pe pagină, le mută și le lățește. | Inserare → ▣ Casetă liberă | — | da | 3 | „Pânză liberă” din `bogat.snotes` arată 3 casete la locurile lor. |
| NOT-116 | Poze și grupuri pe pânză | Pune poze pe pânză și leagă casetele ca să se miște împreună. | Inserare → ▣ Casetă liberă → ⧉ Grupează | Alt+săgeți | da | 3 | Tragi caseta din stânga din `bogat.snotes`: se mută și cea din grupul ei. |
| NOT-117 | Scris direct pe pânză | Scrie cu creionul pe pânză; după o pauză scurtă devine casetă cu desen. | Inserare → ✎ Desen pe pânză | — | da | 3 | Scrii un cuvânt pe pânză și aștepți 2 s: apare o casetă cu desenul în același loc. |

## Etapa 9 — Mementouri și sarcini
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| NOT-118 | Memento | Alege o zi și o oră la care să-i amintească de notiță. | Inserare → Memento | — | da | 2 | Pui un memento peste 2 minute: după 2 minute vine notificarea cu titlul notiței. |
| NOT-119 | Notificare în sistem | Primește o notificare pe ecran la ora mementoului, chiar cu altă aplicație în față. | automat | — | da | 2 | Cu altă fereastră în față, mementoul de peste 1 minut apare ca notificare. |
| NOT-120 | Mementourile de azi | Vede mementourile de azi și pe cele trecute, în ordinea orei. | ⏰ Azi | — | da | 2 | Două mementouri azi, la 9 și la 15: apar în ⏰ Azi în ordinea asta. |
| NOT-121 | Memento care se repetă | Primește mementoul zilnic, săptămânal, lunar sau anual. | Inserare → Memento → 🔁 | — | da | 3 | Lista de cumpărături din `bogat.snotes`: după 5 ian 2027, următorul memento e 12 ian 2027, aceeași oră locală. |
| NOT-122 | Export sarcini (.ics) | Duce elementele de bifat în calendar, ca sarcini. | Fișier → Export sarcini (.ics) | — | da | 3 | Lista de cumpărături dă un .ics cu 4 sarcini, „lapte” terminată, termenul = mementoul. |
| NOT-123 | Import sarcini (.ics) | Aduce înapoi bifele făcute în calendar. | Fișier → Import sarcini (.ics)… | — | da | 3 | Bifezi „pâine” în .ics-ul exportat și îl imporți: „pâine” devine ☑; Ctrl+Z anulează. |

## Etapa 10 — Importul
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| NOT-124 | Lipirea din pagini web și documente | Lipește text copiat; listele, căsuțele, legăturile și tabelele rămân. | în text | Ctrl+V; Ctrl+Shift+V (text simplu) | da | 2 | Lipești o pagină cu o listă și un tabel 2 × 2: apar „• ” și rândurile de tabel. |
| NOT-125 | E-mail tras în notiță | Trage un e-mail salvat (.eml / .msg) și primește subiectul, antetul, textul, pozele și atașamentele. | tragere în notiță | — | da | 3 | Tragi un .eml cu o poză și un atașament: textul la cursor, poza la poze, fișierul la atașamente. |
| NOT-126 | Import din exportul altor aplicații de notițe | Aduce notițe dintr-un fișier .enex sau dintr-o arhivă .zip / .json cu notițe. | Fișier → Importă notițe… | — | da | 3 | Un .enex cu 3 notițe: intră 3; importat a doua oară, nu se dublează. |
| NOT-127 | Pagini exportate ca .docx | Aduce paginile altor caiete, exportate de acolo ca .docx. | Fișier → Importă notițe… | — | parțial | 3 | Un .docx cu titlu, listă și tabel: devine o notiță cu aceleași titlu, listă și tabel. |
| NOT-128 | Import .md | Aduce o notiță scrisă în format .md. | — | — | nu | 3 | Un .md cu titlu, listă de bifat și aldin: devine notiță cu `# `, `☐ ` și `**…**`. |

## Etapa 11 — Exportul, tipărirea și trimiterea
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| NOT-129 | Tipărire / Export PDF | Tipărește notița sau o face PDF (text, liste, poze). | Fișier → Export PDF | — | da | 1 | Lista de cumpărături ca PDF: o pagină cu titlul, căsuțele ☐ / ☑ și diacriticele. |
| NOT-130 | Tot caietul într-un PDF | Face un singur PDF cu toate notițele, fiecare pe pagina ei. | Fișier → PDF toate | — | da | 2 | `minim.snotes` plus două notițe noi dă un PDF de 3 pagini, câte una pe notiță. |
| NOT-131 | Export .docx | Salvează notița ca document .docx (titlu, formatare, liste, tabele, poze). | Fișier → Export .docx | — | da | 2 | Notița de ședință ca .docx: titlurile, tabelul și culoarea roșie se văd în orice editor. |
| NOT-132 | Export .odt | Salvează notița ca document .odt. | Fișier → Export .odt | — | da | 3 | Notița de ședință ca .odt: titlurile și tabelul rămân. |
| NOT-133 | Export .html | Salvează notița ca pagină web într-un fișier, cu pozele în ea. | Fișier → Export .html | — | da | 3 | „Formule de arii” ca .html: se deschide în navigator cu poza, fără alte fișiere. |
| NOT-134 | Export .mht | Salvează notița ca pagină web într-un fișier .mht. | Fișier → Export .mht | — | da | 3 | „Formule de arii” ca .mht: se deschide în navigator cu poza. |
| NOT-135 | Export .md | Salvează notița sau toate notițele ca text .md. | Fișier → Export .md / Export toate (.md) | — | da | 3 | Lista de cumpărături ca .md: „- [ ] pâine”, „- [x] lapte” și sub-elementul retras. |
| NOT-136 | Trimitere prin e-mail | Deschide un mesaj nou, gata de trimis, cu notița formatată în el. | Fișier → ✉ Trimite prin e-mail | — | da | 2 | Pe notița de ședință: un mesaj nou cu subiectul = titlul și tabelul în text, fără destinatar. |
| NOT-137 | Notița ca document | Face din notiță un document de formatat și tipărit în Docs. | Fișier → → Docs | — | da | 2 | → Docs pe notița de ședință: documentul are titlurile, tabelul și aldinul. |
| NOT-138 | Lista de bifat ca tabel | Face din lista de bifat un tabel cu Nr., De făcut, Gata. | Fișier → → Sheets | — | da | 3 | → Sheets pe lista de cumpărături: 4 rânduri, „lapte” cu Gata = Da. |

## Etapa 12 — Vizualizarea și restul
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| NOT-139 | Mărirea textului | Mărește sau micșorează textul notiței. | Vizualizare → Zoom; − / % / + jos | Ctrl + rotița | da | 2 | Zoom 150 %: literele notiței sunt de 1,5 ori mai mari, lista neschimbată. |
| NOT-140 | Lectură | Citește notița liniștit: literă mare, fundal sepia sau întunecat, citire cu voce. | Vizualizare → 📖 Lectură | Esc | da | 3 | Notița de ședință în Lectură: tabel adevărat, ecuația desenată; Esc revine. |
| NOT-141 | Ecran complet | Vede doar notița, centrată, pe tot ecranul. | Vizualizare → ⛶ Ecran complet | Esc | da | 3 | ⛶: dispar lista și bara; Esc le aduce înapoi. |
| NOT-142 | Temă întunecată | Lucrează pe fundal închis, cu culorile notițelor potrivite. | tema suitei | — | da | 3 | Cu tema întunecată, cardul galben din `bogat.snotes` are fundal galben închis. |
| NOT-143 | Lipită pe margine | Ține notițele într-o coloană îngustă pe marginea ecranului, mereu deasupra. | Vizualizare → Fereastră → 📌 Lipește pe margine / ⬆ Mereu deasupra | — | da | 3 | 📌: fereastra devine coloană îngustă în dreapta, deasupra celorlalte. |
| NOT-144 | Notița în fereastră separată | Ține o singură notiță într-o fereastră mică, legată de caiet. | Vizualizare → Fereastră → 🗗 Fereastră separată | — | da | 3 | Scrii în fereastra mică: același rând apare în caiet și se salvează. |
| NOT-145 | Verificarea accesibilității | Află ce face notița greu de citit (titluri sărite, tabele fără cap, contrast mic). | Revizuire → Accesibilitate → ♿ | — | da | 3 | Notiță cu `#` apoi `###`: apare „titlu care sare un nivel”; clic duce cursorul acolo. |
| NOT-146 | Lucru fără internet | Folosește tot modulul fără internet; nimic nu pleacă din calculator. | tot modulul | — | da | 2 | Cu rețeaua oprită, toate probele de mai sus cu treapta 1 trec. |

## Ce nu se cere în OS
Funcțiile de mai jos depind de cloud, de servicii străine, de AI sau de alte programe. Nici suita nu le are: intră în total ca „nu”, la treapta 3.

| Cod | Funcția | De ce nu |
|---|---|---|
| NOT-147 | Partajare și colaboratori pe o notiță | cere un serviciu online cu conturi |
| NOT-148 | Editare simultană și autorii schimbărilor | cere un server care împacă schimbările mai multor oameni |
| NOT-149 | Sincronizare între dispozitive | cere un serviciu online sau un dosar sincronizat de altcineva |
| NOT-150 | Aplicații pe telefon și pe web legate de același caiet | cere sincronizare online |
| NOT-151 | Trimitere în notițe din alte programe (din navigator, din e-mail) | cere legături în alte programe; local există deja tragerea e-mailului (NOT-125) |
| NOT-152 | Detaliile întâlnirii din calendarul online | cere un serviciu de calendar online |
| NOT-153 | Transcrierea înregistrărilor | cere recunoaștere de vorbire (AI) |
| NOT-154 | Dictare (voce → text) | cere recunoaștere de vorbire (AI) |
| NOT-155 | Traducerea notiței | cere un serviciu de traducere (AI) |
| NOT-156 | Asistent AI (rezumat, rescriere, întrebări) | cere un model AI |
| NOT-157 | Căutare în cuvintele rostite și scris de mână → ecuație | cere recunoaștere de vorbire și de scris de mână (AI) |
| NOT-158 | Memento după locație și „trimite în notițe” ca imprimantă | cer locația dispozitivului și un driver de tipărire al sistemului |

## Ținta pentru aplicația din OS
- **Treapta 1 trecută** = toate probele cu treapta 1 trec. Lista codurilor: NOT-001–004, NOT-008–009, NOT-015–017, NOT-021, NOT-026–027, NOT-039–040, NOT-051, NOT-085, NOT-093–094, NOT-129 (19 coduri).
- Scorul aplicației din OS se socotește la fel ca al suitei: (da + 0,5 × parțial) / total, separat pe treaptă.
- Ordinea care merită: întâi cititorul și scriitorul caietului (cu proba de nestricare pe `bogat.snotes` și refuzurile din `refuzat-*.snotes`), apoi lista + textul simplu + salvarea singură, apoi desenarea semnelor de formatare și bifarea, apoi căutarea fără diacritice.
- Capcană: bifarea și formatarea schimbă doar semnele din text; nu muta textul în alte câmpuri, altfel suita nu-l mai recunoaște.
- Capcană: câmpurile pe care nu le înțelegi (desene, scheme, notițe blocate, casete) se păstrează neatinse la scriere; suita le pierde pe cele necunoscute, aplicația din OS nu trebuie s-o facă.
- Pozele sunt deja desenate gata în caiet: un desen sau o schemă se poate arăta ca poză, fără să implementezi desenul de mână de la început.
- Atașamentele stau în dosarul vecin `Notițe-atașamente/`; dacă fișierul lipsește, arată numele, nu cădea.
- Mementourile cer ora locală corectă (inclusiv ora de vară) și repetarea „ultima zi a lunii” (§5.10 din format).
