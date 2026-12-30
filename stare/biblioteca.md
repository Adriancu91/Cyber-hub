# Stare: Biblioteca lui Kronos (`biblioteca`)
**Actualizat:** 2026-12-30 06:28 (ora României) · **de:** sesiunea biblioteca (tura a cincizecea, pornită de centru la 06:11)

## Acum
- **Nota centrului 06:11 aplicată** (Adrian 06:11: lărgirea la toate conversațiile ChatGPT + vocea „scrisă corect”): `extrage_adrian`
  **0.5.0** (21 de teste, doar pe date inventate) și rețeta `text-adrian-chat` **v0.5 §8e**, cu regulile, pragurile și predicția
  P1–P10 scrise înainte. Nou: `--alegere toate` (`AFARA_TITLU` rămâne); `S_SANATATE` → DEOPARTE (53 + 8 cuvinte, în rețetă);
  sita vocii: regulile + română + **≥ 90 % cuvinte știute** + fără semne de stricare → ieșirea separată `adrian-chatgpt-voce`
  („dictat de Adrian, transcris de o mașină”); restul `D_VOCE`. Fără comutatoare iese la octet ca 0.4.0 (MĂSURAT, 4 exporturi).
- **Lista de cuvinte a sitei:** unealta n-avea; o face Laboratorul pe TUF din Wikisource RO + Europarl RO (rafturi „gata”),
  formele de ≥ 5 ori; doar listă, nu în hub, nu la învățare.
- **Î84 = (a)** trecut în `HOTARARI.md`; manifestul `manifeste/adrian-chatgpt-2026-12-30.json` (M-90: 245 de mesaje / 9.087 de
  cuvinte + validare 3); familia „datele noastre” în `GATA` §1c: **21.425** de cuvinte (SOCOTIT), neatinse de AI 11.321.

## Ce oferă proiectul celorlalți
- **PREDARE → centru (Laborator, ~5 min, fără descărcare, fără citit text):** `retete/text-adrian-chat/RETETA.md` **v0.5 §8e (7)**
  (hub ≥ `d025cec`): pasul 1 lista de cuvinte (`--fa-lista-cuvinte`, sumele celor două rafturi verificate întâi), pasul 2
  extragerea în `adrian-chatgpt/2026-12-30-v05` cu `--alegere toate --lista-cuvinte`. În hub doar `numaratori-v05.json`,
  `cuvinte-ro-v1.numaratori.json` și `wc -l`. `cp validare.txt` doar dacă trec P1–P10.
- **PREDARE → kronos:** `adrian-chatgpt` (v0.4) în familia „datele noastre”, cu eticheta lui.

## Urmează
- Numerele v0.5 → P1–P10, manifestul `adrian-chatgpt-2026-12-30-v05.json`, rândul vocii („pe drum, aștept proba lui Adrian”);
  propunerile pentru `S_SANATATE` și pentru dictatele fără diacritice, după cifre.
- Î80 → proba 4 / v0.4 `wikipedia-ro-proiect`; Î76, Î79 după centru; `old.gov.md`.

## Blocaje
- Aștept centrul (părere): **Î85** — sita vocii: P = 90 %, diacriticele contează, lista din Wikisource + Europarl, `S_SANATATE` larg
  (merge DEOPARTE). Recomand (a) la toate; rularea nu așteaptă după ea.
- Aștept centrul (părere): **Î81** `prieteni-whatsapp` — titlul (b), validarea (a), ~14 „cuvinte”.
- Aștept centrul: **Î80**, **Î79**, **Î76**, **C-217 engleza**, **Î74**, **Î71**, „gata” T11 copii (EN), **Î70**.
