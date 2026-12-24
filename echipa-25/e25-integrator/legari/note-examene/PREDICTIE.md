# Predicția pentru legarea `note-examene` (scrisă 24 dec 2026, înaintea primei construiri și a primei rulări, pornite la 19:07)

- **Fișiere atinse:** ~10 în afara datelor de probă: `user/note_examene/` (crate, 9 fișiere + README), `user/src/bin/note-examene.rs` (nou,
  ~350 de rânduri), `user/Cargo.toml`, `user/src/programe.rs`, `kernel/Cargo.toml` (trăsătura), `kernel/src/main.rs` + `tests/mod.rs` (un rând),
  `kernel/src/tests/note_examene.rs`, `tests/scenarios.txt`, `tools/after-note-examene.sh`, `tests/note-examene/asteptat.json`, `tests/disk/note-examene/`.
- **Ce cred că pică la prima rulare:** (1) contextul: crate-ul e din 23 dec (`d15dfb3c`), iar `noteaza.py` al contextului s-a schimbat pe 24 dec
  15:26 (fără `itemi_c2.jsonl` refuză; `--doar-c1`): partea asta o fac în program și cred că o să greșesc o dată calea din mesajul `lipsește …`
  (forma lui `str(Path)`); (2) refuzul de la `octeti` dat ca text / număr cu virgulă: mesajul Python arată valoarea așa cum e scrisă, crate-ul ca
  întreg — prezic că un asemenea caz NU iese la fel și îl las afară din cazurile probei (îl scriu ca deosebire); (3) nimic la cele trei examene
  cu `sort_keys` (crate-ul e probat 4 × 132).
- **Ținta (nu se schimbă după rulare):** toate cazurile probei = Python la octet (fișierul scris, ecranul, codul de ieșire); un refuz nu lasă
  fișier și nici `.part`; cadrele memoriei înapoi; `cargo check` al nucleului cu aceleași avertismente ca înainte de legare; toate legările de
  dinainte se aplică la fel.
