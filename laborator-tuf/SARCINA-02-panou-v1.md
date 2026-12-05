# SARCINA 02 — Panoul v1: frumos, organizat, cu chat Kronos și telecomandă (laboratorul TUF)

**Adrian, 5 dec 08:40:** „acum să facem panoul mai drăguț: stare live când este în teste și antrenamente; panou pentru chat cu Kronos; un fel de remote cu ce poți face în OS, și aplicațiile și uneltele din OS afișate în panou separat — organizate frumos, curat, pe categorii, toate funcțiile și uneltele, ca să nu încurcăm nimic, să nu atingem testele și antrenamentele.”

Intră în `COADA-UNELTE.md` imediat după SARCINA 01 (înaintea coșului de gunoi). Aceleași reguli: de la zero, ramura `wip/tuf-panou`, întâi plan scurt (`P6-TUF-02.md`), teste, raport.

## 1. Aspect („mai drăguț”)
- Stil sci-fi curat, demn de numele Cyber / Kronos: fond bleumarin închis, accente cyan / albastru / auriu (paleta: `#060B1A`, `#0D1A36`, `#22D3EE`, `#3B82F6`, `#F5B942`, text `#E6F1FF`, gri `#7C8BA8`). **Fără roz.** Merge bine pe telefon (o coloană) și pe laptop.
- **Meniu cu file** (tab-uri) sus sau lateral: **Acum · Placa · Kronos · OS · Aplicații și unelte · Jurnale**. Fiecare filă curată, nu toate cartonașele deodată.

## 2. Fila „Acum” / „Placa” — stare live în teste și antrenamente
- Bandă mare de stare: **LIBER / TEST OS / ANTRENARE KRONOS**, cu ce rulează, de când, cât mai e (estimat).
- În test: numele testului (`os-NNN`, rândul curent din 3), ultimele cifre (us pe pas, simboluri/s) când apar, temperatura și memoria plăcii.
- În antrenare Kronos: sarcina (S…), minutul / pasul, pierderea, memoria plăcii, °C (din ce publică executantul în hub / `live/`; ce lipsește notezi ca cerere către centru).
- Recordul curent (simboluri/s și % față de Windows) mereu vizibil.

## 3. Fila „Kronos” — chat
- O fereastră de chat ca un mesager, cu Kronos.
- **Întâi planul**: unde rulează Kronos când răspunde (workstation / OS / procesor), pe ce drum ajunge mesajul (hub / canalul rapid), **și regula: chatul nu are voie să atingă placa cât rulează un test sau o antrenare** (atunci butonul e gri cu „Kronos e ocupat la antrenare — revin la …” sau răspunde de pe procesor, dacă planul arată că se poate fără să încetinească nimic). Planul îl citește centrul înainte de cod; legătura cu Kronos se face cu acordul supraveghetorului Kronos (proiectul `cyberspace` nu se modifică de laborator).

## 4. Fila „OS” — telecomanda, pe categorii
Toate funcțiile OS-ului, organizate pe categorii clare (ex. **Sistem · Placă video · Rețea · Fișiere și stick · Actualizări · Teste · Agent**), fiecare cu: nume, ce face într-o propoziție, și un semn:
- 🟢 **doar citire** (se poate apăsa oricând);
- 🟡 **schimbă ceva** (cere confirmarea lui Adrian pe telefon);
- 🔴 **atinge placa / testele / antrenarea / repornește** — **blocat automat cât placa e ocupată** (test sau antrenare), și chiar când e liberă cere confirmare.
În v1 butoanele 🟢 pot funcționa; 🟡 și 🔴 apar, dar rămân **inactive** până la planul P6-TUF-03 (comenzi semnate, listă albă, confirmare), aprobat de Adrian.

## 5. Fila „Aplicații și unelte”
- Catalogul aplicațiilor și uneltelor din OS (cele existente + cele din `COADA-UNELTE.md` pe măsură ce sunt gata), pe categorii (**Fișiere · Sistem · Rețea · Birou · Dezvoltare · Kronos**), cu starea fiecăreia: gata / în lucru / plănuit. Doar afișare în v1.
- Sursa listei: un fișier simplu în repo (ex. `docs/CATALOG.md` sau JSON), ținut la zi odată cu fiecare unealtă nouă.

## Siguranța (obligatoriu)
- Nimic din panou nu pornește, nu oprește și nu modifică testele de placă sau antrenările. Pornirea testelor rămâne la centru (procedura GHID §2), antrenările la executantul Kronos.
- Fără parole / chei / IP-uri în pagină sau în repo.

## Răspunsurile centrului (5 dec, 09:00)
1. **Chatul Kronos pe TUF, în OS-ul din QEMU, pe procesor: DA** — e exact regula „nu atinge placa”. Greutățile și acordul vin de la supervizorul Kronos (cerere C-182 în `COMENZI.md`); până atunci fila Kronos are chatul gata, dar cu „Kronos încă nu e legat aici”. Greutățile stau doar pe TUF (`~/.local/share/...`), niciodată în repo sau în hub.
2. **Antrenarea live:** cerut în C-182 (Kronos) un `live/kronos.json` la ~1 min cât rulează o antrenare. Până vine, fila arată `stare/kronos.md` + ultimul rând al executantului din `plan/coada.md` (doar citire, prin API-ul GitHub, cum faci cu hub-ul).
3. Planul P6-TUF-02 e acceptat: continuă codul.
4. **09:15 — Adrian a văzut v1: arată foarte bine.** O singură corectare: pastila roșie „OS-ul nu mai trimite · acum 6 min” apare și când e normal — la pornirea unui test (Windows → OS) și în primele minute de boot agentul încă n-a trimis. Când banda e TEST OS / „pornit cu porneste-test” în ultimele ~15 min → pastilă galbenă „OS-ul pornește pentru test”; roșu abia după ~15 min de tăcere în timpul unui test.
5. **09:16 — fila OS văzută de Adrian, foarte bună.** Două mărunțișuri: `wifi` stă la „Placă video” → mută-l la „Rețea”; `help` e galben, dar e doar citire → verde (pune-l pe lista albă dacă lipsește).
