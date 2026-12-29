# Riscurile măsurătorii §9 (Kronos-ul nou față de GPT-Neo Romanian 125M) — `examene`, 28 dec 2026

1. **Scurgeri spre GPT-Neo nu se pot verifica pe text.** Corpusul lui (~40 GB: OSCAR, Opus, Wikipedia, literatură) nu e
   public. Singura pază e data (text de după 7 apr 2024 = un an după urcarea greutăților). Dacă autorii ar fi urcat mai
   târziu alte greutăți sub același nume, data s-ar muta: de aceea versiunea e fixată (`5b9beb89…`, aceeași ca în
   `compara_externe.py`) și sumele se verifică (`SUME_GPT_NEO_RO_125M.txt`). Istoria depozitului: toate commit-urile pe
   7 apr 2023, nimic după (MĂSURAT azi).
2. **Citatele vechi din texte noi.** O decizie a Curții citează legi; un discurs citează alte texte. Bucățile acelea pot fi
   văzute de unul sau de altul. Unealta de scurgeri scoate documentele cu potriviri **față de amestecul nostru**, dar nu
   poate face la fel față de corpusul lui GPT-Neo → paza e **în favoarea lui GPT-Neo** (Kronos nu câștigă din asta).
   Se scrie, informativ, câte documente au fost scoase așa.
3. **Fereastra.** La W = 512 amândouă au aceeași lungime de context; GPT-Neo are context 2.048, dar jumătate din straturile
   lui văd oricum doar 256 de simboluri înapoi (așa e construit). W = 1.024 la el = doar informativ. Simbolurile lor au
   mărimi diferite (GPT-Neo: ~6–7 octeți pe simbol în română cu virgulă, MĂSURAT pe două fraze), deci 512 simboluri înseamnă alt
   număr de octeți de context la fiecare — e partea cinstită a comparației „același număr de simboluri”, dar se scrie.
4. **ș / ț cu sedilă.** Tokenizerul lui GPT-Neo e mult mai scump pe sedilă (o frază: 31 de simboluri față de 18 cu virgulă).
   Principalul e pe virgulă (forma corectă azi), cu normalizarea aceeași pentru amândouă; varianta cu sedilă e doar
   informativă și **va arăta mai rău la amândouă** dacă tokenizerele lor au fost învățate pe virgulă. Octeții sunt aceiași
   în ambele forme (2 pe literă), deci numitorul nu se schimbă.
5. **Felul textului.** Un singur fel de scris (de ex. doar juridic) ar favoriza modelul care a văzut mai mult din el;
   GPT-Neo a văzut mult text juridic UE (Opus), Kronos are pe raft „drept UE 2004–2011” și „dezbateri UE 2007–2011”. De aceea
   propun A (vorbire) + B (decizii), cu notele pe fiecare doar informative.
6. **Mărimea diferită a celor două modele în ce au învățat:** GPT-Neo a învățat pe ~40 GB de română, Kronos pe mult mai puțin.
   Măsurătoarea arată unde stă Kronos, nu „cine e mai deștept”; verdictul §4 al lui Kronos nu depinde de ea.
7. **Determinism.** Pe procesor, cu alt număr de fire, ultimele zecimale ale biților se pot mișca (ordinea adunărilor).
   Comparația folosește aceleași fire la amândouă (`--fire 6`); intervalul (sămânța 20261228) e același la fiecare rulare.
   Probat aici: două rulări la fel → aceleași octeți în ieșire.
8. **Programul străin.** Greutățile sunt `pytorch_model.bin` (format „pickle”). `transformers` 5 cu torch 2.14 le încarcă în
   modul sigur (doar tensori); `trust_remote_code=False` și `HF_HUB_OFFLINE=1` sunt puse de unealtă. Rămâne de știut că
   `transformers` 5 încearcă, la încărcare, o verificare de „nuclee” pe internet — cu rețeaua oprită o sare (văzut în
   probele de azi: „Skipping publisher trust check … offline mode”).
