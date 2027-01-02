# Testele OS-ului pe TUF (coada #97)

Scrise de `laborator-tuf/ci/ci-tuf.sh`: build + toate scenariile QEMU, pe vârful lui `main` și al ramurilor `wip/*`, cu prioritate mică. Cel mai nou rând e primul.

| Când | Ramura | Commit | Rezultat | Ce a picat | Durata |
|---|---|---|---|---|---|
| 02.01 18:02 | `main` [candidat] | `9ba5121` | **candidat bun** `cand-998b` (11 scenarii) | — | 38 min |
| 02.01 10:05 | `main` | `630df00` | **verde** (500 scenarii) | — | 4 h 27 min |
| 01.01 18:14 | `main` | `956127b` | **verde** (494 scenarii) | — | 15 h 50 min |
| 02.01 05:59 | `main` [candidat] | `62f547b` | **candidat bun** `cand-998a` (11 scenarii) | — | 38 min |
| 02.01 02:52 | `main` [candidat] | `1bab5c4` | **candidat bun** `cand-960j` (11 scenarii) | — | 38 min |
| 02.01 01:57 | `main` [candidat] | `9de7782` | **candidat bun** `cand-960i` (11 scenarii) | — | 37 min |
| 01.01 23:55 | `main` [candidat] | `bfe4843` | **candidat bun** `cand-960h` (11 scenarii) | — | 38 min |
| 01.01 20:53 | `main` [candidat] | `ba186c8` | **candidat bun** `cand-960g` (11 scenarii) | — | 39 min |
| 01.01 17:54 | `main` [candidat] | `51fc3c5` | **candidat bun** `cand-960f` (11 scenarii) | — | 41 min |
| 01.01 12:42 | `main` | `e7141dd` | **roșu** (488 trecute) | player navigator-public update  | 5 h 31 min |
| 01.01 15:42 | `main` [candidat] | `807e2da` | **candidat picat** (11 trecute) | CANDIDAT PICAT: 807e2da — verifica-rand (dupa 11 min 59 s) | 12 min |
| 01.01 12:58 | `main` [candidat] | `a938bad` | **candidat picat** (11 trecute) | CANDIDAT PICAT: a938bad — verifica-rand (dupa 10 min 50 s) | 10 min |
| 01.01 09:25 | `main` | `4553a97` | **verde** (491 scenarii) | — | 3 h 16 min |
| 01.01 11:49 | `main` [candidat] | `4fcdc9a` | **candidat bun** `cand-960e` (11 scenarii) | — | 44 min |
| 01.01 11:07 | `main` [candidat] | `3f136f0` | **candidat bun** `cand-960d` (11 scenarii) | — | 42 min |
| 01.01 09:09 | `main` [candidat] | `c4f908a` | **candidat bun** `cand-960c` (11 scenarii) | — | 39 min |
| 01.01 05:19 | `main` | `13bfbb7` | **roșu** (480 trecute) | kronos-gpu-argmax-top-d2 ghpush kronos-gpu-argmax-top32 kronos-gpu-ln32-singur antrenare-copiaza-pachet kronos-gpu-ram-vram pregateste-disc web  | 4 h 5 min |
| 01.01 08:31 | `main` [candidat] | `88e72e5` | **candidat bun** `cand-960b` (11 scenarii) | — | 38 min |
| 01.01 07:02 | `main` [candidat] | `c2050f7` | **candidat bun** `cand-960a` (11 scenarii) | — | 88 min |
| 31.12 16:39 | `main` | `370a3c1` | **roșu** (487 trecute) | kronos-fereastra  | 2 h 58 min |
| 31.12 13:40 | `main` | `72ee8c1` | **roșu** (487 trecute) | kronos-fereastra  | 2 h 59 min |
| 31.12 10:25 | `main` | `0b8b984` | **roșu** (487 trecute) | kronos-fereastra  | 3 h 14 min |
| 31.12 11:55 | `main` [candidat] | `f62e7ea` | **candidat bun** `cand-908n` (11 scenarii) | — | 38 min |
| 31.12 11:01 | `main` [candidat] | `a50ee5f` | **candidat bun** `cand-908m` (11 scenarii) | — | 42 min |
| 31.12 07:10 | `main` | `af93e68` | **roșu** (485 trecute) | kronos-fereastra  | 3 h 15 min |
| 31.12 09:05 | `main` [candidat] | `82ebfc8` | **candidat bun** `cand-908l` (11 scenarii) | — | 38 min |
| 31.12 08:03 | `main` [candidat] | `cc24ac5` | **candidat bun** `cand-908k` (11 scenarii) | — | 39 min |
| 31.12 04:10 | `main` | `2d0daf7` | **roșu** (485 trecute) | kronos-fereastra  | 2 h 59 min |
| 31.12 01:09 | `main` | `e1d0c6b` | **roșu** (485 trecute) | kronos-fereastra  | 3 h 0 min |
| 30.12 22:08 | `main` | `103cfa4` | **roșu** (485 trecute) | kronos-fereastra  | 3 h 1 min |
| 30.12 18:56 | `main` | `8c2fc59` | **roșu** (482 trecute) | navigator-public kronos-fereastra  | 3 h 12 min |
| 30.12 20:54 | `main` [candidat] | `08988c7` | **candidat bun** `cand-908j` (11 scenarii) | — | 40 min |
| 30.12 19:00 | `main` [candidat] | `c00fdea` | **candidat bun** `cand-908i` (11 scenarii) | — | 54 min |
| 30.12 15:46 | `main` | `34acfcb` | **roșu** (480 trecute) | kronos-fereastra  | 3 h 8 min |
| 30.12 17:54 | `main` [candidat] | `b03fd08` | **candidat bun** `cand-908h` (11 scenarii) | — | 44 min |
| 30.12 12:37 | `main` | `48e9b5b` | **roșu** (480 trecute) | kronos-fereastra  | 3 h 9 min |
| 30.12 13:02 | `main` [candidat] | `7cfb89d` | **candidat bun** `cand-908g` (11 scenarii) | — | 41 min |
| 30.12 09:36 | `main` | `4c7332f` | **roșu** (479 trecute) | sunet kronos-fereastra  | 3 h 0 min |
| 30.12 06:36 | `main` | `9798637` | **roșu** (480 trecute) | kronos-fereastra  | 2 h 59 min |
| 30.12 03:46 | `main` | `e08940e` | **roșu** (480 trecute) | kronos-fereastra  | 2 h 49 min |
| 30.12 03:49 | `main` [candidat] | `b976dc1` | **candidat bun** `cand-908f` (11 scenarii) | — | 41 min |
| 30.12 00:45 | `main` | `af1bf9f` | **roșu** (480 trecute) | kronos-fereastra  | 3 h 1 min |
| 29.12 21:42 | `main` | `b010337` | **roșu** (478 trecute) | urgenta telecomanda-cec3 kronos-fereastra  | 3 h 2 min |
| 29.12 23:04 | `main` [candidat] | `e4c4413` | **candidat bun** `cand-908e` (11 scenarii) | — | 40 min |
| 29.12 18:34 | `main` | `d972682` | **roșu** (480 trecute) | navigator-public  | 3 h 7 min |
| 29.12 19:08 | `main` [candidat] | `10e4396` | **candidat bun** `cand-908d` (11 scenarii) | — | 39 min |
| 29.12 15:35 | `main` | `0015492` | **verde** (481 scenarii) | — | 2 h 58 min |
| 29.12 16:29 | `main` [candidat] | `032deed` | **candidat bun** `cand-908c` (11 scenarii) | — | 39 min |
| 29.12 15:15 | `main` [candidat] | `1446555` | **candidat bun** `cand-908b` (11 scenarii) | — | 39 min |
| 29.12 12:21 | `main` | `318e92b` | **verde** (480 scenarii) | — | 3 h 13 min |
| 29.12 14:31 | `main` [candidat] | `0d3c0ef` | **candidat bun** `cand-908a` (11 scenarii) | — | 43 min |
| 29.12 09:02 | `main` | `881b6cc` | **roșu** (477 trecute) | telecomanda-cec3 telecomanda  | 3 h 19 min |
| 29.12 10:24 | `main` [candidat] | `579ea67` | **candidat bun** `cand-886f` (11 scenarii) | — | 38 min |
| 29.12 09:42 | `main` [candidat] | `05258bd` | **candidat bun** `cand-886e` (11 scenarii) | — | 41 min |
| 29.12 09:03 | `main` [candidat] | `951105d` | **candidat bun** `cand-886d` (11 scenarii) | — | 39 min |
| 29.12 05:02 | `main` | `62a6ed6` | **roșu** (477 trecute) | telecomanda https-real  | 2 h 57 min |
| 29.12 02:07 | `main` | `e0e85ea` | **verde** (479 scenarii) | — | 2 h 55 min |
| 29.12 03:58 | `main` [candidat] | `0a6c36f` | **candidat bun** `cand-886c` (11 scenarii) | — | 38 min |
| 29.12 01:55 | `main` [candidat] | `01e3b0b` | **candidat bun** `cand-886b` (11 scenarii) | — | 39 min |
| 28.12 23:09 | `main` | `76e9279` | **verde** (479 scenarii) | — | 2 h 58 min |
| 28.12 20:03 | `main` | `e34476c` | **verde** (478 scenarii) | — | 3 h 5 min |
| 28.12 22:30 | `main` [candidat] | `76e9279` | **candidat bun** `cand-886a` (11 scenarii) | — | 38 min |
| 28.12 17:08 | `main` | `d1adf89` | **verde** (478 scenarii) | — | 2 h 54 min |
| 28.12 17:49 | `main` [candidat] | `b5bc6f0` | **candidat bun** `cand-857r` (11 scenarii) | — | 38 min |
| 28.12 14:06 | `main` | `3582227` | **verde** (477 scenarii) | — | 3 h 2 min |
| 28.12 15:55 | `main` [candidat] | `73e5bd8` | **candidat bun** `cand-857q` (11 scenarii) | — | 38 min |
| 28.12 14:59 | `main` [candidat] | `7b13229` | **candidat bun** `cand-857p` (11 scenarii) | — | 38 min |
| 28.12 14:14 | `main` [candidat] | `d21e348` | **candidat bun** `cand-857o` (11 scenarii) | — | 39 min |
| 28.12 09:29 | `main` | `31519f4` | **verde** (477 scenarii) | — | 2 h 56 min |
| 28.12 09:14 | `main` [candidat] | `854e4dd` | **candidat bun** `cand-857n` (11 scenarii) | — | 38 min |
| 28.12 06:45 | `main` | `1a5ebc1` | **roșu** (475 trecute) | navigator-public telecomanda  | 2 h 44 min |
| 28.12 04:04 | `main` | `80eeaa5` | **verde** (477 scenarii) | — | 2 h 40 min |
| 28.12 01:08 | `main` | `f810333` | **verde** (477 scenarii) | — | 2 h 56 min |
| 28.12 02:47 | `main` [candidat] | `f3d94d4` | **candidat bun** `cand-857m` (11 scenarii) | — | 38 min |
| 28.12 00:46 | `main` [candidat] | `1bf21e7` | **candidat bun** `cand-857l` (11 scenarii) | — | 38 min |
| 27.12 21:56 | `main` | `e7fe607` | **verde** (477 scenarii) | — | 3 h 11 min |
| 27.12 22:56 | `main` [candidat] | `fe56b61` | **candidat bun** `cand-857k` (11 scenarii) | — | 38 min |
| 27.12 21:49 | `main` [candidat] | `bdca408` | **candidat bun** `cand-857j` (11 scenarii) | — | 37 min |
| 27.12 18:04 | `main` | `b0a0915` | **verde** (477 scenarii) | — | 2 h 42 min |
| 27.12 18:13 | `wip/P6-639` [candidat de mână, M-75] | `7ebab60` | **candidat bun** `cand-857i` (11 scenarii; publicat 18:51) | — | 38 min |
| 27.12 15:10 | `wip/P6-639` | `01fdd30` | **verde** (477 scenarii) | — | 2 h 53 min |
| 27.12 16:21 | `main` [candidat] | `2ea6c31` | **candidat bun** `cand-857h` (11 scenarii) | — | 52 min |
| 27.12 12:23 | `main` | `ecb937d` | **verde** (477 scenarii) | — | 2 h 47 min |
| 27.12 09:18 | `main` | `84701ee` | **roșu** (476 trecute) | hw-lista  | 3 h 4 min |
| 27.12 10:09 | `main` [candidat] | `a9819f2` | **candidat bun** `cand-857g` (11 scenarii) | — | 38 min |
| 27.12 06:20 | `wip/P6-636` | `b8022ef` | **verde** (477 scenarii) | — | 2 h 57 min |
| 27.12 06:50 | `main` [candidat] | `84701ee` | **candidat bun** `cand-857f` (11 scenarii) | — | 38 min |
| 27.12 03:46 | `main` | `18126e1` | **verde** (477 scenarii) | — | 2 h 34 min |
| 27.12 01:01 | `main` | `515b191` | **roșu** (477 trecute) | CANDIDAT PICAT: 515b191 — verifica-rand (dupa 165 min 10 s) | 2 h 45 min |
| 26.12 22:02 | `main` | `0c7b63f` | **roșu** (474 trecute) | raport-lung lucrare telecomanda  | 2 h 58 min |
| 27.12 00:42 | `main` [candidat] | `fab92af` | **candidat picat** (11 trecute) | CANDIDAT PICAT: fab92af — verifica-rand (dupa 9 min 54 s) | 9 min |
| 26.12 18:46 | `main` | `01d203a` | **verde** (477 scenarii) | — | 3 h 16 min |
| 26.12 21:51 | `main` [candidat] | `71eb14a` | **candidat picat** (11 trecute) | CANDIDAT PICAT: 71eb14a — verifica-rand (dupa 9 min 55 s) | 9 min |
| 26.12 20:15 | `main` [candidat] | `2e57096` | **candidat bun** `cand-857e` (11 scenarii) | — | 37 min |
| 26.12 15:57 | `main` | `bb085f7` | **verde** (477 scenarii) | — | 2 h 48 min |
| 26.12 16:56 | `main` [candidat] | `24d04f6` | **candidat bun** `cand-857d` (11 scenarii) | — | 37 min |
| 26.12 15:24 | `main` [candidat] | `8efde41` | **candidat bun** `cand-857c` (11 scenarii) | — | 38 min |
| 26.12 12:50 | `main` | `f27fa26` | **verde** (477 scenarii) | — | 3 h 6 min |
| 26.12 14:45 | `main` [candidat] | `b791036` | **candidat bun** `cand-857b` (11 scenarii) | — | 38 min |
| 26.12 13:13 | `main` [candidat] | `bffcfc2` | **candidat bun** `cand-857a` (11 scenarii) | — | 38 min |
| 26.12 12:35 | `main` [candidat] | `f27fa26` | **candidat bun** `cand-834n` (11 scenarii) | — | 38 min |
| 26.12 09:57 | `main` | `9cc7bec` | **verde** (477 scenarii) | — | 2 h 53 min |
| 26.12 09:51 | `main` [candidat] | `9cc7bec` | **candidat bun** `cand-834m` (11 scenarii) | — | 38 min |
| 26.12 06:29 | `main` | `8e6c77a` | **verde** (477 scenarii) | — | 2 h 46 min |
| 26.12 06:08 | `main` [candidat] | `8e6c77a` | **candidat bun** `cand-834l` (11 scenarii) | — | 38 min |
| 26.12 03:22 | `main` | `bc5d60d` | **verde** (477 scenarii) | — | 3 h 6 min |
| 26.12 04:31 | `main` [candidat] | `b044821` | **candidat bun** `cand-834k` (11 scenarii) | — | 37 min |
| 26.12 00:24 | `main` | `dec23d7` | **verde** (476 scenarii) | — | 2 h 58 min |
| 26.12 02:16 | `main` [candidat] | `bc5d60d` | **candidat bun** `cand-834j` (11 scenarii) | — | 39 min |
| 25.12 21:10 | `main` | `b945117` | **verde** (475 scenarii) | — | 3 h 13 min |
| 25.12 23:38 | `main` [candidat] | `dec23d7` | **candidat bun** `cand-834i` (11 scenarii) | — | 38 min |
| 25.12 22:17 | `main` [candidat] | `ca7f5cf` | **candidat bun** `cand-834h` (11 scenarii) | — | 39 min |
| 25.12 18:10 | `wip/P6-616` | `729d70c` | **roșu** (474 trecute) | telecomanda  | 2 h 59 min |
| 25.12 18:14 | `main` [candidat] | `0bdc50d` | **candidat bun** `cand-834g` (11 scenarii) | — | 42 min |
| 25.12 15:40 | `wip/tuf-nav-cauta` | `c2d127a` | **verde** (459 scenarii) | — | 2 h 29 min |
| 25.12 12:50 | `main` | `e96a8e5` | **verde** (475 scenarii) | — | 2 h 49 min |
| 25.12 12:36 | `main` [candidat] | `c579448` | **candidat bun** `cand-834f` (11 scenarii) | — | 40 min |
| 25.12 09:58 | `main` | `017a301` | **verde** (463 scenarii) | — | 2 h 52 min |
| 25.12 06:23 | `main` | `767590a` | **verde** (462 scenarii) | — | 3 h 35 min |
| 25.12 08:19 | `main` [candidat] | `3c7a01a` | **candidat bun** `cand-834e` (11 scenarii) | — | 37 min |
| 25.12 02:51 | `main` | `432463b` | **verde** (461 scenarii) | — | 3 h 31 min |
| 25.12 05:37 | `main` [candidat] | `8da513c` | **candidat bun** `cand-834d` (11 scenarii) | — | 37 min |
| 25.12 03:37 | `main` [candidat] | `3955688` | **candidat bun** `cand-834c` (11 scenarii) | — | 37 min |
| 25.12 00:09 | `main` | `49ad128` | **roșu** (461 trecute) | CANDIDAT PICAT: 49ad128 — verifica-rand (dupa 162 min 1 s) | 2 h 42 min |
| 24.12 21:29 | `main` | `b04649d` | **roșu** (461 trecute) | CANDIDAT PICAT: b04649d — verifica-rand (dupa 159 min 16 s) | 2 h 39 min |
| 24.12 18:37 | `main` | `be9219b` | **verde** (460 scenarii) | — | 2 h 52 min |
| 24.12 20:15 | `main` [candidat] | `638d03c` | **candidat picat** (11 trecute) | CANDIDAT PICAT: 638d03c — verifica-rand (dupa 10 min 58 s) | 10 min |
| 24.12 18:16 | `main` [candidat] | `be9219b` | **candidat bun** `cand-834b` (11 scenarii) | — | 47 min |
| 24.12 12:36 | `main` | `4022d32` | **verde** (459 scenarii) | — | 6 h 0 min |
| 24.12 15:44 | `main` [candidat] | `fa2e17d` | **candidat bun** `cand-834a` (11 scenarii) | — | 135 min |
| 24.12 15:44 | `main` [candidat] | `fa2e17d` | **candidat bun** `cand-834a` (11 scenarii) | — | 104 min (din care ~95 min blocat de pauza bancului, reparată) |
| 24.12 12:36 | `main` [candidat] | `ca2d946` | **candidat bun** `cand-801p` (11 scenarii) | — | 46 min |
| 24.12 09:23 | `main` [candidat] | `8890844` | **candidat bun** `cand-801o` (11 scenarii) | — | 51 min |
| 24.12 06:08 | `main` [candidat] | `1017dd3` | **candidat bun** `cand-801n` (11 scenarii) | — | 46 min |
| 24.12 01:44 | `main` | `3c98c06` | **roșu** (449 trecute) | antrenare-copiaza-pachet kronos-gpu-argmax-top-d2 navigator-public  | 4 h 46 min |
| 23.12 20:54 | `main` | `ca4b498` | **roșu** (433 trecute) — *13 din cele 15 sunt înghețate de mână, nu roșii adevărate (vezi `rosu-main.md`)* | kronos-gpu-antrenare-513-coada-pf kronos-gpu-antrenare-513-treapta-lansare kronos-gpu-antrenare-513-v9-nt-plin kronos-gpu-antrenare-513-bucati-fereastra kronos-gpu-antrenare-513-v9-plin kronos-gpu-antrenare-513-dw-lat kronos-gpu-antrenare-513-100k kronos-gpu gpu-viteza-1800 kronos-gpu-mm-tc128-v4 punte kronos-gpu-bariera kronos-gpu-strica kronos-gpu-argmax-top kronos-kgr  | 4 h 49 min |
| 24.12 01:06 | `main` [candidat] | `9cd2e26` | **candidat bun** `nepublicat` (11 scenarii) | — | 0 min |
| 24.12 00:05 | `main` [candidat] | `748dc1e` | **candidat picat** (10 trecute) | gpu-tur  | 24 min |
| 23.12 22:34 | `main` [candidat] | `3b0dce6` | **candidat bun** `cand-801l` (11 scenarii) | — | 50 min |
| 23.12 20:42 | `main` [candidat] | `36dee32` | **candidat picat** (10 trecute) | ghpush  | 17 min |
| 23.12 20:15 | `main` | `6a08c8b` | **oprit de mână, nu e roșu** (10 trecute, niciunul picat) | trecerea oprită la 20:54 pentru proba pe 8 locuri (M-15, Adrian 20:43) | 0 h 39 min |
| 23.12 17:09 | `main` | `eea0836` | **verde** (448 scenarii) | — | 3 h 5 min |
| 23.12 18:03 | `main` [candidat] | `d662d34` | **candidat bun** `cand-801j` (11 scenarii) | — | 22 min |
| 23.12 14:09 | `main` | `8dfbe6e` | **verde** (447 scenarii) | — | 3 h 0 min |
| 23.12 14:59 | `main` [candidat] | `45040ba` | **candidat bun** `cand-801i` (11 scenarii) | — | 22 min |
| 23.12 13:53 | `main` [candidat] | `8dfbe6e` | **candidat bun** `cand-801h` (11 scenarii) | — | 23 min |
| 23.12 11:23 | `main` | `aa7d5bf` | **roșu** (444 trecute) | auto-urgenta  | 2 h 44 min |
| 23.12 12:12 | `main` [candidat] | `3e52c64` | **candidat bun** `cand-801g` (11 scenarii) | — | 19 min |
| 23.12 11:29 | `main` [candidat] | `1389161` | **candidat bun** `cand-801f` (11 scenarii) | — | 20 min |
| 23.12 08:33 | `main` | `145666d` | **roșu** (444 trecute) | auto-urgenta  | 2 h 50 min |
| 23.12 05:37 | `main` | `5a945d7` | **roșu** (442 trecute) | raport-lung auto-urgenta  | 2 h 55 min |
| 23.12 06:59 | `main` [candidat] | `fdd9eee` | **candidat picat** (10 trecute) | ghpush  | 10 min |
| 23.12 02:50 | `main` | `7058a3e` | **roșu** (443 trecute) | auto-urgenta  | 2 h 47 min |
| 23.12 05:09 | `main` [candidat] | `758d743` | **candidat picat** (10 trecute) | update  | 14 min |
| 23.12 03:08 | `main` [candidat] | `06c57a5` | **candidat bun** `cand-801e` (11 scenarii) | — | 19 min |
| 22.12 23:52 | `main` | `f6640b7` | **verde** (444 scenarii) | — | 2 h 57 min |
| 23.12 01:24 | `main` [candidat] | `c5b28b0` | **candidat picat** (10 trecute) | update  | 16 min |
| 23.12 01:09 | `main` [candidat] | `0bd3ca7` | **candidat bun** `cand-801d` (11 scenarii) | — | 15 min |
| 22.12 21:10 | `main` | `8aa44d7` | **verde** (444 scenarii) | — | 2 h 42 min |
| 22.12 23:17 | `main` [candidat] | `104bc7a` | **candidat bun** `cand-801c` (11 scenarii) | — | 22 min |
| 22.12 21:06 | `main` [candidat] | `8aa44d7` | **candidat bun** `cand-801b` (11 scenarii) | — | 24 min |
| 22.12 18:25 | `main` | `e12476d` | **roșu** (441 trecute) | terminal2  | 2 h 44 min |
| 22.12 18:58 | `main` [candidat] | `b664d63` | **candidat bun** `cand-801a` (11 scenarii) | — | 20 min |
| 22.12 15:31 | `main` | `7e7f1b0` | **verde** (442 scenarii) | — | 2 h 53 min |
| 22.12 12:47 | `main` | `1674044` | **verde** (442 scenarii) | — | 2 h 43 min |
| 22.12 10:19 | `wip/tuf-cheie-publica` | `7fee3c4` | **roșu** (441 trecute) | ghpush  | 2 h 27 min |
| 22.12 00:54 | `main` | `b43014a` | **verde** (442 scenarii) | — | 2 h 34 min |
| 22.12 00:53 | `main` [candidat] | `8f474c0` | **candidat bun** `cand-795b` (11 scenarii) | — | 18 min |
| 21.12 14:45 | `wip/P6-570` | `0cbeba9` | **verde** (442 scenarii) | — | 2 h 27 min |
| 21.12 11:47 | `main` | `d7acc24` | **verde** (442 scenarii) | — | 2 h 37 min |
| 21.12 11:20 | `main` [candidat] | `35355c1` | **candidat bun** `cand-795a` (11 scenarii) | — | 32 min |
| 21.12 09:02 | `main` | `02b8f7a` | **verde** (442 scenarii) | — | 2 h 44 min |
| 21.12 10:55 | `main` [candidat] | `e54a1f3` | **candidat picat** (4 trecute) | gpu-tur kronos-gpu-antrenare-513-tablou kronos-gpu-antrenare-513-q8-csw-lns gpu-i14d kronos-gpu-antrenare-513-atentie-ds gpu-i9 gpu-i6  | 7 min |
| 21.12 09:00 | `main` [candidat] | `02b8f7a` | **candidat bun** `cand-787a` (11 scenarii) | — | 19 min |
| 21.12 02:59 | `main` | `8cab6ee` | **verde** (442 scenarii) | — | 2 h 32 min |
| 20.12 23:55 | `main` | `7be2071` | **verde** (442 scenarii) | — | 2 h 32 min |
| 20.12 21:37 | `wip/P6-536` | `1c631b6` | **verde** (427 scenarii) | — | 2 h 17 min |
| 20.12 17:45 | `wip/tuf-email-filtru` | `83720fd` | **verde** (429 scenarii) | — | 2 h 19 min |
| 20.12 15:24 | `wip/tuf-email-alese` | `49f16e7` | **verde** (430 scenarii) | — | 2 h 20 min |
| 20.12 12:53 | `main` | `1afddb7` | **verde** (441 scenarii) | — | 2 h 31 min |
| 20.12 10:23 | `main` | `c52747f` | **verde** (440 scenarii) | — | 2 h 29 min |
| 20.12 08:02 | `wip/tuf-email-fisiere` | `9ffc99c` | **verde** (432 scenarii) | — | 2 h 21 min |
| 20.12 05:33 | `main` | `5ab06b2` | **roșu** (439 trecute) | notite  | 2 h 29 min |
| 20.12 03:10 | `wip/tuf-email-deschide` | `c44507d` | **verde** (433 scenarii) | — | 2 h 22 min |
| 20.12 03:14 | `main` [candidat] | `e0221df` | **candidat picat** (11 trecute) | Try authenticating with:  gh auth login | 14 min |
| 20.12 00:46 | `wip/tuf-email-clic` | `bd9708f` | **verde** (435 scenarii) | — | 2 h 23 min |
| 19.12 22:21 | `wip/tuf-email-agrafa` | `c92ca4c` | **verde** (436 scenarii) | — | 2 h 24 min |
| 19.12 19:56 | `wip/tuf-banc-ssd` | `1874919` | **verde** (437 scenarii) | — | 2 h 24 min |
| 19.12 17:30 | `wip/tuf-banc-actualizare` | `595d84e` | **verde** (437 scenarii) | — | 2 h 26 min |
| 19.12 15:00 | `main` | `1c36672` | **verde** (440 scenarii) | — | 2 h 29 min |
| 19.12 12:30 | `wip/tuf-banc-kingston` | `bac8e34` | **verde** (440 scenarii) | — | 2 h 29 min |
| 19.12 12:55 | `main` [candidat] | `db50562` | **candidat picat** (11 trecute) | Try authenticating with:  gh auth login | 13 min |
| 19.12 09:59 | `main` | `db78f1b` | **verde** (440 scenarii) | — | 2 h 31 min |
| 19.12 07:28 | `main` | `bb32c48` | **verde** (440 scenarii) | — | 2 h 30 min |
| 19.12 09:00 | `main` [candidat] | `87ee832` | **candidat picat** (11 trecute) | Try authenticating with:  gh auth login | 15 min |
| 19.12 03:09 | `main` | `cfd4430` | **roșu** (436 trecute) | https-real  | 2 h 33 min |
| 19.12 05:12 | `main` [candidat] | `719f66f` | **candidat bun** `cand-766c` (11 scenarii; încărcarea picată cu HTTP 408, reluată de mână 06:40) | — | 26 min |
| 19.12 03:23 | `main` [candidat] | `37cf897` | **candidat bun** `cand-766b` (12 scenarii) | — | 19 min |
| 19.12 00:38 | `main` | `f9f0a1f` | **verde** (437 scenarii) | — | 2 h 31 min |
| 18.12 22:06 | `main` | `5ea9e6b` | **roșu** (436 trecute) | antrenare-copiaza-date  | 2 h 31 min |
| 18.12 23:09 | `main` [candidat] | `cc2afbf` | **candidat bun** `cand-766a` (11 scenarii) | — | 22 min |
| 18.12 19:36 | `main` | `bd40624` | **verde** (436 scenarii) | — | 2 h 30 min |
| 18.12 17:01 | `main` | `53d833b` | **roșu** (434 trecute) | email-deschide-capcane  | 2 h 34 min |
| 18.12 14:28 | `main` | `10b0655` | **verde** (433 scenarii) | — | 2 h 32 min |
| 18.12 11:32 | `main` | `0bf4fb6` | **verde** (431 scenarii) | — | 2 h 55 min |
| 18.12 08:57 | `main` | `b90eae1` | **verde** (428 scenarii) | — | 2 h 34 min |
| 18.12 08:51 | `main` [candidat] | `950c6d1` | **candidat bun** `cand-752b` (11 scenarii) | — | 17 min |
| 18.12 06:12 | `main` | `72e2c8d` | **verde** (426 scenarii) | — | 2 h 45 min |
| 18.12 06:09 | `main` [candidat] | `0a74f25` | **candidat bun** `cand-752a` (11 scenarii) | — | 26 min |
| 17.12 18:48 | `main` | `f72ae3c` | **verde** (421 scenarii) | — | 2 h 25 min |
| 17.12 11:57 | `main` | `118b762` | **verde** (419 scenarii) | — | 6 h 50 min |
| 17.12 09:45 | `main` [candidat] | `7edb295` | **candidat bun** `cand-739c` (11 scenarii) | — | 25 min |
| 17.12 07:02 | `main` | `f4e638d` | **roșu** (411 trecute) | raport-lung  | 2 h 12 min |
| 17.12 04:55 | `main` | `647178e` | **verde** (411 scenarii) | — | 2 h 7 min |
| 17.12 02:46 | `main` | `86e9a1c` | **verde** (410 scenarii) | — | 2 h 8 min |
| 17.12 00:39 | `main` | `0c99b25` | **verde** (406 scenarii) | — | 2 h 7 min |
| 17.12 01:33 | `main` [candidat] | `4712194` | **candidat bun** `cand-739b` (11 scenarii) | — | 16 min |
| 16.12 22:30 | `main` | `cc38aab` | **verde** (406 scenarii) | — | 2 h 8 min |
| 16.12 20:13 | `main` | `e598741` | **roșu** (402 trecute) | telecomanda-reporneste  | 2 h 16 min |
| 16.12 21:59 | `main` [candidat] | `fb965e5` | **candidat bun** `cand-739a` (13 scenarii) | — | 17 min |
| 16.12 21:34 | `main` [candidat] | `6934539` | **candidat bun** `cand-708g` (13 scenarii) | — | 19 min |
| 16.12 17:58 | `main` | `bbbfde1` | **roșu** (399 trecute) | inregistrare drepturi-setari  | 2 h 14 min |
| 16.12 15:50 | `main` | `78ce4f0` | **verde** (400 scenarii) | — | 2 h 7 min |
| 16.12 13:26 | `main` | `d94c6dc` | **verde** (398 scenarii) | — | 2 h 24 min |
| 16.12 13:56 | `main` [candidat] | `39bb476` | **candidat bun** `cand-708f` (13 scenarii) | — | 19 min |
| 16.12 13:09 | `main` [candidat] | `d94c6dc` | **candidat bun** `cand-708e` (12 scenarii) | — | 23 min |
| 16.12 11:07 | `main` | `e5249f0` | **verde** (395 scenarii) | — | 2 h 18 min |
| 16.12 08:41 | `main` | `af122d2` | **roșu** (393 trecute) | telecomanda  | 2 h 25 min |
| 16.12 07:09 | `wip/unire-tuf-9` | `d4737f7` | **roșu** (321 trecute) | log  | 1 h 32 min |
| 16.12 05:13 | `main` | `19c4a9f` | **verde** (394 scenarii) | — | 1 h 55 min |
| 16.12 03:13 | `main` | `e6cb071` | **verde** (394 scenarii) | — | 2 h 0 min |
| 16.12 01:05 | `main` | `34d500d` | **verde** (394 scenarii) | — | 2 h 7 min |
| 15.12 22:51 | `main` | `6990321` | **verde** (394 scenarii) | — | 2 h 14 min |
| 15.12 20:42 | `wip/tuf-std` | `de41c2b` | **verde** (393 scenarii) | — | 2 h 8 min |
| 15.12 21:02 | `main` [candidat] | `31cf17b` | **candidat bun** `cand-708a` (11 scenarii) | — | 16 min |
| 15.12 20:44 | `main` [candidat] | `2f74203` | **candidat bun** `cand-708a` (11 scenarii) | — | 17 min |
| 15.12 18:36 | `main` | `a6f0af4` | **verde** (394 scenarii) | — | 2 h 6 min |
| 15.12 16:26 | `main` | `dcd1a73` | **verde** (393 scenarii) | — | 2 h 9 min |
| 15.12 18:07 | `main` [candidat] | `9f9280c` | **candidat bun** `cand-708d` (11 scenarii) | — | 21 min |
| 15.12 14:22 | `main` | `665d8d9` | **verde** (393 scenarii) | — | 2 h 3 min |
| 15.12 12:03 | `main` | `c9ccd3a` | **roșu** (391 trecute) | profil prima-pornire  | 2 h 19 min |
| 15.12 10:22 | `wip/unire-tuf-11` | `30f32f8` | **roșu** (327 trecute) | log kronos-rezumat gpu-rec tco  | 1 h 41 min |
| 15.12 11:26 | `main` [candidat] | `c9ccd3a` | **candidat bun** `cand-708c` (11 scenarii) | — | 23 min |
| 15.12 10:29 | `main` [candidat] | `cbdeee5` | **candidat bun** `cand-708b` (11 scenarii) | — | 22 min |
| 15.12 08:46 | `wip/unire-tuf-10` | `1b94eb5` | **roșu** (323 trecute) | log kronos-rezumat  | 1 h 35 min |
| 15.12 06:44 | `main` | `ba68e16` | **verde** (393 scenarii) | — | 2 h 2 min |
| 15.12 04:40 | `main` | `ceda71a` | **verde** (393 scenarii) | — | 2 h 4 min |
| 15.12 02:35 | `main` | `8553aca` | **verde** (393 scenarii) | — | 2 h 4 min |
| 15.12 00:55 | `wip/unire-tuf-12` | `6cd0b2c` | **roșu** (332 trecute) | log kronos-rezumat  | 1 h 39 min |
| 14.12 22:49 | `main` | `695d0d4` | **roșu** (392 trecute) | kronos-gpu-antrenare-513-buget  | 2 h 5 min |
| 14.12 22:51 | `main` [candidat] | `a2cb3b9` | **candidat bun** `cand-708a` (11 scenarii) | — | 16 min |
| 14.12 20:43 | `main` | `6af7c73` | **verde** (391 scenarii) | — | 2 h 5 min |
| 14.12 18:35 | `main` | `966f792` | **roșu** (388 trecute) | raport  | 2 h 7 min |
| 14.12 19:01 | `main` [candidat] | `c7b20f3` | **candidat bun** `cand-691f` (11 scenarii) | — | 17 min |
| 14.12 16:38 | `main` | `8877d43` | **verde** (387 scenarii) | — | 1 h 57 min |
| 14.12 14:38 | `main` | `5258f94` | **roșu** (386 trecute) | fs-seek  | 1 h 59 min |
| 14.12 12:27 | `main` | `eea7511` | **verde** (387 scenarii) | — | 2 h 11 min |
| 14.12 12:23 | `main` [candidat] | `8cd624c` | **candidat bun** `cand-691c` (11 scenarii) | — | 20 min |
| 14.12 10:29 | `main` | `6a6fa7e` | **roșu** (386 trecute) | auto-panica  | 1 h 57 min |
| 14.12 08:27 | `main` | `f407266` | **verde** (385 scenarii) | — | 2 h 1 min |
| 14.12 09:20 | `main` [candidat] | `8a2f44f` | **candidat bun** `cand-691e` (11 scenarii) | — | 19 min |
| 14.12 09:00 | `main` [candidat] | `b1a724e` | **candidat bun** `cand-691d` (11 scenarii) | — | 19 min |
| 14.12 06:28 | `main` | `3a291ad` | **verde** (385 scenarii) | — | 1 h 58 min |
| 14.12 06:56 | `main` [candidat] | `920e19f` | **candidat bun** `cand-691c` (11 scenarii) | — | 17 min |
| 14.12 04:30 | `main` | `0481030` | **verde** (383 scenarii) | — | 1 h 58 min |
| 14.12 04:55 | `main` [candidat] | `72f3a56` | **candidat bun** `cand-691b` (11 scenarii) | — | 15 min |
| 14.12 02:32 | `main` | `8e0cadb` | **verde** (381 scenarii) | — | 1 h 58 min |
| 14.12 03:47 | `main` [candidat] | `870c317` | **candidat bun** `cand-691a` (11 scenarii) | — | 15 min |
| 14.12 00:49 | `wip/unire-tuf-13` | `44ec0e8` | **roșu** (332 trecute) | log kronos-rezumat  | 1 h 42 min |
| 13.12 22:53 | `main` | `f81988c` | **verde** (380 scenarii) | — | 1 h 55 min |
| 13.12 20:06 | `main` | `f2f6806` | **verde** (380 scenarii) | — | 2 h 47 min |
| 13.12 17:19 | `main` | `00a39df` | **roșu** (377 trecute) | gpu-rec editor2  | 2 h 35 min |
| 13.12 15:27 | `main` | `9898509` | **roșu** (378 trecute) | navigator  | 1 h 51 min |
| 13.12 16:56 | `main` [candidat] | `56684d8` | **candidat bun** `cand-673c` (11 scenarii) | — | 22 min |
| 13.12 13:30 | `main` | `2520652` | **verde** (379 scenarii) | — | 1 h 56 min |
| 13.12 11:34 | `wip/tuf-std` | `0d82b8f` | **verde** (377 scenarii) | — | 1 h 56 min |
| 13.12 11:50 | `main` [candidat] | `0253da9` | **candidat bun** `cand-673b` (11 scenarii) | — | 49 min |
| 13.12 09:37 | `main` | `08ecaaa` | **verde** (378 scenarii) | — | 1 h 56 min |
| 13.12 08:01 | `wip/P6-376` | `f36fbf0` | **roșu** (317 trecute) | log testtot  | 1 h 36 min |
| 13.12 08:43 | `main` [candidat] | `61c14bd` | **candidat bun** `cand-673a` (11 scenarii) — publicare reluată de laborator (prima a picat: GitHub HTTP 408 la încărcare); sumele și mărimile celor 14 fișiere verificate | — | 21 min (încărcarea) |
| 13.12 06:04 | `main` | `61c14bd` | **verde** (377 scenarii) | — | 1 h 56 min |
| 13.12 05:48 | `main` [candidat] | `61c14bd` | **candidat picat** (11 trecute) | publicarea cand-673a a picat | 16 min |
| 13.12 04:16 | `wip/unire-tuf-14` | `72a3bd9` | **roșu** (335 trecute) | kronos-rezumat usb-mouse  | 1 h 47 min |
| 13.12 02:43 | `wip/P6-378` | `f3eeda7` | **roșu** (337 trecute) | kronos-rezumat  | 1 h 33 min |
| 13.12 01:08 | `wip/P6-379` | `21d8ac6` | **roșu** (338 trecute) | kronos-rezumat  | 1 h 34 min |
| 12.12 23:34 | `wip/P6-380` | `741b651` | **roșu** (339 trecute) | kronos-rezumat  | 1 h 33 min |
| 12.12 21:59 | `wip/P6-384` | `c435922` | **roșu** (341 trecute) | kronos-rezumat  | 1 h 34 min |
| 12.12 20:01 | `main` | `adbde0c` | **verde** (377 scenarii) | — | 1 h 58 min |
| 12.12 18:26 | `wip/P6-386` | `1e2ffb7` | **roșu** (341 trecute) | kronos-rezumat usb-pick  | 1 h 35 min |
| 12.12 16:29 | `main` | `e27e2b3` | **roșu** (376 trecute) | copii  | 1 h 55 min |
| 12.12 14:24 | `main` | `428d059` | **verde** (378 scenarii) | — | 2 h 3 min |
| 12.12 12:48 | `wip/P6-386-p4` | `b493e5a` | **roșu** (342 trecute) | jurnal-panica  | 1 h 35 min |
| 12.12 11:11 | `wip/P6-391` | `8eb87dc` | **roșu** (345 trecute) | inregistrare  | 1 h 36 min |
| 12.12 09:13 | `main` | `ce28984` | **roșu** (376 trecute) | copii  | 1 h 58 min |
| 12.12 07:15 | `main` | `ff67ce4` | **verde** (376 scenarii) | — | 1 h 57 min |
| 12.12 05:16 | `main` | `218794b` | **roșu** (374 trecute) | copii  | 1 h 59 min |
| 12.12 03:38 | `wip/P6-392` | `eb7c3cb` | **verde** (346 scenarii) | — | 1 h 38 min |
| 12.12 03:48 | `main` [candidat] | `4b3a434` | **candidat bun** `cand-668b` (11 scenarii) | — | 16 min |
| 12.12 01:38 | `main` | `49b512c` | **verde** (375 scenarii) | — | 1 h 59 min |
| 11.12 23:35 | `main` | `159da08` | **verde** (375 scenarii) | — | 2 h 2 min |
| 12.12 01:14 | `main` [candidat] | `13d5de2` | **candidat bun** `cand-668a` (11 scenarii) | — | 16 min |
| 11.12 21:26 | `main` | `cb145cf` | **verde** (374 scenarii) | — | 2 h 9 min |
| 11.12 21:32 | `main` [candidat] | `cb145cf` | **candidat bun** `cand-665b` (11 scenarii) | — | 20 min |
| 11.12 17:33 | `main` | `2038f7a` | **roșu** (373 trecute) | inregistrare  | 1 h 56 min |
| 11.12 17:30 | `main` [candidat] | `d731519` | **candidat bun** `cand-665a` (11 scenarii) | — | 23 min |
| 11.12 15:54 | `wip/tuf-navigator-n1` | `a0ee3e8` | **verde** (346 scenarii) | — | 1 h 38 min |
| 11.12 14:03 | `main` | `c6edce8` | **roșu** (372 trecute) | ghpush  | 1 h 51 min |
| 11.12 12:13 | `wip/P6-393` | `eca8439` | **roșu** (346 trecute) | stres  | 1 h 49 min |
| 11.12 10:20 | `main` | `a729d7f` | **verde** (372 scenarii) | — | 1 h 52 min |
| 11.12 08:40 | `wip/tuf-wifi` | `8aeab27` | **verde** (349 scenarii) | — | 1 h 40 min |
| 11.12 07:01 | `wip/P6-394` | `3f8c459` | **roșu** (345 trecute) | inregistrare editor2 smp-start  | 1 h 38 min |
| 11.12 05:18 | `main` | `fee6581` | **roșu** (369 trecute) | sinc inregistrare  | 1 h 43 min |
| 11.12 03:30 | `main` | `774aff0` | **roșu** (369 trecute) | kronos-kgr kronos-kgr-1  | 1 h 47 min |
| 11.12 01:41 | `wip/tuf-std` | `8d376c1` | **verde** (369 scenarii) | — | 1 h 48 min |
| 10.12 23:52 | `main` | `3425c16` | **verde** (370 scenarii) | — | 1 h 48 min |
| 10.12 22:11 | `wip/P6-396` | `61b6b47` | **roșu** (347 trecute) | ghpush  | 1 h 40 min |
| 10.12 22:53 | `main` [candidat] | `739ba45` | **candidat bun** `cand-656b` (11 scenarii) | — | 15 min |
| 10.12 22:15 | `main` [candidat] | `b1cc36b` | **candidat bun** `cand-656a` (11 scenarii) | — | 20 min |
| 10.12 13:24 | `main` | `d13ee1f` | **roșu** (363 trecute) | stres inregistrare gpu-rec editor-fisiere drepturi-aplicatii  | 2 h 31 min |
| 10.12 11:42 | `wip/P6-398` | `e138cfd` | **roșu** (348 trecute) | inregistrare  | 1 h 42 min |
| 10.12 09:59 | `wip/P6-400` | `a18ce78` | **roșu** (347 trecute) | ghpush video  | 1 h 42 min |
| 10.12 08:09 | `main` | `03c5c41` | **verde** (367 scenarii) | — | 1 h 49 min |
| 10.12 06:19 | `wip/P6-399` | `13f524d` | **verde** (351 scenarii) | — | 1 h 50 min |
| 10.12 04:31 | `main` | `368c9e2` | **verde** (367 scenarii) | — | 1 h 47 min |
| 10.12 02:43 | `main` | `7202b59` | **roșu** (365 trecute) | editor  | 1 h 47 min |
| 10.12 00:54 | `main` | `f72ffff` | **verde** (366 scenarii) | — | 1 h 48 min |
| 09.12 23:06 | `main` | `87bd0d7` | **verde** (365 scenarii) | — | 1 h 48 min |
| 09.12 21:21 | `wip/P6-402` | `d2c8daa` | **verde** (351 scenarii) | — | 1 h 44 min |
| 09.12 19:33 | `wip/P6-403` | `ced3fff` | **verde** (353 scenarii) | — | 1 h 47 min |
| 09.12 17:46 | `wip/tuf-navigator-n2` | `03bf0b4` | **verde** (361 scenarii) | — | 1 h 47 min |
| 09.12 15:59 | `main` | `cef5fb6` | **roșu** (363 trecute) | raport  | 1 h 46 min |
| 09.12 14:12 | `main` | `ae4b728` | **roșu** (362 trecute) | inregistrare revenire  | 1 h 47 min |
| 09.12 12:26 | `main` | `0ffad1c` | **verde** (364 scenarii) | — | 1 h 46 min |
| 09.12 10:38 | `main` | `7a8c0b9` | **verde** (363 scenarii) | — | 1 h 47 min |
| 09.12 08:51 | `main` | `f5f6954` | **roșu** (360 trecute) | inregistrare  | 1 h 46 min |
| 09.12 07:03 | `main` | `84a857e` | **verde** (360 scenarii) | — | 1 h 48 min |
| 09.12 05:11 | `wip/tuf-navigator-n2` | `064e7e2` | **roșu** (357 trecute) | layout-boot-usb net  | 1 h 52 min |
| 09.12 03:32 | `main` | `13bfd81` | **roșu** (358 trecute) | antrenare-date-w2  | 1 h 38 min |
| 09.12 01:51 | `main` | `0d2fc76` | **verde** (359 scenarii) | — | 1 h 41 min |
| 09.12 00:01 | `main` | `25c54f1` | **roșu** (358 trecute) | inregistrare  | 1 h 49 min |
| 08.12 22:11 | `main` | `d3cd500` | **verde** (359 scenarii) | — | 1 h 50 min |
| 08.12 20:18 | `main` | `0e28eb3` | **verde** (359 scenarii) | — | 1 h 52 min |
| 08.12 18:21 | `main` | `fd8463d` | **roșu** (358 trecute) | captura  | 1 h 56 min |
| 08.12 16:29 | `wip/P6-405` | `3717db6` | **roșu** (354 trecute) | inregistrare usb-disk-hs  | 1 h 52 min |
| 08.12 16:28 | `wip/tuf-navigator-n2` | `55965b7` | **roșu** (0 trecute) | constructia stick-ului a picat (s1/build-*.log) | 0 h 1 min |
| 08.12 16:27 | `main` | `34d9cbe` | **roșu** (0 trecute) | constructia stick-ului a picat (s1/build-*.log) | 0 h 0 min |
| 08.12 14:37 | `wip/P6-406` | `af04985` | **verde** (357 scenarii) | — | 1 h 50 min |
| 08.12 12:44 | `wip/P6-408` | `1f742a0` | **roșu** (356 trecute) | keyboard-ro-usb  | 1 h 52 min |
| 08.12 11:09 | `wip/tuf-navigator-n2` | `c74f349` | **verde** (347 scenarii) | — | 1 h 35 min |
| 08.12 09:26 | `wip/tuf-navigator-n2` | `4f085f3` | **verde** (347 scenarii) | — | 1 h 43 min |
| 08.12 07:19 | `main` | `5cb6276` | **verde** (357 scenarii) | — | 2 h 6 min |
| 08.12 05:13 | `main` | `521016a` | **verde** (357 scenarii) | — | 2 h 6 min |
| 08.12 03:26 | `wip/tuf-navigator-n2` | `c535339` | **roșu** (345 trecute) | navigator-public inregistrare  | 1 h 46 min |
| 08.12 01:27 | `main` | `e9e4d09` | **verde** (356 scenarii) | — | 1 h 58 min |
| 07.12 23:34 | `main` | `5daa764` | **verde** (355 scenarii) | — | 1 h 52 min |
| 07.12 21:33 | `main` | `7588db5` | **roșu** (352 trecute) | test-pc  | 2 h 0 min |
| 07.12 09:23 | `main` | `546c9fc` | **roșu** (346 trecute) | navigator-public  | 2 h 0 min |
| 07.12 07:19 | `main` | `8600a00` | **verde** (345 scenarii) | — | 1 h 41 min |
| 07.12 05:18 | `wip/tuf-navigator-v2` | `2586b42` | **roșu** (343 trecute) | inregistrare magazin  | 1 h 53 min |

**Note**
- **08.12, `c535339` roșu:** `inregistrare` trece reluat singur (pică doar împreună cu restul, ca pe 07.12). `navigator-public` era o cădere reală: navigatorul își umplea stiva de 64 KiB pe docs.python.org (construirea cutiilor costa ~6–7 KiB pe nivel de imbricare). Reparat în `7bff8ec` (sub 0,5 KiB pe nivel); `navigator-public` trece în QEMU.
- **07.12, `2586b42` roșu:** reluate singure pe același commit, `inregistrare` și `magazin` trec amândouă.
  - **Cauza:** testele mele manuale de navigator rulau în același timp, pe aceleași porturi de server de test.
  - **Nu e o problemă în cod.** Testele manuale țin de acum lacătul de porturi al CI-ului.
