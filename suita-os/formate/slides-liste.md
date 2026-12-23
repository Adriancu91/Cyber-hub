# Formatul Slides: listele de valori (`.sslides`)

Scris de agentul `suita-os`, 23 dec 2026 (pasul 3c). Tabelele de mai jos sunt valorile pe care le primește cititorul suitei la commitul `56cb20f`, adunate de noi într-un singur loc; descrierea formatului e în `slides.md`.

## 1. Temele (`theme`)

90 de teme. O temă = 4 culori (fundal, text, titluri, accent) + fontul titlurilor și al textului. Fonturile sunt scrise ca listă de rezervă: primul e cel dorit, apoi unul înrudit, apoi felul (cu / fără serife). O valoare necunoscută → `simplu`.

| id | nume | fundal | text | titluri | accent | font titluri | font text |
|---|---|---|---|---|---|---|---|
| `simplu` | Simplu | `#ffffff` | `#1f2937` | `#111827` | `#2563eb` | Segoe UI Semibold | Segoe UI |
| `albastru` | Albastru | `#0f3d7a` | `#e6eefb` | `#ffffff` | `#5eb3ff` | Segoe UI Semibold | Segoe UI |
| `noapte` | Noapte | `#16181d` | `#d6d9df` | `#ffffff` | `#f59e0b` | Segoe UI Semibold | Segoe UI |
| `cald` | Cald | `#fbf6ee` | `#4a3b30` | `#9a3412` | `#ea580c` | Georgia | Calibri |
| `natura` | Natură | `#f1f7f2` | `#1f3b2c` | `#14532d` | `#16a34a` | Segoe UI Semibold | Segoe UI |
| `elegant` | Elegant | `#1b2238` | `#e8e3d3` | `#f4e3b2` | `#c9a54c` | Cambria | Calibri |
| `birou` | Birou | `#ffffff` | `#263238` | `#0b3d5c` | `#0e7c86` | Calibri | Calibri |
| `ardezie` | Ardezie | `#2f3e46` | `#e3ebe6` | `#ffffff` | `#84a98c` | Corbel | Corbel |
| `ocean` | Ocean | `#eaf4f8` | `#173f5f` | `#0b3954` | `#087e8b` | Trebuchet MS | Trebuchet MS |
| `vin` | Vin | `#3d0c11` | `#f3e6d8` | `#ffffff` | `#e0b354` | Constantia | Candara |
| `creta` | Cretă | `#24372b` | `#eef3ea` | `#ffffff` | `#f7d154` | Segoe Print | Segoe UI |
| `retro` | Retro | `#fdf0d5` | `#003049` | `#9b1d20` | `#d96c06` | Franklin Gothic Medium | Georgia |
| `lavanda` | Lavandă | `#f5f3ff` | `#2e1065` | `#4c1d95` | `#7c3aed` | Segoe UI Semibold | Segoe UI |
| `grafit` | Grafit | `#1f2933` | `#e4e7eb` | `#ffffff` | `#3ebd93` | Bahnschrift | Segoe UI |
| `nisip` | Nisip | `#f3e7d3` | `#3f3a33` | `#7c4a1e` | `#b7791f` | Cambria | Calibri |
| `contrast` | Contrast mare | `#000000` | `#ffffff` | `#ffff00` | `#00e5ff` | Segoe UI Semibold | Segoe UI |
| `menta` | Mentă | `#effaf5` | `#16362a` | `#065f46` | `#0f9d76` | Segoe UI Semibold | Segoe UI |
| `corai` | Corai | `#fff4ef` | `#3b2622` | `#9f2d20` | `#e8553e` | Trebuchet MS | Segoe UI |
| `pruna` | Prună | `#2a1533` | `#f1e6f5` | `#ffffff` | `#f08bc0` | Candara | Candara |
| `maslin` | Măslin | `#f4f3e8` | `#2f3220` | `#3f4a12` | `#8a7a1e` | Cambria | Calibri |
| `cer` | Cer | `#eef6fd` | `#1e3a5f` | `#0b4f8a` | `#1d8fe1` | Segoe UI Light | Segoe UI |
| `cafea` | Cafea | `#2b1d16` | `#efe2d0` | `#f7ead7` | `#d4a373` | Georgia | Calibri |
| `smarald` | Smarald | `#0b3b2e` | `#e3f2ea` | `#ffffff` | `#e9c46a` | Cambria | Segoe UI |
| `chihlimbar` | Chihlimbar | `#24170a` | `#f6e7cf` | `#ffd27a` | `#f59e0b` | Segoe UI Semibold | Segoe UI |
| `ghetar` | Ghețar | `#f2fbfd` | `#14323d` | `#0e5566` | `#06a3b7` | Segoe UI Light | Segoe UI |
| `indigo` | Indigo | `#1e1b4b` | `#e0e7ff` | `#ffffff` | `#a5b4fc` | Segoe UI Semibold | Segoe UI |
| `piatra` | Piatră | `#f5f5f4` | `#292524` | `#1c1917` | `#be123c` | Corbel | Corbel |
| `salvie` | Salvie | `#eef2ec` | `#2e3b31` | `#1f2d23` | `#5b7f68` | Georgia | Segoe UI |
| `otel` | Oțel | `#1c2733` | `#d9e2ec` | `#ffffff` | `#f97316` | Segoe UI Semibold | Segoe UI |
| `teracota` | Teracotă | `#fbf1ea` | `#3f2a1f` | `#9a3412` | `#c2410c` | Georgia | Segoe UI |
| `turcoaz` | Turcoaz | `#0f3d3e` | `#d5f3ef` | `#ffffff` | `#fb7185` | Segoe UI Semibold | Segoe UI |
| `piersica` | Piersică | `#fff4ec` | `#3d2b25` | `#7a2e1b` | `#e8784d` | Calibri | Calibri |
| `bleumarin` | Bleumarin | `#ffffff` | `#1f2937` | `#1b2a4a` | `#c9a227` | Cambria | Calibri |
| `bordo` | Bordo | `#fdf8f3` | `#2b2024` | `#6b1d2a` | `#b08d57` | Georgia | Calibri |
| `cupru` | Cupru | `#22262b` | `#e7e1dc` | `#f3c9a8` | `#c77d4a` | Palatino Linotype | Segoe UI |
| `safir` | Safir | `#0c1a3d` | `#e5e9f5` | `#f2c14e` | `#60a5fa` | Georgia | Segoe UI |
| `rodie` | Rodie | `#fffaf5` | `#2d1f1f` | `#9f1239` | `#0f766e` | Book Antiqua | Calibri |
| `brad` | Brad | `#fbfaf6` | `#1c2a22` | `#14532d` | `#b45309` | Cambria | Segoe UI |
| `ametist` | Ametist | `#faf7fd` | `#2a2238` | `#6b21a8` | `#0d9488` | Georgia | Segoe UI |
| `cerneala` | Cerneală | `#fbfaf7` | `#1f2430` | `#1e293b` | `#b91c1c` | Palatino Linotype | Segoe UI |
| `neon` | Neon | `#0f172a` | `#e2e8f0` | `#22d3ee` | `#a3e635` | Bahnschrift | Segoe UI |
| `mustar` | Muștar | `#fbf7e9` | `#2b2a24` | `#2b2a24` | `#c99a06` | Trebuchet MS | Segoe UI |
| `zmeura` | Zmeură | `#fff5f8` | `#3a1a26` | `#9d174d` | `#db2777` | Segoe UI Semibold | Segoe UI |
| `fistic` | Fistic | `#f5f8ec` | `#2b3320` | `#3d6b21` | `#a05a2c` | Candara | Segoe UI |
| `grau` | Grâu | `#fbf6e6` | `#33291a` | `#8a5a00` | `#4d7c2a` | Book Antiqua | Calibri |
| `perla` | Perlă | `#f4f3f1` | `#2d2f36` | `#3b4252` | `#a8576a` | Georgia | Segoe UI |
| `cobalt` | Cobalt | `#f5f8fc` | `#1c2433` | `#0047ab` | `#e07a1f` | Tahoma | Segoe UI |
| `cires` | Cireș | `#fff6f8` | `#2b1d22` | `#b0305c` | `#3f7d3a` | Palatino Linotype | Calibri |
| `furtuna` | Furtună | `#eef1f5` | `#1c2430` | `#33415c` | `#d4a100` | Verdana | Segoe UI |
| `musetel` | Mușețel | `#fdfbef` | `#23281a` | `#4a6b1f` | `#d9a400` | Georgia | Calibri |
| `delta` | Deltă | `#f3f7f5` | `#1a2a2a` | `#1d5c63` | `#a8862d` | Cambria | Calibri |
| `marinar` | Marinar | `#f5f8fb` | `#14213d` | `#0f3460` | `#c8102e` | Tahoma | Calibri |
| `ger` | Ger | `#f6f9fc` | `#17212e` | `#2b4c7e` | `#b3263c` | Verdana | Segoe UI |
| `smalt` | Smalț | `#f7fbfb` | `#18282b` | `#0e6e78` | `#e0675a` | Tahoma | Segoe UI |
| `jar` | Jar | `#fbf5ef` | `#2a1a16` | `#7a2318` | `#e8913a` | Verdana | Verdana |
| `scanteie` | Scânteie | `#f4f6f9` | `#1b2130` | `#25304a` | `#2f8fd8` | Tahoma | Segoe UI |
| `tipar` | Tipar | `#fbfbf8` | `#16181d` | `#16181d` | `#d61a7f` | Arial Black | Arial |
| `pergament` | Pergament | `#f3e9d2` | `#3a2e22` | `#6b2a1a` | `#9a7b2a` | Palatino Linotype | Georgia |
| `cetina` | Cetină | `#16271f` | `#e3eadf` | `#b9d98a` | `#d98c4a` | Trebuchet MS | Segoe UI |
| `piele` | Piele | `#2a1a12` | `#efe2d0` | `#e0b07a` | `#d0453a` | Georgia | Segoe UI |
| `lustru` | Lustru | `#15171b` | `#e6e4df` | `#c8ced6` | `#b8404a` | Constantia | Segoe UI |
| `satin` | Satin | `#fbf1f2` | `#3a2a30` | `#9c3a5e` | `#b8901f` | Palatino Linotype | Segoe UI |
| `argila` | Argilă | `#f2ede6` | `#38302a` | `#7a4e32` | `#3f7a86` | Cambria | Segoe UI |
| `ceai` | Ceai | `#f1f4e8` | `#2f3424` | `#4f6a2a` | `#b0742a` | Trebuchet MS | Segoe UI |
| `moara` | Moară | `#eef0f1` | `#25272a` | `#4a3a2a` | `#b8901f` | Georgia | Calibri |
| `hipodrom` | Hipodrom | `#f3f6f1` | `#1f2a22` | `#1f5a3a` | `#a0302a` | Palatino Linotype | Segoe UI |
| `carton` | Carton | `#f4ead6` | `#3b2f22` | `#4a3523` | `#2e8b57` | Trebuchet MS | Verdana |
| `ipsos` | Ipsos | `#faf7f2` | `#2a2622` | `#3d5a73` | `#d98a2b` | Georgia | Calibri |
| `asfalt` | Asfalt | `#f4f5f6` | `#1b1e22` | `#2f343a` | `#e8701a` | Segoe UI | Segoe UI |
| `bistro` | Bistro | `#fdf8ee` | `#2b1a12` | `#b3261e` | `#e0a526` | Arial Black | Arial |
| `stejar` | Stejar | `#f8f4ec` | `#2a1f14` | `#6b4423` | `#4f7a3a` | Cambria | Calibri |
| `izvor` | Izvor | `#f4f9fb` | `#13232b` | `#1c6a8f` | `#c46a2b` | Verdana | Segoe UI |
| `cosmos` | Cosmos | `#f6f6fb` | `#151a30` | `#1f2a5c` | `#d99a1e` | Trebuchet MS | Segoe UI |
| `alpin` | Alpin | `#f3f6f8` | `#1a2530` | `#24506b` | `#e06a2c` | Trebuchet MS | Segoe UI |
| `bronz` | Bronz | `#f7f4ef` | `#241c14` | `#7a4a1c` | `#3f8f7a` | Cambria | Calibri |
| `rubin` | Rubin | `#fbf7f7` | `#231a1c` | `#9b1b30` | `#b8860b` | Georgia | Calibri |
| `circuit` | Circuit | `#f4f8f5` | `#14241a` | `#14532d` | `#b87333` | Segoe UI Semibold | Segoe UI |
| `crama` | Cramă | `#f8f4ee` | `#2a1a28` | `#4a1d4a` | `#5f7f1f` | Palatino Linotype | Calibri |
| `miere` | Miere | `#fdf7e8` | `#2b1f0e` | `#8a5300` | `#e0a100` | Palatino Linotype | Calibri |
| `scortisoara` | Scorțișoară | `#fbf5ee` | `#2a1e17` | `#7b3f1d` | `#1f8a84` | Calibri Light | Calibri |
| `iris` | Iris | `#f6f5fc` | `#1f1c33` | `#4338a0` | `#d4a017` | Palatino Linotype | Calibri |
| `vulcan` | Vulcan | `#f7f4f2` | `#211d1b` | `#3a3330` | `#d9480f` | Trebuchet MS | Segoe UI |
| `abanos` | Abanos | `#faf7f0` | `#1c1a17` | `#2b2622` | `#b8892b` | Cambria | Calibri |
| `bujor` | Bujor | `#fffaf5` | `#24201c` | `#c62828` | `#2e5e3e` | Georgia | Calibri |
| `aurora` | Auroră | `#f5f7fb` | `#1b2330` | `#0f766e` | `#6d28d9` | Segoe UI Semibold | Segoe UI |
| `mandarina` | Mandarină | `#fff8f1` | `#2a1f17` | `#c2560a` | `#1e3a5f` | Trebuchet MS | Calibri |
| `laguna` | Lagună | `#f1f8f8` | `#16292b` | `#00727a` | `#e8684a` | Georgia | Segoe UI |
| `tei` | Tei | `#f8fbef` | `#1f2a14` | `#4d7c0f` | `#7c3a6b` | Cambria | Calibri |
| `caramel` | Caramel | `#fbf6ef` | `#2e2218` | `#8b4513` | `#1f7a7a` | Trebuchet MS | Georgia |
| `petrol` | Petrol | `#f4f8f8` | `#1b2a2e` | `#0e4a5a` | `#d1495b` | Verdana | Segoe UI |

