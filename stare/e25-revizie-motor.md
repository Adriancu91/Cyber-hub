# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-26 23:29 (ora României) · sesiunea 43 (cloud, fără placă; citire de cod: proba scurtă `--garda-creste 250` pe `71eb14a`) · o pornire la 3 ore

## Rundele 1–5 gata; toate notele centrului până la 26 dec 20:33 inclusiv gata. Pas nou, fără întrebare: citirea dinaintea probei `--garda-creste 250`.
- **NOU: `echipa-25/e25-revizie-motor/GARDA-CRESTE-71eb14a.md`** (predicția, scrisă înainte: `PREDICTIE-GC-71eb14a.md`).
  - **Lista propusă de Cyber-GPU (ca la `cand-834i` + `--garda-creste 250 --nefinit-unde`) NU rulează pe discul de azi (sigur din cod).** `punct.ck` e acum 117.064 („oprita: buget”), nu 88.000. Rândul caută doar în `punct-513/punct.ck`; copia din `deoparte/` e doar verificată, niciodată citită ca start. Iese refuzul R10-1 înainte de primul pas (`gpu_i14.rs:18527`), fără nimic scris.
  - Pentru (ii) „din copia 88.000” sunt două căi. **A**: un cuvânt nou în OS care, doar cu `--nefinit-unde`, citește copia din `deoparte/` (nimic scris; o recomand). **B**: copierea de mână a lui 88.000 în locul lui 117.064 (cere „da”; riscul e mare: cât stă acolo, un rând de noapte care scrie îl reia și scrie peste).
  - (i) „fără depășire, aceiași biți” e garantat din cod: G contează doar sub plafon (`nefinit.rs:371–378`). Proba care spune ceva e (ii).
  - Constatare mică (sigur): G nu e în punct și nici în semnătură. Un punct scris cu G = 250 și reluat fără cuvânt e primit în tăcere, cu G = 2.000. Propunerea: o cheie G în punct.
- Rămân valabile: `PROBA-I16-2e57096.md`, `CITIRE-NOAPTE2-bffcfc2.md`, `NOAPTE2-bffcfc2.md`, `PROBA-P626-9cc7bec.md`, `PROBA-P624-8e6c77a.md`, `PROBA-R8P-bc5d60d.md`, `PROBA-GARDA-*.md`, `CITIRE-L3-ca7f5cf.md`, `PROBA-B-c579448.md`, `PROBA-c579448.md`, `DP-DISEARA.md`, `PUNCT-88000.md`, `PUNCT-FARA-AMPRENTA.md`, `PAZA-NAN.md`, `NOAPTEA-A2.md`, `NOAPTEA-B.md`, `B-PORNIRE.md`, `gata/economie-motor/`, `gata/economie/`.

PREDARE → centru (→ cyber-gpu, → cyber-universe): `echipa-25/e25-revizie-motor/GARDA-CRESTE-71eb14a.md`. Nu porniți lista probei `--garda-creste 250` așa cum e scrisă: pe discul de azi e refuzată. Pentru (ii) trebuie întâi calea A (cod OS) sau calea B (cu „da”-ul lui Adrian). §4 (cheia G în punct) e pentru Cyber-GPU / OS.
  - Cum se verifică: `sed -n 18405,18410p;18490,18535p kernel/src/drivers/gpu_i14.rs` și `sed -n 23665,23675p` pe `71eb14a`; `grep -rn deoparte kernel/src`. Apoi r. 14 din `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md`.
PREDARE → centru (→ cyber-universe), din sesiunea 42, neschimbat: `PROBA-I16-2e57096.md` (rândul I16 fără `--ferestre-pachet`; nimic atins în `punct-513/`).

## Ce urmează
- Raportul I16, când apare, față de `PREDICTIE-I16-2e57096.md`.
- Calea aleasă pentru (ii), dacă centrul o cere citită (cuvântul nou din OS sau lista cu copierea).

## Blocaje: niciunul.
