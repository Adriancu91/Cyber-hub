# Planul centrului — de la 15 dec 2026 seara (Ț1 → Ț6)

Scris de centru la cererea lui Adrian (15 dec 16:59). Completează `PLAN-OS.md`; ce scrie acolo rămâne valabil.
Verificarea: sesiunea centrului din chat, cu treziri din 2 în 2 ore (rutina separată e oprită, Adrian 16 dec 07:44), urmărește rândurile de mai jos și deblochează sesiunile.

## Unde suntem (15 dec 17:00)
- **Etapa 1 (Kronos în OS):** 1.1 ✓ · 1.2 ✓ (400 000 de pași, 12→13) · 1.3 ✓ (pachetul S181 + validările pe stick) · scurgerea ✓ (14 dec) · punctul păzit ✓ · lista liberă ✓ (`cand-708c`, mediana 0 noduri/pas) · C-200 oprirea de urgență ✓ toate 3 treptele · **1.4** de probat (lot 6 × adunare 4, 200 de pași) · **1.5** a căzut (memoria programului `kronos`; P6-481 la OS) · 1.6 / 1.7 după ele.
- **Viteza (Cyber-GPU):** martor 70,33 ms/pas = 43 675 simb/s (111,7 %); record oficial 46 016 = 117,6 %; vârf 48 069 = 122,9 % (F7, în validare). Pregătirea pasului crescuse la 12 ms (G1 NU pe `cand-708a`); verdictul pe `cand-708c` îl dă Cyber-GPU.
- **Tura 15 dec 18:55:** **A1 ✓ în cod** (P6-481, `9f9280c` = `cand-708d`, candidat bun pe TUF; test QEMU cu `.kgr` de 374 MiB; pe placă se probează la A4). **A3 dat:** H1, H2, G2, G3 DA, **G1 NU** (112,1 %, prag 105 %) → 1.7 încă NU; reparația `5cfb7fa` intră în candidatul pentru 1.6 (P6-482, în lucru). A2 (S195) în lucru la Kronos; copierea pe stick / `CYBERDATE` = „da” Adrian.
- **Etapa 2 (telecomanda):** D1 = A ✓ · 2.4 ecranul în antrenare = în cod, de probat · 2.5 ✓ în cod · releul TUF (2.3 c) = în lucru la laborator (modul local, ~16 dec 12:00) · pagina de telefon (2.6) după releu.
- **Etapa 3:** 3.2 reluarea după pană = în cod (`72f3a56`), de probat · 3.1 coada din hub = în cod, de închis de centru.
- **Etapa 4:** 4.1 Git ✓ · 4.6 hub din OS ✓ · 4.3 `std` pașii 1–3 ✓ în cod (laborator).
- **Linia N (Navigator):** test262 **99,9 %**; urmează viteza, fusurile orare; N3b după lista D2 (Adrian).

## Pașii, în ordine (cine · ce · când · cum știm că e gata)
| # | Cine | Ce | Când | Gata când |
|---|---|---|---|---|
| A1 | OS | P6-481: `kronos --note-kronos` nu mai cade (memoria programului) + model #513 recunoscut | 15–16 dec | CERERE DE PROBĂ nouă, test QEMU cu `.kgr` de 374 MiB |
| A2 | Kronos | S195 = pachetul de noapte pentru 1.7 (procesor, ~1 h) | 15–16 dec | sume pe stick, cmp centru |
| A3 | Cyber-GPU | verdictul G1 / H1 / H2 pe `cand-708c` + reprecizarea D1–D3 pentru 1.7 | 15–16 dec | rând în `stare/cyber-gpu.md` |
| A4 | centrul | **dimineața 16 dec (06:00–11:00):** o pornire cu 1.4 + 2.4 + 3.2, apoi 1.5 (dacă A1 e gata), apoi **1.6 K1 la 2 ore** (prag ≤ 1,3503, DECIZII 15 dec 11:09) | 16 dec | rândurile cu cifre în `placa/COADA.md` |
| A5 | centrul + Kronos | **1.7 K1 de noapte** în OS (prag ≤ 1,2818), cu `ore-max` și C-200 activ | prima noapte după 1.6 TRECE + A2 + A3 DA | verdictul K1 (1.8) scris de Kronos |
| A6 | laborator | releul TUF (local), apoi Funnel; pagina de telefon 2.6 | 16–19 dec | probă: telefonul vede ecranul OS-ului |
| A7 | OS | 2.3 telecomanda pornește singură și se leagă la releu | după A6 | probă QEMU + workstation |
| A8 | centrul + Adrian | 2.8: 30 de minute de control de pe telefon, din alt loc | după A7 | Adrian deschide o unealtă, vede antrenarea |
| A9 | OS + centrul | 3.1 coada din hub închisă, 3.2 reluarea probată, 3.3 rezerva Windows | după A5 | probe pe placă |
| A10 | toți | 3.4–3.10: ziua fără Windows (vizita lui Adrian: BIOS), apoi 7 zile la rând | după A8 + A9 | poarta 3.10 |
| A11 | laborator + OS | Etapa 4 (editor, construiește-și-testează din OS), apoi Etapa 5 (documente, imprimare) | în paralel, după 4.3 | probele din PLAN-OS |
| A12 | Navigator | viteza, fusurile orare; N3b după D2 | continuu | `stare/navigator.md` |

## Ce așteaptă de la Adrian (fără grabă)
- **D2 ✓ (15 dec 18:24):** 13 site-uri (DECIZII); N3b deblocat. Netflix: redarea cere DRM licențiat — doar navigarea.
- **D4:** modelul imprimantei · **D5 ✓:** ambele variante.
- La vizită: BIOS „pornește după pană de curent” și ordinea de pornire (3.4); priza comandată (opțional).

## Regulile turei de control (rutina centrului)
1. Placa: niciodată goală. Liberă + probă gata → o pornești; liberă fără probă → rezerva Kronos (C-196 / C-201 p.4).
2. Sesiunile: `in-lucru/*.md` „ocupat” de peste 3 ore = căzută → notă la comanda ei; „liber” cu „aștept centrul” → răspunzi la comanda ei în aceeași tură.
3. Ordinea: nimic din rândul A(n+1) nu ia placa înaintea lui A(n), afară de rezerva Kronos.
4. Lui Adrian: doar rezultate, întrebări sau o sesiune blocată pe care nu o poți debloca singur. Doar în română.