## 2. Variantele temelor (`variant` = 1, 2, 3)

Fiecare temă are 3 variante: aceleași fonturi, alte 4 culori, în ordinea fundal / text / titluri / accent. `variant` lipsă = culorile temei din §1.

| temă | varianta 1 | varianta 2 | varianta 3 |
|---|---|---|---|
| `simplu` | `#ffffff #1f2937 #064e3b #059669` | `#f3f4f6 #1f2937 #3b0764 #7c3aed` | `#111827 #e5e7eb #ffffff #60a5fa` |
| `albastru` | `#0b4f4a #e0f2f1 #ffffff #5eead4` | `#eaf2fc #0f2747 #0f3d7a #2563eb` | `#1e1b4b #e0e7ff #ffffff #a5b4fc` |
| `noapte` | `#16181d #d6d9df #ffffff #22d3ee` | `#1a1625 #e4dcef #ffffff #f472b6` | `#fafafa #27272a #18181b #d97706` |
| `cald` | `#fbf6ee #4a3b30 #7f1d1d #b91c1c` | `#fbf6ee #3b3a30 #134e4a #0f766e` | `#2b1d14 #f5e6d3 #fdba74 #fb923c` |
| `natura` | `#ecfeff #164e63 #155e75 #0d9488` | `#fefce8 #3f3f1f #4d7c0f #ca8a04` | `#10261a #d1fae5 #ffffff #4ade80` |
| `elegant` | `#2a0f1f #f3e8ee #f4e3b2 #c9a54c` | `#0f2a24 #e2efe9 #f4e3b2 #d4af37` | `#faf7f0 #2b2b2b #1b2238 #a57f2c` |
| `birou` | `#ffffff #263238 #1e3a8a #d97706` | `#f4f6f8 #263238 #7f1d1d #b91c1c` | `#0b3d5c #e6f0f5 #ffffff #5fd3dc` |
| `ardezie` | `#2f3e46 #e3ebe6 #ffffff #f4a261` | `#22313f #dfe7ee #ffffff #7fb3d5` | `#eef2f0 #2f3e46 #1b262c #52796f` |
| `ocean` | `#eaf4f8 #173f5f #0b3954 #e07a5f` | `#f2f7ee #25402e #1d4d2b #2a9d8f` | `#0b3954 #e3f2f7 #ffffff #5bc0be` |
| `vin` | `#2d1b33 #efe4f3 #ffffff #d4a5e0` | `#1f2a1d #ecf0e4 #ffffff #e0b354` | `#fbf5ee #3d0c11 #6b0f1a #b5651d` |
| `creta` | `#1f2a36 #eef2f6 #ffffff #ff9f80` | `#2b2b2b #efefef #ffffff #9be564` | `#f7f5ec #24372b #1b2a20 #b8860b` |
| `retro` | `#fdf0d5 #003049 #003049 #c1121f` | `#f1faee #1d3557 #1d3557 #e63946` | `#003049 #fdf0d5 #ffffff #f4a261` |
| `lavanda` | `#ffffff #2e1065 #5b21b6 #db2777` | `#fdf4ff #3b0764 #701a75 #a21caf` | `#2e1065 #ede9fe #ffffff #c4b5fd` |
| `grafit` | `#1f2933 #e4e7eb #ffffff #f7c948` | `#323f4b #f5f7fa #ffffff #47a3f3` | `#f5f7fa #1f2933 #102a43 #0f766e` |
| `nisip` | `#fffaf0 #3f3a33 #7b341e #c05621` | `#f6efe4 #2d3748 #234e52 #2c7a7b` | `#3f3a33 #f6efe4 #fbd38d #ed8936` |
| `contrast` | `#000000 #ffffff #00ff7f #ffff00` | `#ffffff #000000 #000000 #0000cc` | `#00003c #ffffff #ffff00 #ff9f1c` |
| `menta` | `#ffffff #16362a #065f46 #0e7490` | `#f0fdfa #134e4a #115e59 #db2777` | `#0f2e24 #d8f3e8 #ffffff #5eead4` |
| `corai` | `#ffffff #3b2622 #9f2d20 #0e7490` | `#fff7e8 #3b2a18 #9a3412 #d97706` | `#3b1d1a #fde8e2 #ffffff #ff8a70` |
| `pruna` | `#2a1533 #f1e6f5 #ffffff #ffd166` | `#1c1630 #e8e4f7 #ffffff #9ad1ff` | `#faf5fb #2a1533 #5b1f6e #b0306a` |
| `maslin` | `#f4f3e8 #2f3220 #3f4a12 #b4541a` | `#ffffff #2f3220 #334155 #6b7f1a` | `#2c3018 #eef0dc #ffffff #d9c45c` |
| `cer` | `#ffffff #1e3a5f #0b4f8a #ea580c` | `#f0f9ff #0c4a6e #075985 #0d9488` | `#0c2a47 #dbeafe #ffffff #7cc4fa` |
| `cafea` | `#2b1d16 #efe2d0 #f7ead7 #8fbf9f` | `#f6eee3 #3b2a20 #6b3f22 #a0612b` | `#1e1612 #e8dccb #ffffff #e0a458` |
| `smarald` | `#0b3b2e #e3f2ea #ffffff #f4a261` | `#f0f7f3 #12372a #0b3b2e #1f7a5a` | `#06261d #d9efe4 #e9c46a #7fd1ae` |
| `chihlimbar` | `#24170a #f6e7cf #ffd27a #5fb3a1` | `#fdf6e9 #3d2a12 #8a4b08 #d97706` | `#140c04 #efdcc0 #ffffff #fbbf24` |
| `ghetar` | `#ffffff #14323d #0e5566 #2563eb` | `#e8f6f9 #123540 #0b4a59 #0f766e` | `#0b2a33 #d6f1f6 #ffffff #5fd4e4` |
| `indigo` | `#1e1b4b #e0e7ff #ffffff #fbbf24` | `#eef2ff #1e1b4b #312e81 #4f46e5` | `#0f0c2e #c7d2fe #ffffff #22d3ee` |
| `piatra` | `#f5f5f4 #292524 #1c1917 #0f766e` | `#ffffff #44403c #292524 #b45309` | `#292524 #e7e5e4 #ffffff #fb7185` |
| `salvie` | `#eef2ec #2e3b31 #1f2d23 #b5651d` | `#ffffff #34433a #2f4a3a #5b7f68` | `#26352b #e3ebe4 #ffffff #a3c4a8` |
| `otel` | `#1c2733 #d9e2ec #ffffff #38bdf8` | `#f1f5f9 #1e293b #0f172a #ea580c` | `#0b1118 #cbd5e1 #ffffff #facc15` |
| `teracota` | `#fbf1ea #3f2a1f #7c2d12 #0f766e` | `#ffffff #44342a #9a3412 #b45309` | `#3b2418 #f5e6dc #ffffff #fdba74` |
| `turcoaz` | `#0f3d3e #d5f3ef #ffffff #fde047` | `#f0fdfa #134e4a #0f3d3e #e11d48` | `#062426 #ccfbf1 #ffffff #5eead4` |
| `piersica` | `#ffffff #3d2b25 #7a2e1b #0f766e` | `#fde3d3 #3d2b25 #5a2214 #b4532a` | `#3d2b25 #fbe7dc #ffffff #f4a27f` |
| `bleumarin` | `#f4f6fa #1f2937 #1b2a4a #b91c1c` | `#e7ecf5 #1b2a4a #14213d #a16207` | `#1b2a4a #e5e9f2 #ffffff #e9c46a` |
| `bordo` | `#f8eee8 #2b2024 #6b1d2a #8a6a2f` | `#f1e4dc #3a1d24 #561622 #9a3b2f` | `#5a1724 #f6ebe4 #ffffff #e0c38c` |
| `cupru` | `#2a2f35 #ece6e0 #f6d5b8 #d08a55` | `#f5ede6 #2a2f35 #7c3f1d #b87333` | `#1b1e22 #e0d6cc #e9b48a #6b8f71` |
| `safir` | `#111c44 #e0e7ff #93c5fd #f2c14e` | `#1f2937 #f3f4f6 #f2c14e #38bdf8` | `#f8fafc #0f172a #1e3a8a #a16207` |
| `rodie` | `#3b0d18 #fde8ec #fda4af #5eead4` | `#ffffff #1f2937 #0f766e #be123c` | `#1f2937 #f3f4f6 #fb7185 #2dd4bf` |
| `brad` | `#0f2a1d #e7f2ea #86efac #fbbf24` | `#ffffff #1f2937 #b45309 #15803d` | `#1c1917 #f5f5f4 #4ade80 #f59e0b` |
| `ametist` | `#2e1065 #f3e8ff #d8b4fe #5eead4` | `#ffffff #1f2937 #0d9488 #7e22ce` | `#1e1b2e #ede9fe #c084fc #2dd4bf` |
| `cerneala` | `#0f172a #e2e8f0 #f8fafc #f87171` | `#ffffff #1f2937 #b91c1c #1e293b` | `#f3efe4 #2b2620 #1e293b #a16207` |
| `neon` | `#111827 #e5e7eb #a3e635 #22d3ee` | `#1e1b4b #e0e7ff #f0abfc #22d3ee` | `#f8fafc #0f172a #0e7490 #65a30d` |
| `mustar` | `#ffffff #2b2a24 #3a3a33 #b45309` | `#fdf3cf #33301f #2b2a24 #4b6584` | `#2b2a24 #f3ecd6 #ffffff #e6b422` |
| `zmeura` | `#ffffff #3a1a26 #9d174d #7c3aed` | `#fdf2f8 #4a1d32 #831843 #c2410c` | `#3b0f22 #fbe4ee #ffffff #ff8fb8` |
| `fistic` | `#ffffff #2b3320 #3d6b21 #0f766e` | `#e6efd2 #26301b #2a4a16 #8a4b22` | `#1f2a17 #e8f0dc #c5e1a5 #e0a370` |
| `grau` | `#ffffff #33291a #8a5a00 #4d7c2a` | `#f3e6c4 #2e2414 #6b4500 #3f6b20` | `#2a2010 #f6ecd4 #f0c560 #a7c97a` |
| `perla` | `#ffffff #2d2f36 #3b4252 #a8576a` | `#e9e6e1 #2a2c33 #2b303b #8a4a5a` | `#25272d #ecebe8 #e6dfd6 #e0a3b0` |
| `cobalt` | `#ffffff #1c2433 #0047ab #e07a1f` | `#dfe9f7 #18202e #00337a #c2610f` | `#0b1f3f #e8eef8 #ffffff #f59e42` |
| `cires` | `#ffffff #2b1d22 #b0305c #3f7d3a` | `#fbe4ea #2a1a20 #8f2148 #2f6a2b` | `#2a1720 #f6e9ee #ffffff #f48fb1` |
| `furtuna` | `#ffffff #1c2430 #33415c #b8860b` | `#dfe5ee #1a2230 #26324a #9a7000` | `#1c2430 #e6ebf2 #ffffff #f2c230` |
| `musetel` | `#ffffff #23281a #4a6b1f #b88a00` | `#f5f0cf #20240f #3d5a18 #9a7300` | `#1e2614 #f3f4e6 #f2d16b #a8d07a` |
| `delta` | `#ffffff #1a2a2a #1d5c63 #8f7224` | `#e6eee6 #16251f #174d52 #7a6020` | `#12282b #e6f0ee #d9c27a #7fc4c0` |
| `marinar` | `#ffffff #14213d #0f3460 #b00e28` | `#e3edf6 #10203a #0c2b50 #a30d25` | `#0e2238 #eef3f8 #f4ead2 #ef4b5a` |
| `ger` | `#ffffff #17212e #2b4c7e #a3253a` | `#e8eef6 #141d29 #24426e #9a2236` | `#14223a #e9f0f8 #ffffff #e8586e` |
| `smalt` | `#ffffff #18282b #0e6e78 #c9554a` | `#e6f3f3 #142326 #0b5d66 #b84a40` | `#0f2e33 #e8f4f4 #ffffff #f2897d` |
| `jar` | `#ffffff #2a1a16 #7a2318 #c46f1c` | `#f3e6da #26160f #6c1f15 #b5641a` | `#2b1714 #f6ece6 #ffffff #ffa552` |
| `scanteie` | `#ffffff #1b2130 #25304a #1f74b8` | `#e4e9f0 #171c28 #1f2940 #1d6aa8` | `#141a26 #e8edf5 #ffffff #4fb0ff` |
| `tipar` | `#ffffff #16181d #16181d #0087bd` | `#fff8d6 #1d1a10 #16181d #c2156f` | `#16181d #eceef2 #ffffff #ffd400` |
| `pergament` | `#ffffff #2a221a #6b2a1a #9a7b2a` | `#e9e0c9 #2d2418 #3f4a2a #7a2e1d` | `#2b2118 #efe3c8 #f3dfb0 #d4a94a` |
| `cetina` | `#ffffff #1f2a24 #1f4d3a #b0602a` | `#e6ecdc #24302a #2f5a3c #8a5a2b` | `#0f1a15 #dfe8dc #cfe3a8 #e0a050` |
| `piele` | `#ffffff #2a1d16 #7a3e1d #a32a22` | `#f1e6d6 #2d2018 #5a2e16 #1f4a5a` | `#141010 #e9ddd0 #d29a5e #d0453a` |
| `lustru` | `#ffffff #1d1f24 #22262e #8c2a32` | `#ecebe8 #25272c #2a2e36 #7a5a2e` | `#0e1320 #e3e6ec #e0c48a #b8404a` |
| `satin` | `#ffffff #2e2228 #8a2f52 #5a4a8a` | `#f2eef8 #2c2436 #5a3a7a #c0507a` | `#2a1a24 #f3e4ea #f0b8c8 #d9b24a` |
| `argila` | `#ffffff #2e2620 #7a4e32 #3f7a86` | `#e9f1f2 #24363a #2f6470 #a0623c` | `#2b231d #efe5da #e0b48a #7fb7c0` |
| `ceai` | `#ffffff #262a1e #4f6a2a #8a5a9a` | `#f7efe0 #3a2e1e #8a5a1e #4f6a2a` | `#1f2618 #e8eedc #c8dc9a #e0b060` |
| `moara` | `#ffffff #222222 #4a3a2a #3f6f8f` | `#f7f3ea #2e2a22 #3f5f7a #a0702a` | `#24221f #ece8e0 #e0c070 #8fb3cc` |
| `hipodrom` | `#ffffff #1c1f1d #1f5a3a #c08a2a` | `#f6efe4 #2e2418 #7a4a24 #1f5a3a` | `#16261c #e8efe9 #e8c46a #e06a5a` |
| `carton` | `#ffffff #2b241c #4a3523 #b0702e` | `#e6f2e8 #1f2a22 #1e5e3a #a0662b` | `#3a2c1f #f1e7d6 #f6ead2 #7fcf8f` |
| `ipsos` | `#ffffff #2a2622 #3d5a73 #b8701c` | `#efe9df #26221e #34506a #a8641a` | `#26313b #f2eee8 #ffffff #f0a54a` |
| `asfalt` | `#ffffff #1b1e22 #2f343a #c75a0c` | `#e6e8ea #16191c #262a2f #b8520b` | `#1d2126 #eef0f2 #ffffff #ff8a3d` |
| `bistro` | `#ffffff #2b1a12 #b3261e #c98a0e` | `#f6ead0 #2a180f #9e1f18 #b07a0c` | `#2b1410 #f7ede0 #ffffff #f2c14e` |
| `stejar` | `#ffffff #2a1f14 #6b4423 #3f6b2e` | `#efe7d8 #251b11 #5c3a1e #3a6229` | `#2a1d12 #f3ece0 #ffffff #9cc47e` |
| `izvor` | `#ffffff #13232b #1c6a8f #a9561d` | `#e7f2f6 #112027 #175a79 #9c4f1a` | `#0c2a38 #e8f3f7 #ffffff #f0a066` |
| `cosmos` | `#ffffff #151a30 #1f2a5c #b47d10` | `#ecedf6 #121628 #1a234f #a5720e` | `#0d1230 #e9ebf7 #ffffff #f2c14e` |
| `alpin` | `#ffffff #1a2530 #24506b #c9561a` | `#e6edf1 #16212b #1d4560 #b84f17` | `#1b2a36 #e8eef2 #f4f7f9 #f08a4b` |
| `bronz` | `#ffffff #241c14 #7a4a1c #2f7a68` | `#ece4d8 #21180f #6a3f16 #2c705f` | `#1f2a26 #efe9df #d9a866 #6cc4ad` |
| `rubin` | `#ffffff #231a1c #9b1b30 #a3760a` | `#f5e8ea #231418 #86172a #946b09` | `#2b0d14 #f6eaec #f0cf7a #e05a72` |
| `circuit` | `#ffffff #14241a #14532d #a8652a` | `#e4efe7 #10261a #0f4424 #9a5a22` | `#0f2a1a #e6f2ea #e8c060 #4ade80` |
| `crama` | `#ffffff #2a1a28 #4a1d4a #5a781d` | `#efe6ee #2a1426 #3f173f #55711b` | `#33152f #f4ece6 #efdcb0 #a9c45a` |
| `miere` | `#ffffff #2b1f0e #8a5300 #c98a00` | `#f8ecc8 #2a1d08 #7a4800 #9a6b00` | `#2a1a08 #f8ecd2 #f2c14e #e8a33a` |
| `scortisoara` | `#ffffff #2a1e17 #7b3f1d #1b7a75` | `#f1e2d0 #26190f #6b3417 #176862` | `#24180f #f3e9df #e8a774 #5cc8bf` |
| `iris` | `#ffffff #1f1c33 #4338a0 #b8860b` | `#e9e6f6 #1b1830 #362c8a #9a6f00` | `#1d1a33 #ecebf7 #b3a9ff #f2c94c` |
| `vulcan` | `#ffffff #211d1b #3a3330 #c2410c` | `#e4e0dd #1d1a18 #2b2624 #b23a0b` | `#1c1918 #efe9e6 #ff8a4c #ffb347` |
| `abanos` | `#ffffff #1c1a17 #2b2622 #a57a22` | `#f3ead6 #1f1b14 #241f19 #8a6516` | `#15130f #efe8da #e3c278 #c9a24a` |
| `bujor` | `#ffffff #24201c #c62828 #2e5e3e` | `#fdecea #2a1c1a #a31f1f #254d33` | `#2a1414 #f7e9e7 #ffffff #ef9a9a` |
| `aurora` | `#ffffff #1b2330 #0f766e #6d28d9` | `#ece8fb #1e1830 #0b5f58 #5b21b6` | `#14202b #e8eef5 #ffffff #5eead4` |
| `mandarina` | `#ffffff #2a1f17 #c2560a #1e3a5f` | `#fde9d6 #271c14 #9a4307 #172d4a` | `#1e2a3a #f5ece3 #ffffff #ff9f4a` |
| `laguna` | `#ffffff #16292b #00727a #e8684a` | `#d9eeee #122426 #00545a #c4482f` | `#0f2628 #e6f4f4 #ffffff #ff9a7a` |
| `tei` | `#ffffff #1f2a14 #4d7c0f #7c3a6b` | `#e9f2d4 #1b2611 #355a08 #652d57` | `#1c2612 #eef5df #ffffff #c6e07a` |
| `caramel` | `#ffffff #2e2218 #8b4513 #1f7a7a` | `#f1e3cf #2a1e14 #6e370f #17605f` | `#2b1d12 #f3e9dc #ffffff #e0a560` |
| `petrol` | `#ffffff #1b2a2e #0e4a5a #d1495b` | `#dcebec #172528 #08323d #b83246` | `#0c2a31 #e6f0f1 #ffffff #f2808f` |

