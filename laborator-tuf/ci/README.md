# Bancul de teste de pe TUF (C-193 nr. 3)

Trei bucăți, toate ca servicii ale utilizatorului `adrian`, pornesc singure la boot (linger e pus):

| Ce | Fișierul | Serviciul | Ce scrie |
|---|---|---|---|
| Bucla CI #97: build + toate scenariile QEMU pe vârful `main` și al ramurilor `wip/*`, una după alta, zi și noapte | `ci-tuf.sh` | `cyber-ci-tuf.service` | `teste-os.md`; la un roșu pe `main` și o notă în `rosu-main.md` (`nota-rosu.sh`) |
| Candidatul de placă: commit-ul nou de pe `main` cu `[candidat]` → setul de siguranță al plăcii → prerelease `cand-NNNx` (SG-3, SG-13 a) | `candidat-ceas.sh` | `cyber-candidat.timer` (la 5 min) | un rând „candidat bun / picat” în `teste-os.md` |
| Ramurile care așteaptă o rulare completă pentru o predare (le pune centrul) | `prioritate.txt` | citit de bucla CI | — |

**Întâietatea** (`RESURSE.md`, „Bancul de teste de pe TUF”), cum e făcută:
1. candidatul de placă — rulează imediat, chiar dacă bucla lucrează, la `nice 5` și 4 locuri QEMU (bucla e la `nice 19`, I/O doar în gol);
2. verificarea dinaintea unei uniri — `prioritate.txt`, înaintea lui `main`;
3. lucrul laboratorului — testele de mână țin același lacăt de porturi (`~/laborator-ci/lucru/locks/ports.lock`);
4. rularea completă de noapte — bucla nu se oprește noaptea: fiecare commit nou de pe `main` primește o rulare completă;
5. simulările — doar la cerere, cu paza termică.

Toate trei folosesc același lacăt de porturi (`~/cyber-candidat/locks/ports.lock` e o legătură spre al buclei).
Jurnale: `~/laborator-ci/ci-tuf.out`, `~/laborator-ci/candidat-ceas.out`, `~/cyber-candidat/candidat.log`.
Oprire (doar la cererea centrului): `systemctl --user disable --now cyber-ci-tuf` / `cyber-candidat.timer`.
