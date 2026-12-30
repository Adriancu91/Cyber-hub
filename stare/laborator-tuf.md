# Stare: Laboratorul TUF (`laborator-tuf`)

Actualizat: 2026-12-30 05:57 (ora României) · de: Laborator TUF

## Acum
- **M-90 (05:55), ChatGPT v0.4** (extrage_adrian 0.4.0, 16 teste): **P1–P8 trec**; aceleași 245 luate / 9.087 cuv. (sume = M-89); P_CHEIE pe tipar: TOKEN 113 (53 cu semne de lipit), DOAR_HEX 46 (20); `adrian-chatgpt-20261230/numaratori-v04.json`. Disc 70 G (bancul la mijlocul trecerii).
- **30 dec 02:13–02:15:** (a) **M-89 ChatGPT** (extrage_adrian 0.3.0): 4 conversații alese, **245 de mesaje luate (9.087 cuv.)**, validare 3, lăsate 366 / 614 (59,6 %); **P5 cade** (o transcriere a omului cu textul gol, câmpul e tot `text`) → oprit, ieșirea necitită pe TUF; `laborator-tuf/biblioteca/adrian-chatgpt-20261230/`. (b) **DGT-TM 0.3.1** (TM8c 21 / 47.341 exact; Rust = martorul): raftul **1.761 de acte, 4.472.103 cuv.** — cu 2.103 cuv. peste plaja bibliotecii; nu schimb nimic. Disc 108 G.
- **C-218, datele lui Adrian (30 dec):** (a) **prieteni-whatsapp** (M-87, 00:58): 8 primite, 2.171 cuv., 3.757 simb., învățare cc38d1c1… = centrul; în plus `CITESTE.txt` oprit (NUME: foaia de însoțire, nu conversație). (b) **export ChatGPT** (M-88, 01:01): arhiva rămâne neatinsă în Descărcări (653.075.021 o.); desfăcute DEOPARTE doar `conversations-000/001.json` (30,4 MB) în `deoparte/export-chatgpt/`; pozele, sunetele și atașările nu sunt desfăcute. Structura: **161 de conversații, 3.739 de mesaje `user`, 8.495 `assistant`**, forma arbore (`mapping` → nod → `message.author.role`, `content.parts`); `laborator-tuf/biblioteca/export-chatgpt-20261230/STRUCTURA.txt`. **Aștept confirmarea bibliotecii** înainte de extragere.
- **M-85 / M-86 (29 dec 22:25–22:40, doar citiri):** (1) **curia `robots.txt`** (985 o., ee0bbe1e…): oprește 6 `docid` (156383, 163005, 163787, 165111, 165441, 171241) și cauzele **F-50/14, F-51/14**; un singur CELEX: **62014FJ0050** (F-50/14, din 2014: nu e în 2007–2012; niciunul din aceste numere nu apare în CURIA v1/v2). → bibliotecii, pentru `oprite.txt`. (2) **DGT-Acquis × tiparele noi TM8 0.3.0** (`ue/docs.jsonl`, 15.436 acte, 22.340.464 cuv.): **6 acte, 3.566 cuv. (0,016 %)** — „născut la” 5 (2.012 cuv.), „alias” cu „măsuri restrictive” în titlu 1 (1.554); anii 2007 ×2, 2008 ×3, 2011 ×1. dgt_tm 0.3.1: aștept să-l urce biblioteca. (3) **cdep:** `robots.txt` oprește doar `/declaratii/`; nicio pagină de condiții de folosire sau licență găsită (acasă și harta site-ului, 4 cereri); doar subsolul „Copyright © Camera Deputaților” și o pagină RGPD. (4) **data.europarl (calea A′, „da”-ul lui Adrian 21:45):** `robots.txt` → **HTTP 503, „închis de sărbători, din nou de la 4 ianuarie 2027”**; nimic citit, nimic adus, nu ocolesc; reiau citirea după 4 ian.
- **Date aduse 28 dec (M-78/M-80/M-82; sumele în `laborator-tuf/biblioteca/`):** GPT-Neo RO 125M deoparte (597 MB, `pytorch_model.bin` a8536943…734e); Europarl RO 9,57 mil. cuv. (= rețeta); DGT-TM 2012 v2 4,90 mil. cuv. (`tm2` 24b664fd…e9a7); discuții RO v2 2,42 mil. cuv.; ELTeC-rom deoparte (418e9a9e, 100 de fișiere); adrian-carti 20 primite.
- **CURIA 2007–2012 adusă** (29 dec 04:35): 2.599 / 2.640, 41 × 404; v2 (09:03): 1.520 păstrate, 11,80 mil. cuv., deoparte. **ELRC-SHARE: neadus (certificat expirat)**. **ccr.ro:** robots.txt oprește doar /wp-admin/; nicio pagină de condiții găsită.
- **Disc: 76G liberi la 18:33** (din 937 G; coboară sub 10 % la fiecare trecere a bancului, vezi posta/centru.md 18:36). Scurgeri R4 × rafturile noi (M-83): 0 itemi atinși. **C-217 (B) cântarul:** D1 trece, niciun raft adevărat bănuit (`laborator-tuf/biblioteca/cantar-rafturi-20261229/`). **Sursa A (M-84):** harta rulată 12:48 — 0 / 10 zile, toate HTTP 403 (CloudFront); `laborator-tuf/masurare-a/HARTA_A.json`.
- **Bancul (Adrian 12:38 „da”, nota centrului 12:39, M-34):** putere plină („performance”), 8 locuri, laptopul pe masa de răcire. Paza v3 pe baterie (`paza-banc.py`): 80 % = ALARMĂ, 50 % = „putere mică” singur + ALARMĂ, priza lipsă > 60 s = ALARMĂ; nu mai oprește nimic. Citiri pe oră la :43 (`citiri-zi.py`, cu „zile până la 80 %”). Frâna de urgență la 98 °C.
- **Biblioteca lui Kronos (C-212, nota 15:26):** dosarul `biblioteca-kronos` pe TUF, în afara hub-ului, limita 100 GB; nimic adus până la o rețetă verificată de centru.
- **Bucla #97** sare acum ramurile `wip/*` unite în `main` sau neatinse de 2 zile (`ci/alege-ramura.sh`): pe 20 dec pierdea câte 2 h 20 min pe ramuri vechi de e-mail.
- **Telecomanda MERGE pe TUF** (16 dec 11:29): Funnel PORNIT, un singur port (al OS-ului); pagina de telefon doar în tailnet.
  Oprire: `sudo tailscale funnel --https=443 off` (README releu).