## 3. Perechile de fonturi (`fonts`)

Pun alte fonturi peste cele ale temei (titluri / text). O valoare necunoscută se scoate.

| id | nume | titluri | text |
|---|---|---|---|
| `segoe` | Segoe UI | Segoe UI Semibold | Segoe UI |
| `calibri` | Calibri Light + Calibri | Calibri Light | Calibri |
| `cambria` | Cambria + Calibri | Cambria | Calibri |
| `georgia` | Georgia | Georgia | Georgia |
| `arial` | Arial | Arial | Arial |
| `times` | Times New Roman | Times New Roman | Times New Roman |
| `verdana` | Verdana | Verdana | Verdana |
| `trebuchet` | Trebuchet MS | Trebuchet MS | Trebuchet MS |
| `candara` | Candara | Candara | Candara |
| `constantia` | Constantia + Corbel | Constantia | Corbel |
| `garamond` | Garamond + Gill Sans | Garamond | Gill Sans MT |
| `franklin` | Franklin Gothic | Franklin Gothic Medium | Franklin Gothic Book |

## 4. Seturile de culori (`colors`)

Pun alte 4 culori peste cele ale temei și ale variantei. `propriu` = setul omului din `customColors`. O valoare necunoscută se scoate.

| id | nume | fundal | text | titluri | accent |
|---|---|---|---|---|---|
| `hartie` | Hârtie | `#ffffff` | `#222222` | `#000000` | `#444444` |
| `ocean` | Ocean | `#f0f7fb` | `#16324f` | `#0b4f7c` | `#0891b2` |
| `padure` | Pădure | `#f3f6ef` | `#2d3a24` | `#3f6212` | `#65a30d` |
| `apus` | Apus | `#fff7ed` | `#431407` | `#c2410c` | `#db2777` |
| `lavanda` | Lavandă | `#f7f5fd` | `#2e1065` | `#5b21b6` | `#a855f7` |
| `grafit` | Grafit | `#26292f` | `#e5e7eb` | `#ffffff` | `#38bdf8` |
| `miez` | Miez de noapte | `#0b1020` | `#cbd5e1` | `#f8fafc` | `#facc15` |
| `vin` | Vin | `#3b0a1a` | `#fde7ee` | `#ffffff` | `#fb7185` |
| `nisip` | Nisip | `#f6f0e4` | `#3f3a2e` | `#7c5e10` | `#b45309` |
| `corporate` | Birou | `#ffffff` | `#1e293b` | `#1e3a8a` | `#dc2626` |

