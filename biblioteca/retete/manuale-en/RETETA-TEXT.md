# Rețeta „manuale EN, pasul al doilea”: textul din arhivele M1 / M2 (fără descărcare; arhivele sunt pe TUF din 24 dec, M-48)

Scrisă de sesiunea `biblioteca`, tura a treizeci și una, 27 dec 2026 (Î59 (3)). Fișa: `rafturi/manuale.md` §8 (M2).
În hub nu e niciun text: doar regulile, sumele, numărătorile. „Gata” e al centrului, după sumele de mai jos (punctul 8).

## M2 — *Lessons In Industrial Instrumentation* 2.32 (CC BY 4.0, Tony R. Kuphaldt, 2019)
```sh
B=<biblioteca-kronos>/manuale-en; cd $B; mkdir -p m2 && cd m2
tar xzf ../liii.tar.gz liii_2v32.latex                       # arhiva: SHA-256 1c8d163d…ad2c (manifestul M-48)
sha256sum liii_2v32.latex                                    # 2d02302a87e3eb85b995f44e081e1efbfc6f86e2ca57f3105d16bef2acc61d38
awk -f $H/biblioteca/retete/manuale-en/m2_taie.awk liii_2v32.latex > m2.latex   # awk: 6278fd44…9a27; stderr: „blocuri_citate 5, sectiuni_references 35, lstset 16, randuri_taiate 5567”
sha256sum m2.latex                                           # ff1c0c2bd5a64d2134d481cc0c4e0c5077d630a1a4abd4097cfb00bc9acc698d
(cd $H/biblioteca/unelte/latex_text && cargo test --release --offline)        # 27 de teste verzi (20 + 7)
$H/biblioteca/unelte/latex_text/target/release/latex_text --iesire raft --sursa manuale-en-m2 \
  --licenta "CC BY 4.0; Tony R. Kuphaldt, Lessons In Industrial Instrumentation, versiunea 2.32 (4 ian 2019); fara citatele altor autori" m2.latex
sha256sum raft/*
```
**Trebuie să iasă (MĂSURAT aici, 27 dec):** `raft/texte.jsonl` `8007d44b0769237cb1d1ca0f4087b6adf841c02fddcf6dca5ab3c9d69dba30db`,
`raft/numaratori.json` `8187998ab0b9214a6c180ef4237cc08923bca500c1fde88c004857a423d47edb` (un text, 618.971 de cuvinte).
Altă sumă → oprire și scris centrului. În hub vine doar `numaratori.json`. Timp: câteva secunde.
Atribuirea pe raft: „Tony R. Kuphaldt, *Lessons In Industrial Instrumentation*, v2.32, CC BY 4.0 (`ibiblio.org/kuphaldt/socratic/sinst/`)”.

## M1 — *Light and Matter* (Crowell)
Încă nu: vezi `rafturi/manuale.md` (data singurului commit din arhivă, 2023-01-25, și macro-urile lui Crowell).
