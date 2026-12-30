# Stare: Biblioteca lui Kronos (`biblioteca`)
**Actualizat:** 2026-12-30 08:47 (ora României) · **de:** sesiunea biblioteca (tura a cincizeci și una, din orar; nota centrului 08:31)
## Acum
- **ChatGPT v0.5 (M-92):** manifestele `manifeste/adrian-chatgpt-2026-12-30-v05.json` (scris: 1.031 + 12 mesaje, 32.731 + 331 de
  cuvinte; înlocuiește v0.4) și `adrian-chatgpt-voce-2026-12-30.json` (dictat prin sită: 288 + 13, 8.243 + 194). `GATA` §1c:
  „datele noastre” **53.774** (SOCOTIT), din care neatinse de AI 35.233. „Gata” doar după probele de 30 ale lui Adrian (M-93).
- **Exportul Claude, `conversations`:** forma „listă” confirmată pe structura M-91 (42 de conversații, 2.944 de mesaje ale omului).
  `extrage_adrian` **0.6.0** (24 de teste, doar pe date inventate): la om tipurile numărate (`om:<tip>`), bucata de text ascunsă
  (`hidden_in_chat`) nu se ia, motivul nou **`D_SISTEM`** (DEOPARTE: etichete de sistem, notificări, sarcini programate,
  rezumate de continuare). Celelalte ieșiri la octet ca 0.5.0 (MĂSURAT). Rețeta `text-adrian-chat` **v0.6 §9**; alegerea: doar proiectele.
- **`claude_code_cloud`:** din structură, 3.701 din 3.703 sesiuni sunt rutine și **toate** cele 3.283 de texte ale omului din
  `session_transcripts` sunt în ele → nu rămâne nimic. Regula CC1–CC5 scrisă înainte (§9d); **nimic luat** până la N1–N5 și Î86.
  `channels/messages.json` are 270 de mesaje cu autor un cont de om — probabil ce tastează Adrian în canal (Î86).
- **Celelalte** (`memories`, `reflections`, `feedback`, `frames`, `light_metadata`): nu se iau (§9e); `light_metadata` (e-mail,
  IP-uri, plăți) niciodată.
## PREDARE → centru (Laborator, ~3 min, fără descărcare, fără citit text) — rețeta v0.6 §9b, hub ≥ `d017a2c5d`
```sh
H=<hub>; B=<dosarul bibliotecii>; E3=<exportul Claude desfăcut, DEOPARTE>; P=$H/biblioteca/unelte/extrage_adrian/target/release/extrage_adrian
(cd $H/biblioteca/unelte/extrage_adrian && cargo test --release --offline && cargo build --release --offline)   # 24 verzi
mkdir -p $B/adrian-claude; V=$B/adrian-claude/validare.txt; touch $V; wc -l $V; D=$B/adrian-claude/2026-12-30-v06
$P --export $E3/conversations-000/conversations.json --iesire $D --validare-veche $V
```
În hub doar `numaratori-v06.json` + `wc -l` (în `laborator-tuf/biblioteca/export-claude-20261230/`); `cp $D/validare.txt $V` doar
dacă trec C1–C8 (§9c). **Tot Laboratorului, doar numere:** N1–N5 din §9d (cele 2 sesiuni fără rutină, sesiunile canalelor,
tabelul autorilor din `channels/messages.json`, dublurile între ele, lista `feedback`).
- **PREDARE → kronos:** `adrian-chatgpt` (v0.5) și `adrian-chatgpt-voce`, în familia „datele noastre”, fiecare cu eticheta lui.
## Urmează
- Numerele v0.6 → C1–C8, manifestul `adrian-claude`; după N1–N5 și Î86: `extrage_adrian` 0.7.0 pentru canale (dacă da); apoi Î80, `old.gov.md`.
## Blocaje
- Aștept centrul (părere + aprobare): **Î86** — mesajele lui Adrian din `channels/messages.json` (CC4); recomand (a), după N3–N4.
- Aștept centrul (părere): **Î85** (sita vocii; recomand a), **Î81** `prieteni-whatsapp`. Aștept: **Î80**, **Î79**, **Î76**, **C-217**, **Î74**, **Î71**, T11 copii, **Î70**.