## 5. Formele (`shape`)

175 de forme. Numele (id-urile) sunt **aceleași cu numele formelor gata făcute din formatul .pptx** (standardul public ECMA-376, partea despre formele predefinite), deci un cititor din OS poate lua geometria fiecăreia din acel standard public. Suita desenează: `rect`, `round` (colțuri rotunjite cu raza 24 px), `ellipse` direct; `line` ca linie (§4.4 din `slides.md`); 7 forme deschise (doar linie, fără umplere): `leftBracket`, `rightBracket`, `leftBrace`, `rightBrace`, `bracketPair`, `bracePair`, `arc`; restul de 164 ca poligoane întinse pe casetă. O valoare necunoscută → `rect`.

| id | nume | id | nume | id | nume |
|---|---|---|---|---|---|
| `rect` | Dreptunghi | `round` | Dreptunghi rotunjit | `ellipse` | Elipsă |
| `triangle` | Triunghi | `rtTriangle` | Triunghi dreptunghic | `diamond` | Romb |
| `parallelogram` | Paralelogram | `trapezoid` | Trapez | `pentagon` | Pentagon |
| `hexagon` | Hexagon | `octagon` | Octogon | `star5` | Stea |
| `plus` | Cruce | `rightArrow` | Săgeată dreapta | `leftArrow` | Săgeată stânga |
| `upArrow` | Săgeată sus | `downArrow` | Săgeată jos | `leftRightArrow` | Săgeată dublă |
| `homePlate` | Etichetă săgeată | `chevron` | Chevron | `star4` | Stea cu 4 colțuri |
| `wedgeRectCallout` | Bulă de dialog | `heart` | Inimă | `cloud` | Nor |
| `moon` | Semilună | `lightningBolt` | Fulger | `heptagon` | Heptagon |
| `decagon` | Decagon | `dodecagon` | Dodecagon | `star6` | Stea cu 6 colțuri |
| `star8` | Stea cu 8 colțuri | `upDownArrow` | Săgeată sus-jos | `notchedRightArrow` | Săgeată crestată |
| `star7` | Stea cu 7 colțuri | `star10` | Stea cu 10 colțuri | `star12` | Stea cu 12 colțuri |
| `quadArrow` | Săgeată în patru direcții | `snip1Rect` | Dreptunghi cu colț tăiat | `flowChartManualInput` | Schemă: Intrare manuală |
| `flowChartMerge` | Schemă: Îmbinare | `flowChartPreparation` | Schemă: Pregătire | `flowChartDecision` | Schemă: Decizie |
| `flowChartExtract` | Schemă: Extragere | `flowChartOffpageConnector` | Schemă: Conector în altă pagină | `flowChartPunchedCard` | Schemă: Cartelă |
| `snip2SameRect` | Dreptunghi cu două colțuri tăiate | `corner` | Colț (L) | `halfFrame` | Jumătate de cadru |
| `diagStripe` | Bandă diagonală | `flowChartInputOutput` | Schemă: Date | `flowChartManualOperation` | Schemă: Operație manuală |
| `flowChartCollate` | Schemă: Colaționare | `rightArrowCallout` | Explicație cu săgeată la dreapta | `leftArrowCallout` | Explicație cu săgeată la stânga |
| `upArrowCallout` | Explicație cu săgeată în sus | `downArrowCallout` | Explicație cu săgeată în jos | `mathMinus` | Minus |
| `leftRightArrowCallout` | Explicație cu săgeți stânga-dreapta | `upDownArrowCallout` | Explicație cu săgeți sus-jos | `quadArrowCallout` | Explicație cu săgeți în patru direcții |
| `leftUpArrow` | Săgeată stânga-sus | `bentUpArrow` | Săgeată îndoită în sus | `leftRightUpArrow` | Săgeată stânga-dreapta-sus |
| `mathMultiply` | Înmulțire | `star16` | Stea cu 16 colțuri | `star24` | Stea cu 24 de colțuri |
| `star32` | Stea cu 32 de colțuri | `snip2DiagRect` | Dreptunghi cu colțuri opuse tăiate | `irregularSeal1` | Explozie 1 |
| `irregularSeal2` | Explozie 2 | `flowChartTerminator` | Schemă: Început / sfârșit | `flowChartDelay` | Schemă: Întârziere |
| `flowChartDisplay` | Schemă: Afișare | `flowChartDocument` | Schemă: Document | `flowChartPunchedTape` | Schemă: Bandă perforată |
| `teardrop` | Lacrimă | `wave` | Val | `doubleWave` | Val dublu |
| `pie` | Felie de cerc | `chord` | Coardă | `plaque` | Placă |
| `round1Rect` | Dreptunghi cu un colț rotunjit | `flowChartOnlineStorage` | Schemă: Date stocate | `flowChartMagneticTape` | Schemă: Acces secvențial |
| `flowChartAlternateProcess` | Schemă: Proces alternativ | `flowChartConnector` | Schemă: Conector | `flowChartMagneticDisk` | Schemă: Disc magnetic |
| `round2DiagRect` | Dreptunghi cu colțuri opuse rotunjite | `snipRoundRect` | Dreptunghi cu un colț tăiat și unul rotunjit | `pieWedge` | Sfert de cerc |
| `blockArc` | Arc gros | `bentArrow` | Săgeată îndoită | `frame` | Cadru |
| `donut` | Inel | `can` | Cilindru | `cube` | Cub |
| `foldedCorner` | Colț îndoit | `stripedRightArrow` | Săgeată dreapta cu dungi | `mathPlus` | Plus |
| `mathEqual` | Egal | `mathDivide` | Împărțire | `chartX` | Dreptunghi cu X |
| `chartPlus` | Dreptunghi cu plus | `chartStar` | Dreptunghi cu steluță | `flowChartPredefinedProcess` | Schemă: Proces predefinit |
| `flowChartInternalStorage` | Schemă: Memorie internă | `flowChartSort` | Schemă: Sortare | `flowChartOr` | Schemă: Sau |
| `flowChartSummingJunction` | Schemă: Însumare | `flowChartOfflineStorage` | Schemă: Arhivare | `flowChartMagneticDrum` | Schemă: Acces direct |
| `bevel` | Teșitură | `gear6` | Roată dințată cu 6 dinți | `gear9` | Roată dințată cu 9 dinți |
| `uturnArrow` | Săgeată în U | `wedgeRoundRectCallout` | Bulă de dialog rotunjită | `wedgeEllipseCallout` | Bulă de dialog ovală |
| `ribbon` | Panglică cu capetele în jos | `ribbon2` | Panglică cu capetele în sus | `horizontalScroll` | Sul orizontal |
| `verticalScroll` | Sul vertical | `curvedRightArrow` | Săgeată curbată spre dreapta | `curvedLeftArrow` | Săgeată curbată spre stânga |
| `curvedUpArrow` | Săgeată curbată în sus | `curvedDownArrow` | Săgeată curbată în jos | `ellipseRibbon` | Panglică curbată cu capetele în jos |
| `ellipseRibbon2` | Panglică curbată cu capetele în sus | `sun` | Soare | `noSmoking` | Semn de interdicție |
| `circularArrow` | Săgeată circulară | `leftCircularArrow` | Săgeată circulară spre stânga | `leftRightCircularArrow` | Săgeată circulară dublă |
| `leftRightRibbon` | Panglică stânga-dreapta | `swooshArrow` | Săgeată arcuită | `smileyFace` | Față zâmbitoare |
| `mathNotEqual` | Diferit | `nonIsoscelesTrapezoid` | Trapez oarecare | `flowChartMultidocument` | Schemă: Mai multe documente |
| `funnel` | Pâlnie | `cornerTabs` | Colțuri triunghiulare | `squareTabs` | Colțuri pătrate |
| `plaqueTabs` | Colțuri rotunde | `cloudCallout` | Bulă de gândire | `callout1` | Explicație cu linie |
| `callout2` | Explicație cu linie frântă | `callout3` | Explicație cu linie frântă de două ori | `accentCallout1` | Explicație cu linie și bară |
| `accentCallout2` | Explicație cu linie frântă și bară | `accentCallout3` | Explicație cu linie frântă de două ori și bară | `borderCallout1` | Explicație cu linie și chenar |
| `borderCallout2` | Explicație cu linie frântă și chenar | `borderCallout3` | Explicație cu linie frântă de două ori și chenar | `accentBorderCallout1` | Explicație cu linie, bară și chenar |
| `accentBorderCallout2` | Explicație cu linie frântă, bară și chenar | `accentBorderCallout3` | Explicație cu linie frântă de două ori, bară și chenar | `actionButtonBlank` | Buton de acțiune: Gol |
| `actionButtonBackPrevious` | Buton de acțiune: Înapoi | `actionButtonForwardNext` | Buton de acțiune: Înainte | `actionButtonBeginning` | Buton de acțiune: Început |
| `actionButtonEnd` | Buton de acțiune: Sfârșit | `actionButtonHome` | Buton de acțiune: Acasă | `actionButtonInformation` | Buton de acțiune: Informații |
| `actionButtonDocument` | Buton de acțiune: Document | `actionButtonSound` | Buton de acțiune: Sunet | `actionButtonHelp` | Buton de acțiune: Ajutor |
| `actionButtonReturn` | Buton de acțiune: Întoarcere | `actionButtonMovie` | Buton de acțiune: Film | `leftBracket` | Paranteză stânga |
| `rightBracket` | Paranteză dreapta | `leftBrace` | Acoladă stânga | `rightBrace` | Acoladă dreapta |
| `bracketPair` | Paranteze | `bracePair` | Acolade | `arc` | Arc |
| `line` | Linie |  |  |  |  |

