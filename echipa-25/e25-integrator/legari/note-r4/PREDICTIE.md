# Predicție: `note-r4` în OS (runda nouă, punctul 2) — scrisă la 14:30, 24 dec 2026 (ora fișierului)

**Scrisă târziu, spus cinstit:** am scris programul și scenariul întâi, iar prima rulare QEMU a celor 40 de cazuri (gata la 14:29) a mers
**înaintea** acestui fișier (codurile de ieșire 40 / 40 ca Python; verificarea de după rulare a picat întâi din vina ei: rândurile nucleului amestecate
în ecran; reparată, apoi 40 / 40), și tot înainte am făcut proba cu greșelile puse dinadins (R4 de mai jos: deja știută, prinse 2 / 2).
R1–R3 sunt scrise cât rula cazul mare (pornit 14:29, rezultatul la 14:31), înainte să-l văd; R3 înainte de verificare.

Baza: OS `main` `4022d32b` + `legari/desfacere/` (lista `HIDDEN` a programelor e atinsă de amândouă). Crate-ul `note_r4` din hub, commit `a00a4b36`.

| # | Ce cred | Cât de sigur |
|---|---|---|
| R1 | Un caz în plus, cu două fișiere de antrenare de peste 1 MiB (3,5 MB .txt și 3,1 MB .jsonl, citite în bucăți de 1 MiB, `--caractere 1000000`): fișierul și ecranul = crate-ul rulat pe Linux pe fișierele întregi | 85 % |
| R2 | Același caz ține sub 3 minute în QEMU fără accelerare | 60 % |
| R3 | Legarea se aplică pe `4022d32b` + desfacere și împreună cu toate celelalte legări; nucleul rămâne la 44 / 116 / 108 avertismente, programele la cele de bază | 85 % |
| R4 | O greșeală pusă dinadins (un caracter schimbat în fișierul așteptat; un mesaj de refuz schimbat) e prinsă de `after-note-r4.sh` | 95 % |

## Ce a ieșit (24 dec 2026, 14:47; rândurile de sus neschimbate)
| # | Rezultatul | Verdict |
|---|---|---|
| R1 | 3,5 MB .txt + 3,1 MB .jsonl, 7 bucăți de 1 MiB: fișierul și ecranul = crate-ul pe Linux pe fișierele întregi | DA |
| R2 | 2,8 s în QEMU | DA |
| R3 | se aplică pe `4022d32b` + desfacere și cu toate opt; 44 / 116 / 108; programele ca baza. **Prima formă se bătea cu `note-ec1`** (amândouă puneau dependența după `cyber_json` în `user/Cargo.toml`); am mutat-o după `desface_examene`, apoi toate opt se aplică; QEMU cu toate: 4 / 4 | DA, după o reparație |
| R4 | (știut dinainte) 2 / 2 prinse | DA |
