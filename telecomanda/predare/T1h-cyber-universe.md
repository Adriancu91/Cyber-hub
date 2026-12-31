# PREDARE → cyber-universe: fereastra trasă, de ~11 ori mai puțini octeți (T1-h, C-211)

Un `diff` mic, scris de noi: `T1h-mutare.diff`. Se aplică pe `main` la `72ee8c1` (verificat cu `git apply --check`); probat peste `027f6cf`. **Nimic pentru placă. Fără grabă:** nu repară o greșeală, face ecranul viu mai ușor pentru legături slabe.

## Ce face
Azi, cât tragi o fereastră, telecomanda redesenează la fiecare cadru toată fereastra (~9 600 de octeți). Codorul știe să spună „bucata aceasta s-a mutat de aici aici”, dar OS-ul nu-i dădea indiciul (`&[]` în `telecomanda_cadre.rs`).
- Serverul de ferestre ține minte unde erau ferestrele când a copiat ultima dată imaginea pe ecran (`SHOWN`, `kernel/src/ui/server.rs`). Se scrie și se citește sub lacătul consolei, deci locurile sunt mereu ale pozei luate, și cu ecranul rărit (`paced`).
- Telecomanda compară cu locurile din cadrul dinainte: aceeași fereastră, aceeași mărime, alt loc = o mutare, tăiată la marginile ecranului.
- Un indiciu greșit costă octeți, nu strică imaginea: codorul trimite oricum tot ce diferă.
- Protocolul, pagina, drepturile și `CEC2` sunt neschimbate. `capture_rgb` rămâne pentru ceilalți.

## Cum am verificat (QEMU fără KVM, în cloud: SIMULARE)
| Octeți pe cadru, mediana | `main` | cu `diff`-ul |
|---|---|---|
| fereastra Kronos trasă, 1280 × 800 | 9 606 | 888 |
| aceeași, 1920 × 1080 | 9 569 | 786 |
| editorul tras peste ea și dincolo de margini, 1280 × 800 / 1920 × 1080 | 2 315 / 2 447 | 468 / 607 |
| mouse-ul mișcat; scrisul (1280 × 800) | 111; 58 | 112; 53 |

- Copia din pagină e identică după fiecare tras. **Cadrele pe secundă sunt la fel (~11–12):** aici limita e procesorul emulat, nu legătura. Câștigul se vede la date, nu la viteză.
- `telecomanda-intrari` are un pas nou (fereastra trasă vine ca o mutare, copia rămâne identică): pică pe `main`, trece cu `diff`-ul.
- Trec cu `diff`-ul: `telecomanda`, `telecomanda-cec3`, `telecomanda-intrari`, `desktop`, `windows`, `appwindow`, `ecran-antrenare`; și probele paginii T1-g, T2-g, T3-b, T3-c.
- **Neprobat:** workstation-ul, KVM, costul pe antrenare (T6). Capturile din `tests/screens/` și README-ul `kernel/src/ui/` nu sunt în `diff`.

Se verifică: `tools/test.sh telecomanda-intrari telecomanda-cec3 windows`, apoi `python3 telecomanda/simulator/proba_t1h.py --mutare --os <dosar>`.