9. **Site-uri.** `legislatie.just.ro` cere „ai-train=no” și oprește roboții de AI → nu-l propun fără centru. `ccr.ro` și
   `cdep.ro` nu-și dau `robots.txt` cloud-ului (ca `subiecte.edu.ro` la R4) → se citesc de pe TUF, nu se ocolesc.
10. **Date despre oameni.** Discursurile au vorbitori (persoane publice), deciziile pot numi părți. În document nu intră
    numele vorbitorului; în hub nu intră niciun text. Ce rămâne în textul deciziilor întreabă biblioteca centrul
    (regula ei, punctul 2).
11. **Licența modelului:** MIT în fișă (citită de bibliotecă și de mine azi); MIT cere păstrarea notei de licență lângă copie —
    copia din cache are `README.md`? Nu: `compara_externe.py` n-a adus `README.md`. Nota de licență se scrie în raportul
    măsurătorii (numele modelului, autorii, „MIT”).
12. **(29 dec) Stilul stenogramelor parlamentare, dacă intră C:** raftul `stenograme-ro` (1996–2018) l-ar face pe Kronos
    obișnuit cu stilul, pe GPT-Neo nu (corpusul lui n-are, din ce se știe, stenogramele Camerei). Diferența ar arăta „mai
    bun” fără să fie limba în general. Propun: dacă C intră, nota pe C se raportează separat (doar informativ), ca la A / B.
13. **(29 dec) Sursa A nu se vede din cloud.** Paginile răspund, dar conținutul nu ajunge; `robots.txt` necitit. Forma paginii
    (semnul limbii, vorbitorul, procedura) nu e cunoscută → `REGULA_A.json` rămâne nefixată până la harta de pe TUF;
    nimic nu se ghicește. Dacă pagina română nu arată limba ținută, condiția „în original” nu se poate dovedi → A iese, intră C.
14. **(29 dec) Intervențiile scurte.** Pragul de 1.000 de octeți (scris pe 28 dec) taie multe intervenții de un minut; rămân
    mai ales cele lungi (rapoarte, dezbateri), cu alt stil. Pragul nu se schimbă; numărătoarea `ro_scoase_sub_1000_octeti`
    din raport arată cât s-a tăiat.
15. **(29 dec) Nume în text.** Numele vorbitorului se scoate (regula `vorbitor`), dar în text rămân adresări („Doamnă
    președintă”, nume de colegi, persoane publice). Textul nu iese de pe TUF / workstation; în hub nu intră nimic din el.
16. **(29 dec, după hartă) Paravanul site-ului.** `europarl.europa.eu/doceo` dă 403 roboților (10 / 10 zile, M-84), deși
    `robots.txt` îngăduie. Nu se ocolește (alt nume de program, browser, copii din alte locuri = nu). O cale prin altă gazdă
    (portalul de date deschise, `DUPA_HARTA_A.md` §3) cere hotărârea centrului și „da”-ul lui Adrian pentru gazdă.
17. **(29 dec) Licența portalului.** CC BY 4.0 e scrisă pentru datele portalului; dacă acoperă și textul stenogramei nu
    știu. Până citește biblioteca, temeiul pentru text rămâne avizul juridic al Parlamentului (doar măsurare, sursa numită).
18. **(30 dec) Portalul PE e închis până pe 4 ian 2027** (503, M-86). Harta A′ se rulează cel mai devreme pe 4 ian; până
    atunci §9 n-are text de probă. Nu ține pe loc antrenarea din 5 ian: textul trebuie fixat doar înaintea primei rulări
    `bpo.py`. Nu se caută între timp altă gazdă sau o copie (`REGULA_A2.md` §2).
19. **(30 dec) `cdep.ro` fără condiții scrise** (doar „Copyright © Camera Deputaților”, M-85) → C nu intră, ca B. Se poate
    redeschide doar dacă biblioteca citește la sursă legea dreptului de autor (art. 9, textele oficiale) și spune că
    stenogramele intră acolo; eu nu hotărăsc asta.
20. **(30 dec) Traduceri în loc de original.** Portalul poate da toate intervențiile în română, traduse. Regula A′ cere ca
    limba ținută să se vadă dintr-un câmp al datelor (`REGULA_A2.md` §4.4), nu din text; altfel A′ cade.