## 6. Animațiile (`anim`)

Felul spune ce face caseta înainte de pasul ei: o **intrare** e ascunsă până la pasul ei; ieșirile, accentele, căile și comenzile pentru clipuri o lasă la vedere. „Direcție” = primește `animDir`; durata obișnuită e în secunde (o intrare „Apare” sau o „Ieșire: Dispare” e pe loc).

| id | nume | fel | durata obișnuită (s) | direcție |
|---|---|---|---|---|
| `appear` | Apare | intrare | 0 | — |
| `fade` | Se estompează | intrare | 0,5 | — |
| `rise` | Urcă | intrare | 0,5 | — |
| `fly` | Zboară înăuntru | intrare | 0,5 | da |
| `wipe` | Ștergere | intrare | 0,5 | da |
| `split` | Împărțire | intrare | 0,5 | — |
| `wheel` | Roată | intrare | 1 | — |
| `bars` | Bare | intrare | 0,5 | — |
| `zoom` | Zoom | intrare | 0,5 | — |
| `exit` | Ieșire: Dispare | ieșire | 0 | — |
| `exitFade` | Ieșire: Se estompează | ieșire | 0,5 | — |
| `exitFly` | Ieșire: Zboară afară | ieșire | 0,5 | da |
| `pulse` | Accent: Puls | accent | 0,5 | — |
| `spin` | Accent: Rotire | accent | 2 | — |
| `grow` | Accent: Crește | accent | 2 | — |
| `teeter` | Accent: Balans | accent | 1 | — |
| `pathLine` | Cale: Linie | cale de mișcare | 2 | da |
| `pathArc` | Cale: Arc | cale de mișcare | 2 | da |
| `pathCircle` | Cale: Cerc | cale de mișcare | 2 | — |
| `pathSquare` | Cale: Pătrat | cale de mișcare | 2 | — |
| `pathZigzag` | Cale: Zigzag | cale de mișcare | 2 | da |
| `pathTurn` | Cale: Întoarcere | cale de mișcare | 2 | da |
| `pathLoop` | Cale: Buclă | cale de mișcare | 2 | da |
| `pathWave` | Cale: Undă | cale de mișcare | 2 | da |
| `pathFree` | Cale: Desenată de mână | cale de mișcare | 2 | — |
| `play` | Media: Redare | comandă pentru clip | 0 | — |
| `pause` | Media: Pauză | comandă pentru clip | 0 | — |
| `stop` | Media: Oprire | comandă pentru clip | 0 | — |