- **C-208 (Dispecerul etapa 2) PORNITĂ 23 dec 05:07** (releul repornit cu „da”-ul lui Adrian; `/dispecer-comenzi` 200 / 401). Lui Adrian (05:03): starea hub-ului + cererea de repornire; el: „Da”. Gata în cod 22 dec 23:35 (`laborator-tuf/dispecer/README.md`, „Etapa 2”): poșta în hub (`posta/<sesiune>.md`, `grup`, `centru` pentru răspunsuri), scrisă de `posta.py` din clona lui, întâi în hub, apoi livrată;
  conectorul separat `/dispecer-comenzi` (`trimite`, `trezeste`, `posta`), cu token propriu; la citire: `ce-e-nou`, `cauta`, `fisier`, `sanatate`, `verdict`, fișele `centru`, `adrian`, `invatare`, `siguranta`. Toate pazele §10 probate: `proba-dispecer2` **30 / 30**.
  **Curierul = sesiunea Laborator TUF** (un program nu poate trezi o sesiune: Claude Code de pe TUF nu e logat în afara aplicației). De pe TUF se trezește doar executantul Kronos; sesiunile din cloud (OS, Kronos supraveghetor, Cyber-GPU, Navigator) nu se văd: își citesc poșta la pornire.
- **C-207 etapa 1 pornită (22 dec 19:46):** `stare.py` + unealta `/dispecer` + pagina lui Adrian în tailnet; conectorul centrului legat (Adrian, 22:47). Etapa 0: TUF → Kronos (workstation) trezit și răspuns în < 1 min.

## Urmează (ordinea C-203, apoi coada C-198)
1. **C-202 MERGE (22 dec 12:04):** OS-ul lui Adrian legat la releul de pe TUF prin `/os/<semn>`; conectorul claude.ai legat (OAuth, token, `tools/list`, 6 unelte).
   Reparat pe drum: pagina de acord oprea întoarcerea la claude.ai (`form-action`), `f86a9ea36`. Următorul: o unealtă folosită din claude.ai, urmărită în jurnal.
2. Candidatul `02b8f7a` (1.9): `cand-787a` publicat (11 / 11). `e0221df` (20 dec) nepublicat (HTTP 401), înlocuit de `os-786`.
3. Candidații fiecărei `CERERE DE PROBĂ` sub 1 h; bancul `banc-actualizare.sh` la fiecare versiune nouă (stick, SATA, NVMe, `--kingston`).
4. 3.1 de pe SSD: cheile sunt pe SSD de la P6-555; proba cozii de pe disc, dacă centrul o cere.
5. Coada de acum (`COADA-UNELTE.md`, 23 dec 17:00): L1 documente și foi fără pierderi (p. 1 gata, p. 2 foile), apoi L2 PDF, L3 rețeaua navigatorului, L4 .pptx, L5 (25 dec), L6.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF (`cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla #97); `std` complet (pașii 1–6); modulele K.G.B. de documente în OS (foi cu formule, `.docx`, PDF cu ștampile și formulare); vederea `.pptx`; e-mailul (IMAP + SMTP cu TLS); releul telecomenzii pornit pe TUF (Funnel) și pagina de telefon din tailnet.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:**
  - C-202: răspuns primit (P6-575): puntea se leagă singură după o cădere, nu după repornire; căderea de la 12:14 = OS repornit/oprit/fără rețea.
  - **C-205 / C-203 p. 3: cheia publică de semnare** pe `wip/tuf-cheie-publica` (`7fee3c4`, doar `boot/initrd/etc/cheie-actualizari.pub`, punct P-256 verificat); secretul `CHEIE_SEMNARE_ACTUALIZARI` e în GitHub. Uniți-o în `main`.
  - C-202: P6-563 verificat în proba împreună (21 dec 04:05, `8cab6ee`): clientul 2025-11-25 cu `Mcp-Method` e primit. Nimic altceva de cerut.
- **Centrul / Adrian (întrebare):** parola de control apare doar pe ecranul OS-ului (ascuns cât e afișată): de departe, fără om lângă workstation, doar privești. E bine așa?

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware). Cheia de semnare: **făcută** (22 dec ~10:10); pentru proba e-mailului pe un cont adevărat, o parolă de aplicație pusă de el pe stick.
- Aștept Adrian: un „da” nou pentru simulările pe placa video (PASUL-1b stă). După o repornire NU pornesc singure: paza bancului (`paza-banc.py`), citirile pe oră (`citiri-zi.py`) și curierul (`posta.py paza`, Monitorul sesiunii). Trezirile programate țin doar cât sesiunea e deschisă.
- L4 gata: `diapozitive` și `diapozitive-editare` trec în QEMU (24 dec 07:18); ramura `wip/tuf-pptx-edit` așteaptă unirea de OS.