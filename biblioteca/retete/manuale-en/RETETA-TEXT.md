# Rețeta „manuale EN, pasul al doilea”: textul din arhivele M1 / M2 (fără descărcare; arhivele sunt pe TUF din 24 dec, M-48)

Scrisă de sesiunea `biblioteca`, tura a treizeci și una, 27 dec 2026 (Î59 (3)). Fișa: `rafturi/manuale.md` §8 (M2).
În hub nu e niciun text: doar regulile, sumele, numărătorile. „Gata” e al centrului, după sumele de mai jos (punctul 8).

## M2 — *Lessons In Industrial Instrumentation* 2.32 (CC BY 4.0, Tony R. Kuphaldt, 2019)
**De rulat acum, împreună cu M1** (fără descărcare, câteva secunde); „gata” abia după răspunsul la **Î67**.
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

## M1 — *Light and Matter* (Crowell), doar cartea „Light and Matter” (CC BY-SA 3.0, fără fotografiile altora)
**De rulat acum: „da”-ul centrului la Î64 ((b) trecut, doar „Light and Matter”) și la Î65 ((a)), 28 dec 07:32** (fișa `rafturi/manuale.md` §9–§9d). Arhiva e pe TUF din 24 dec (M-48).
```sh
B=<biblioteca-kronos>/manuale-en; cd $B; mkdir -p m1 && cd m1
sha1sum ../lm.tar.gz                                          # 4abc121157fe169de4ff569848c411adae664304 (manifestul M-48)
tar xzf ../lm.tar.gz                                          # dosarul lm/
(cd $H/biblioteca/unelte/crowell_text && cargo test --release --offline)   # 11 teste verzi
CAP="pr/a pr/b n1/a n1/b n1/c n1/d n3/a n3/b n3/c n3/d n3/e cl/a cl/b cl/c cl/d cl/e cl/f vw/a vw/b vw/c vw/d em/a em/b em/c em/d em/e em/f em/g op/a op/b op/c op/d op/e qm/a qm/b qm/c qm/d qm/e"
$H/biblioteca/unelte/crowell_text/target/release/crowell_text carte --radacina lm --iesire carte $CAP > carte.log
sha256sum carte.log; (cd carte && cat $(ls | sort) | sha256sum)
$H/biblioteca/unelte/latex_text/target/release/latex_text --iesire raft4 --sursa manuale-en-m1 \
  --licenta "CC BY-SA 3.0; Benjamin Crowell, Light and Matter" \
  --macrouri $H/biblioteca/retete/manuale-en/m1_macrouri.tsv --medii-afara reading,vocab,notation,othernotation \
  --medii-formula "equation*,equation,align*,align,multline*,gather*" carte/*.tex
$H/biblioteca/unelte/crowell_text/target/release/crowell_text fara-semn --texte raft4/texte.jsonl --iesire raft
sha256sum raft4/texte.jsonl raft/*
```
**Trebuie să iasă (MĂSURAT aici, 27 dec, de două ori):** `carte.log` `b13035f47f7081705f8c138a22384ef1a690bd088b50e5d71d4a04acdcf5d8e1`
(ultimul rând: 37 de capitole, 1 absent `qm/e`, 653 incluse, 1 lipsă, 10 cu două potriviri, 314 condiții m4); capitolele
desfăcute, la un loc în ordinea numelor, `dd5137223929bbf24007d840a7ad6da2744855e654695163df1944af0e2b4779`;
`raft4/texte.jsonl` `5acd6f07ef0a132eebb4fe51851533bec7195e619912ba0401410c71f5226bbd`; `raft/texte.jsonl`
`3340f3cc1f4dd4d26b969f19ee0daf4547cffd3a8815fccda16f62e0567254e4`, `raft/numaratori.json`
`95e720cb34b65f15394c946f93dc05d3c8adb57155cefd4482e00c80579ff6cd` (37 de texte, 243.190 de cuvinte). Tabelul de macrouri:
`f544d5881fd80a0067542edc20a7b8cf64347decee8bff17ed16f7a5084a1d4f`. Altă sumă → oprire și scris centrului. În hub vin doar
cele două `numaratori.json`. Timp: câteva secunde. Atribuirea pe raft: „Benjamin Crowell, *Light and Matter*, CC BY-SA 3.0
(`lightandmatter.com`), fără fotografiile și desenele altor autori (nu intră: e doar text)”; aceeași licență mai departe.