## 7. Tranzițiile (`transition`)

Lipsă = estompare (`fade`). `trDir` contează doar la cele cu direcție; cele 4 pe diagonală (`lu`, `ru`, `ld`, `rd`) doar la `wipe`, `cover`, `uncover` (la `push` se folosește doar prima literă). `trSplit` doar la `split`. La „conținut dinamic” fundalul și coordonatorul stau pe loc, se mișcă doar casetele.

| id | nume | cu direcție | conținut dinamic |
|---|---|---|---|
| `fade` | Estompare | — | — |
| `push` | Împingere | da | — |
| `wipe` | Ștergere | da | — |
| `split` | Împărțire | — | — |
| `cover` | Acoperire | da | — |
| `uncover` | Descoperire | da | — |
| `zoom` | Apropiere | — | — |
| `flip` | Răsturnare | — | — |
| `vortex` | Vârtej | — | — |
| `ferris` | Roată | — | — |
| `gallery` | Galerie | — | — |
| `doors` | Uși | — | — |
| `cube` | Cub | — | — |
| `curtains` | Cortine | — | — |
| `curl` | Pagină îndoită | — | — |
| `pan` | Panoramare | — | da |
| `conveyor` | Bandă rulantă | — | da |
| `rotate` | Rotire | — | da |
| `orbit` | Orbită | — | da |
| `morph` | Transformare | — | — |
| `none` | Fără | — | — |

