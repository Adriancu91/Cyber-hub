# C215 — fereastra de chat cu Kronos: reparațiile mici (C215-1, -2, -3, -4)

**Față de:** OS `main` `c8d2cb75`, un singur fișier: `user/src/bin/kronos.rs`. `git apply --check` trece; `cargo build --release --bin kronos` în `user/` trece fără avertismente (nightly, ținta proprie). Constatările întregi: `../../CHAT-KRONOS.md`.

**Ce schimbă:**
- **C215-1** (pierdere de date): `answer_one` și `--intreaba` **adaugă** schimbul nou la capătul istoricului (`append`: `stat`/`create`, `open`, `seek` la sfârșit, `write`, `sync`) în loc să șteargă fișierul și să-l scrie întreg. Închide și C215-1b (citire căzută → istoric rescris doar cu schimbul nou) și C215-1c (octeți ne-UTF-8 rescriși ca `U+FFFD`). Rândul `istoric salvat in … (N schimburi; M folosite acum)` are aceleași cifre (N = schimburile citite + 1).
- **C215-2**: cea mai nouă bulă, mai înaltă decât fereastra, se desenează cu ultimele 14 rânduri (înainte: fereastra goală).
- **C215-3**: `ask_prompt` caută de la cel mai nou schimb înapoi: același prompt, codări cât schimburi încap (+1), nu cât tot istoricul.
- **C215-4**: răspunsul tăiat în mijlocul unei litere nu se mai termină în `U+FFFD`.

**Ce NU schimbă:** formatul istoricului, promptul, alegerea simbolurilor, bugetul `--n`, butonul „Sterge conversatia”, mesajele, rezumatul (`save` rămâne pentru el). C215-5 … C215-10 nu sunt în diff.

**Proba pe procesor:** `t_chat.rs` (logica copiată, un disc în memorie care face să cadă o scriere / o deschidere; un tokenizer de probă): `rustc -O --edition 2021 t_chat.rs && ./t_chat` → `IESIRE.txt`. Pe codul de azi cazurile 1, 2, 3, 4 (979 de caractere), 6 pică; cu reparațiile trec; 5 dă același prompt cu 14 codări în loc de 288.

**Ce mai trebuie în QEMU (sesiunea OS):** `kronos-fereastra` și `kronos-kgr` verzi neschimbate (istoricul cu același conținut; aici se vede și că `seek` la capăt + `write` lungesc fișierul pe discul de test și pe `/etc`, ceea ce eu n-am putut rula); caz nou: două răspunsuri, discul umplut, al treilea răspuns → istoricul începe cu primele două; un istoric pus dinainte cu un răspuns de 1.000 de caractere → bula în captură.
