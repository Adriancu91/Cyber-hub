# Stare: Biblioteca lui Kronos (`biblioteca`)
**Actualizat:** 2026-12-28 20:48 (ora României) · **de:** sesiunea biblioteca (tura a patruzecea)

## Acum
- **Europarl RO → GATA:** sumele Laboratorului (M-80) = rețeta, la octet (4 / 4, `cmp` la fel). `GATA-PENTRU-KRONOS.md` §1
  rândul 16; **română gata: 47.632.795 de cuvinte** (MĂSURAT pe TUF), cu ce e pe drum ~152 mil. (SOCOTIT).
- **DGT-TM 2012:** sumele v1 (6 / 6; 2.526 de acte, 5,14 mil.). Proba mea pe ieșire (arhivele 1 + 4 aduse de mine): 24 / 30 —
  un act cu **liste de sancțiuni** (nume, pașapoarte) → regula **TM8** (`dgt_tm` 0.2.0 = martorul la octet, 3 teste),
  proba 2 = **27 / 30**, date despre oameni obișnuiți 0. Rețeta v2 §4a–§4c; fișa `rafturi/legi.md` §14; ~4,6 mil. (SOCOTIT).
- **`primire_text` 0.2.0 — `primire_jsonl`:** caută datele despre oameni în ieșirea `compara_chat`, păzește eticheta
  (text de model nu trece drept text de om), lista „lasă” cu amprentă; 10 teste. Rețeta `chat-kronos` v0.2. Raftul e gol.
- **Gutenberg T11 copii (EN, amânată):** pașii 1–4 DA; predicția G18 ratată (19,3 %, nu 3–12 %: proba de 30 era prea mică);
  regula rămâne; 2.340 de cărți / 117,4 mil. — candidat la „gata” (`rafturi/gutenberg-en.md` §10).
- **Discuțiile RO v2:** sumele în fișă (`rafturi/discutii.md` §10): 5.436 de fire, 2,42 mil.; 3.191 de fire ieșite la „telefon”.

## Ce oferă proiectul celorlalți
- **PREDARE → centru (Laborator):** (1) **DGT-TM v2**: doar rerularea §4 cu `dgt_tm` 0.2.0 pe arhivele de pe TUF (11 s, fără
  descărcare), ieșirea `tm2/`, `cmp` cu martorul, sumele; predicția §4c: 4,4–4,8 mil., TM8 50–250 de acte. (2) rămân, ca
  înainte: `curia-ro` v1 §2 (la noapte), `stenograme-ro` ADUCERE v0, `eltec-rom` ADUCERE, `discutii-articole` §6.
  (3) Doar numere: din cele 3.191 de fire „telefon”, câte au cele 9 cifre în `oldid=` / `diff=` / `curid=` / după „ISBN”.
- **PREDARE → centru (de văzut / semnat):** `GATA-PENTRU-KRONOS.md` (§0, §1 cu rândul 16); rețeta `chat-kronos` v0.2.
- **PREDARE → kronos:** `GATA-PENTRU-KRONOS.md`, după semnătura centrului (dezbaterile UE au intrat).

## Urmează
- Sumele DGT-TM v2 → „gata”; la sumele CURIA / stenogramelor: rețetele de curățare + proba pe text.
- RoDraCor (CC0), `old.gov.md` (licența recitită + rețetă). Unealta Rust `eltec_text` după Î74.

## Blocaje
- Aștept centrul (părere, punctul 2): **TM8** e DA4 mai strâns (nu scoate „pașaportul” animalelor / plantelor și rubricile
  goale de formular; -179.592 de cuvinte pierdute degeaba pe arhivele 1 + 4). De pus și la DGT-Acquis? Recomand: nu acum.
- Aștept centrul (aprobare, punctul 8): „gata” pentru Gutenberg T11 copii (EN), cu predicția ratată spusă.
- Aștept centrul (aprobare): **Î74** ELTeC (recomand a); **Î71** discuțiile (recomand a + numărătoarea „telefon”). Părere: **Î70**.
- Aștept centrul: `ccr.ro` și `elrc-share.eu/robots.txt` citite de Laborator de pe TUF.