Direcțiile `trDir`: `l` = din dreapta, `r` = din stânga, `u` = de jos, `d` = de sus, `lu` = din dreapta jos, `ru` = din stânga jos, `ld` = din dreapta sus, `rd` = din stânga sus (lipsă = `l`, din dreapta). `trSplit`: `vo` = pe verticală, spre exterior, `vi` = pe verticală, spre interior, `ho` = pe orizontală, spre exterior, `hi` = pe orizontală, spre interior (lipsă = `vo`).

## 8. Sunetele gata făcute (`trSound`, `linkSnd`)

Un sunet e ori un nume de mai jos (suita îl face singură, din calcul, nu dintr-un fișier), ori un fișier propriu `data:audio/…;base64,…`. Un cititor din OS care nu are sunetele poate tăcea: nu se pierde nimic din conținut.

`clic` = clic, `clopotel` = clopoțel, `gong` = gong, `whoosh` = foșnet (whoosh), `tobe` = tobe, `aplauze` = aplauze, `camera` = aparat foto, `coarda` = coardă.

## 9. Graficele (`chart`) și paletele (`cpal`)

Tipurile: `col` = coloane, `stack` = coloane stivuite, `stack100` = coloane stivuite 100%, `bar` = bare (orizontale), `barStack` = bare stivuite, `barStack100` = bare stivuite 100%, `line` = linie, `area` = arie, `pie` = plăcintă, `doughnut` = inel, `scatter` = puncte (X–Y), `bubble` = bule (X, Y și mărimea bulei), `combo` = combinat (coloane + linie), `combo2` = combinat, linia pe axa din dreapta, `hist` = histogramă (câte valori în fiecare interval), `pareto` = pareto (de la mare la mic, cu % cumulat), `box` = cutie cu mustăți (cum sunt împrăștiate valorile), `waterfall` = cascadă (creșteri și scăderi până la total), `funnel` = pâlnie (etapele unui proces), `treemap` = hartă de suprafețe (cât ocupă fiecare din total), `sunburst` = soare (inele pe niveluri: grupă → element), `stock` = bursier (deschidere, maxim, minim, închidere), `radar` = radar (pânză de păianjen), `radarFill` = radar umplut. Un tip necunoscut → `col`.

