# e25-sim-c — proveniența

- **Codul comun** (`cod/model.py`, `cod/bpe.py`, `cod/aduce.py`, `cod/aduceR.py`) e al lui e25-sim-a, copiat neschimbat (cum cere `SARCINA.md`).
- **Cod nou, scris de noi pe 24 dec 2026:** `cod/simL.py`, `cod/lantL.sh`, `cod/analizaL.py` (SIM-L), `cod/mediaL.py` (media punctelor),
  `cod/simE.py` (SIM-E). Fără cod copiat sau tradus.
- **Idei din fișele cercetașului** (le-a citit el, nu această sesiune; le folosesc doar cum sunt descrise în fișe):
  lanțul de nopți și răcirea 1-√ (`fise/R-lant-nopti.md`, Hägele și alții, arXiv 2405.18392); media punctelor
  (`fise/R-media-punctelor.md`, Sanyal și alții, arXiv 2306.03241); straturile sărite progresiv (`fise/E-straturi-sarite.md`,
  Zhang și He, arXiv 2010.13369) — numerele θ̄ = 0,5 și γ = 100 / pași, din fișă. Programul WSD (încălzire, vârf, răcire) e idee publică.
- **Text:** Wikipedia în română, instantaneul 2023-11-01, setul public `wikimedia/wikipedia`, fișierul `20231101.ro/train/0000.parquet`,
  CC BY-SA 4.0; SHA-256 `3caae45c…653a`, 272.311.539 octeți (aceleași ca în `e25-sim-a/date/MANIFEST.json`); 24 MB de antrenare,
  aduși de `cod/aduceR.py`. Textul nu e în hub.
- Niciun alt AI ca profesor sau judecător; notele sunt biți pe octet pe text scris de oameni.
- **SIM-T / SIM-MA (24 dec, seara):** `cod/simT.py` e copia noastră a lui `cod/simL.py`, cu două brațe noi (A3, Ap3) și puncte salvate
  în răcire; `cod/mediaA.py`, `cod/analizaMA.py`, `cod/analizaT.py`, `cod/lantT.sh` scrise de noi. Media uniformă a greutăților e idee
  publică (aceeași ca la SIM-M). Același text, același manifest.
- **SIM-RF (24 dec, noaptea):** `cod/simRF.py`, `cod/analizaRF.py`, `cod/lantRF.sh` scrise de noi. Refacerea calculelor la drumul
  înapoi (a ține doar intrarea fiecărei bucăți de straturi și a reface restul) e idee publică, cunoscută; funcția `Bucata` e scrisă
  de noi, nu e cea gata din bibliotecă. Memoria: `saved_tensors_hooks` (PyTorch) pentru calculele ținute, `mallinfo2` (glibc)
  citit după fiecare operație pentru vârf. Textul: `cod/aduce.py` (8 MB), același manifest și același SHA-256.
- **SIM-C (24 dec, noaptea):** `cod/simC.py`, `cod/analizaC.py`, `cod/lantC.sh` scrise de noi, după `simL.py`. Măsura greutății
  (media lui −log₂ al frecvenței simbolului) e o idee publică simplă; fără alt model ca judecător. Același text (`cod/aduce.py`, 8 MB).
- **SIM-T2 (25 dec, noaptea):** `cod/simT2.py`, `cod/analizaT2.py`, `cod/lantT2.sh` scrise de noi, după `simT.py`. Alegerea „întâi
  ferestrele văzute de cele mai puține ori” e a noastră, scrisă în `simT2/PREDICTIE.md` înaintea cifrelor. Nicio sursă din afară.
  Textul: `cod/aduceR.py` (24 MB), același fișier (SHA-256 verificat din nou azi). PyTorch 2.16.0+cpu pe procesor.
