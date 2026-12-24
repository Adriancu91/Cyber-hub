# Predicția pentru legarea `construieste-r4` (scrisă 24 dec 2026, înaintea primei construiri a imaginii și a primei rulări, pornite la ~19:29)

- **Fișiere atinse:** în afara datelor de probă ~12: `user/construieste_r4/` și `user/pdf_text_r4/` (crate-urile, fără `src/bin/`; din
  `Cargo.toml` scos `[[bin]]` și `[profile.test]`), `user/src/bin/construieste-r4.rs` (nou), `user/Cargo.toml`, `user/src/programe.rs`, proba
  (trăsătura, `kernel/src/tests/construieste_r4.rs`, `main.rs`, `tests/mod.rs`, scenariul, `tools/after-construieste-r4.sh`, `asteptat.json`).
- **Ce cred că pică:** (1) timpul: `pdf_text_r4` + `rex` pe 28 de cazuri cu câte ~6 PDF-uri, în QEMU fără KVM, poate trece de `timeout`
  (am pus 1200 s; prezic ~3–6 min); (2) memoria: un `heap_mare` de 8 MiB ajunge pentru PDF-urile mici ale probei (prezic: da); (3) ecranul
  la cazurile bune (prezic: la fel, crate-ul e probat 520 / 520 pe sume); (4) cazul cu `--al-doilea propriu`: prezic că trece (aceleași grupuri).
- **Ținta (nu se schimbă după rulare):** toate cazurile = Python (sumele fișierelor, ecranul, codul de ieșire); un refuz nu scrie nimic (Python
  poate scrie câteva `text/` înainte: aici e mai strict, iar proba cere „nimic”); niciun `.part`; cadrele memoriei înapoi.
