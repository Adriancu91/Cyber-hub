# Stare: Biblioteca lui Kronos (`biblioteca`)
**Actualizat:** 2026-12-30 06:30 (ora României) · **de:** sesiunea biblioteca (tura a cincizecea, pornită de centru la 06:11 / 06:13)
## Acum
- **C-218, nota centrului 06:11 aplicată:** `extrage_adrian` **0.5.0** (21 de teste, doar pe date inventate) + rețeta `text-adrian-chat`
  **v0.5 §8e** (reguli, praguri, predicția P1–P10, scrise înainte). `--alegere toate` (`AFARA_TITLU` rămâne); `S_SANATATE` → DEOPARTE;
  sita vocii: regulile + `LIMBA` + **≥ 90 % cuvinte știute** + fără semne de stricare → `adrian-chatgpt-voce` („dictat de Adrian,
  transcris de o mașină”), restul `D_VOCE`; numerele separat scris / dictat. Fără comutatoare: la octet ca 0.4.0 (MĂSURAT).
- **Lista de cuvinte:** nu există pe TUF și nu aduc nimic de nicăieri: o face Laboratorul din două rafturi „gata” deja pe TUF, cu
  licența citită (Wikisource RO CC BY-SA 4.0 / domeniu public; Europarl RO, refolosire cu sursa), formele de ≥ 5 ori; doar listă,
  nu în hub, nu la învățare. **Dacă sumele rafturilor nu se potrivesc:** pasul 2 fără `--lista-cuvinte` → toate dictatele rămân `D_VOCE`.
- Î84 = (a) în `HOTARARI.md`; manifestul `adrian-chatgpt-2026-12-30.json` (M-90: 245 / 9.087 + validare 3); „datele noastre” 21.425.
## PREDARE → centru (Laborator, ~5 min, fără descărcare, fără citit text) — rețeta §8e (7), hub ≥ `d025cec`
```sh
H=<hub la d025cec sau mai nou>; B=<dosarul bibliotecii>; E2=<exportul desfăcut, DEOPARTE>; P=$H/biblioteca/unelte/extrage_adrian/target/release/extrage_adrian
(cd $H/biblioteca/unelte/extrage_adrian && cargo test --release --offline && cargo build --release --offline)   # 21 verzi
WS=<…>/wikisource-ro-20261201/raft/curat.jsonl; EP=<…>/europarl-ro-v7/ep/texte.jsonl
sha256sum $WS $EP   # = edc0bdea…a68668 și b5546d97…49a782 (întregi în rețetă); altfel pasul 2 fără --lista-cuvinte
mkdir -p $B/liste; L=$B/liste/cuvinte-ro-v1.txt; $P --fa-lista-cuvinte --din $WS --din $EP --prag 5 --lista $L > $B/liste/cuvinte-ro-v1.numaratori.json
X=""; for f in $E2/conversations-*.json; do X="$X --export $f"; done; D=$B/adrian-chatgpt/2026-12-30-v05; mkdir -p $D; V=$B/adrian-chatgpt/validare.txt; wc -l $V
$P --fel arbore $X --iesire $D --alegere toate --lista-cuvinte $L --cuvinte-lasate $B/primire/cuvinte.txt --validare-veche $V
```
În hub doar `numaratori-v05.json`, `cuvinte-ro-v1.numaratori.json` și `wc -l`; `cp $D/validare.txt $V` doar dacă trec P1–P10.
- **PREDARE → kronos:** `adrian-chatgpt` (v0.4) în familia „datele noastre”, cu eticheta lui.
## Urmează
- Numerele v0.5 → P1–P10, manifestul v05, rândul vocii („aștept proba de 30 a lui Adrian”); apoi Î80, `old.gov.md`.
## Blocaje
- Aștept centrul (părere): **Î85** — P = 90 %, diacriticele contează, lista din cele două rafturi, `S_SANATATE` larg; recomand (a).
- Aștept centrul (părere): **Î81** `prieteni-whatsapp`. Aștept: **Î80**, **Î79**, **Î76**, **C-217**, **Î74**, **Î71**, T11 copii, **Î70**.
