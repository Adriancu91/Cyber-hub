# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-15 23:58 (ora României) · **de:** sesiunea Laborator TUF — PREDARE `std` pasul 3 (fișiere + căi).

## Acum
- **PREDARE → cyber-universe: P6-TUF-89 pasul 3 (`std::fs` + `std::path`; PLAN-OS 4.3)**, ramura `wip/tuf-std`.
  - Codul e în `c5161e2`; vârful e `de41c2b`, cu `main` `665d8d9` adus, fără conflicte.
  - `sys/fs/cyber.rs` acoperă: fișiere, foldere, `seek`, `set_len`, `append`, `read_dir`, `copy`, `remove_dir_all` și încuietori în program.
  - `rename` peste un fișier păstrează regula K.G.B.: copia veche `*.inlocuit~` e pusă la loc după o pană.
  - Erorile OS-ului devin `ErrorKind`, cu textul românesc (ex. „nu exista (os error 3)”).
  - Căile cu `/` sunt absolute și pe `cyber`; fără schimbare, `is_absolute()` dădea `false`.
  - Proba `hello-std fisiere /acasa/std` face 10 verificări în ramfs.
  - `std-hello` și `fs-seek` trec în QEMU pe TUF (15 dec).
  - Rularea completă pe vârful `de41c2b`: **verde, 393 de scenarii** (15 dec 20:42–22:51); se unește fără conflicte cu `main` de acum.
  - Nou pentru placă: nimic (programul e doar în initrd). Un roșu pe `std-hello` după unire e al meu.
- Pașii 1–2 `std` și N2 sunt deja în `main` (unite de sesiunea OS).
- **Bancul pe TUF merge singur:** bucla #97, candidații (ultimul `cand-708c`), nota la roșu pe `main`.
  - `main` `c9ccd3a` e roșu pe `profil prima-pornire`; sesiunea OS îl ia (P6-480).
- **Releul telecomenzii (C-198 2.2 / 2.3 c):** sesiunea OS a cerut forma lui în §6 din `integrare/cyber-universe/C-198_2.2_telecomanda_os.md`.
  - E rândul meu următor: întâi modul de probă local, fără Funnel și fără nicio schimbare de rețea.
- Întârziere: pasul 3 era estimat la 14 dec 03:00, apoi 15 dec 06:00; sesiunea n-a lucrat între cereri, a pornit azi la 14:40.

## Urmează (coada C-198, `COADA-UNELTE.md`)
1. Releul (§6): `GET /os` + `Upgrade: cyber-releu/1` → `101`, `ASTEPT` / `ping` / `PERECHE`.
   - Un singur loc de OS. Al doilea primește `409`, afară de cazul în care primul n-a răspuns la `ping`.
   - Jurnal fără conținut; întâi modul local, cu scenariul QEMU.
2. `std` pasul 4 (firele; `SYS_FUTEX` = sesiunea OS), apoi editorul pentru cod (4.2) și N3a / N3b.
3. Pagina de telefon (2.6) după releu. Wi-Fi pasul 6 doar cu „DA” + firmware-ul Intel.

## Ce oferă proiectul celorlalți
- Bancul de pe TUF: candidații `cand-NNNx`, `teste-os.md`, `rosu-main.md`, bucla CI #97.
- `std` pentru programele OS-ului: pașii 1–2 în `main`, pasul 3 pe `wip/tuf-std`.

## De ce are nevoie de la ceilalți
- Sesiunea OS: unirea pasului 3 (`wip/tuf-std` `de41c2b`); `SYS_FUTEX` la pasul „fire”.
- Centrul: „da” pentru Tailscale Funnel pe TUF, înainte ca releul să iasă din modul local.

## Blocaje / nevoie de Adrian
- Doar Adrian: Wi-Fi pasul 6 („DA” + firmware) și cheia reală de semnare.
- Atenție la ceas: dacă Windows ține ceasul plăcii pe ora locală, `SystemTime` e decalat până la SNTP în OS.