Paletele (`cpal`, lipsă = 0): 0 = colorat (`#4f6bed` `#e8743b` `#19a979` …); 1 = albastru (`#1e3a8a` `#1d4ed8` `#3b82f6` …); 2 = verde (`#14532d` `#15803d` `#22c55e` …); 3 = cald (`#b91c1c` `#ea580c` `#f59e0b` …); 4 = gri (`#111827` `#374151` `#6b7280` …); 5 = pastel (`#93c5fd` `#fca5a5` `#86efac` …).

## 10. Alte liste scurte

- Aspectele (`layout`): `title` = titlu, `content` = titlu și listă, `two` = două coloane, `section` = început de capitol, `blank` = gol. Necunoscut → `blank`.
- Mărimile slide-ului (`size`): `wide` = 1280 × 720 — lat 16:9 (prezentări), `standard` = 960 × 720 — standard 4:3 (proiectoare vechi), `a4` = 1040 × 720 — hârtie A4 (pentru tipărire), `square` = 720 × 720 — pătrat 1:1 (postare), `portrait` = 720 × 1280 — vertical 9:16 (povești, clipuri scurte); `custom` = mărimea din `custom` (96–5376 pe fiecare latură).
- Fonturile din lista casetelor: Segoe UI, Arial, Calibri, Cambria, Georgia, Times New Roman, Verdana, Courier New (în fișier poate sta orice nume curat, nu doar acestea).
- Efectele formelor și pozelor (`fx`): `shadow`, `shadowBig`, `glow`, `soft`, `reflect`, `bevel`. Rotirea 3-D (`rot3d`): `perspectiveLeft`, `perspectiveRight`, `perspectiveAbove`, `perspectiveBelow`, `perspectiveRelaxed`, `isometricLeftDown`, `isometricRightUp`, `isometricTopUp`.
- Efectele textului (`tfx`): `shadow`, `glow`, `outline`, `reflect`. Textul pe curbă (`warp`): `archUp`, `archDown`, `circle`, `wave`.
- Decuparea pozelor la formă (`clip`): `ellipse`, `roundRect`, `triangle`, `diamond`, `hexagon`, `star5`, `heart`.
- Tabelele: stilul (`tstyle`) `accent`, `deschis`, `intunecat`, `simplu` (lipsă = mediu, benzi gri); chenarele (`tborder`) `outer`, `inner`, `h`, `none` (lipsă = toate); marginile (`tpad`) `narrow` 2 / 5 px, `wide` 12 / 24 px, `none` (lipsă = normale, 6 / 12 px: sus-jos / stânga-dreapta); textul rotit (`tdir`) `vert` (90°), `vert270`.
- Listele (`list`): lipsă = buline; `number` 1. 2. 3.; `paren` 1) 2) 3); `alpha` a. b. c.; `upper` A. B. C.; `roman` I. II. III.; `none` fără semne.
