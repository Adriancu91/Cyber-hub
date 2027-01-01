# Fără Windows — ce ne mai ține în Windows pe stație și ce lipsește în OS

**De unde vine (C-221 A, Adrian 1 ian 05:35):** „ce fac în Windows, de ce am nevoie să mă întorc în Windows, ce îmi lipsește în OS
ca să nu mai am nevoie de Windows”. Adunat de centru din tabelele sesiunilor (1 ian, 12:10). **Windows nu se scoate de pe stație**
decât cu hotărârea lui Adrian; aici e doar lista a ce trebuie făcut ca să nu mai fie nevoie de el.

## Pe scurt: cinci lucruri ne mai întorc în Windows

| # | Ce se face azi în Windows | Cine | Cât de des | Ce lipsește ca să nu mai fie nevoie | Cât de greu | Unde e |
|---|---|---|---|---|---|---|
| 1 | Centrul pune lista și candidatul pe stick, citește raportul | centru | la fiecare probă / antrenare | **puntea** ca drum de lucru (listă, raport, candidat, fișier de pe disc, prin rețea). Pe TUF e gata; **OS-ul nu s-a mai legat de releu din 24 dec** | mare | OS: C-206 p. 5; Laboratorul propune o probă `stare` + `listeaza` în primele 2 minute ale fiecărei porniri |
| 2 | Plasa de siguranță: după o listă sau o pană „revine Windows” | OS | la fiecare pornire | pornirea din nou tot în OS, cu versiunea bună veche la îndemână (două intrări de pornire: nouă / bună) | mediu | OS |
| 3 | Pregătirea textului: tăierea în simboluri, amestecul, ferestrele, pachetul | Kronos | la fiecare antrenare | pe TUF merge deja (procesor); lipsește **drumul TUF → stație fără Windows** (fișier mare primit direct în OS) | mediu | Kronos + Laborator + OS |
| 4 | Notele și examenele după antrenare | Kronos | după fiecare antrenare | pe TUF pe procesor, dacă modelul ajunge acolo; în OS: notarea pe placă | mediu | Kronos |
| 5 | Chatul cu Kronos (C-220) | Kronos / Laborator | la cerere | în OS: mersul modelului pe placă pentru răspuns (inferența); până atunci pe TUF | mare | Kronos + Cyber-GPU + OS |

## Ce e deja rezolvat în cod, dar nu e încă pe stick (`cc24ac5`)
| Ce | Unde | Proba |
|---|---|---|
| Scrierea pe stick de 16 ori mai multe date pe comandă (azi ~137 KB/s) | OS P6-740 `c2050f7`, oprită implicit | după noaptea 2 |
| Turele live în orice listă cu `ore-max` (tăcerea din 04:19–05:21) | OS P6-742 `88e72e5` | după noaptea 2 |
| Rânduri „pe parcurs” la `model-pe-stick` | OS P6-742 | după noaptea 2 |
| Mărimea pachetului legăturii citită la turul plăcii (doar citire) | OS P6-745 `3f136f0` + Cyber-GPU `9478559` | un rând `gpu tur` într-o listă următoare |
| Discul de date: cifra de scriere pe stație (~26 MB/s azi) | OS P6-741 | după noaptea 2 |

## Cine nu mai are nevoie de Windows deloc
- **Cyber-GPU:** nimic; rămâne doar fișierul de firmware al plăcii, o dată la o versiune nouă, de pe orice calculator.
- **Laboratorul TUF:** nimic (TUF e pe Ubuntu); singurul drum prin Windows a fost arhiva mutării bibliotecii (30 dec).
- **Antrenarea de referință (cea veche, din Windows):** nu mai e nevoie de ea pentru linia nouă.

## Ordinea propusă de centru
1. Cele patru îndreptări din cod pe stick, cu probă, după noaptea 2 (stick rapid, ture, rânduri pe parcurs, discul).
2. Puntea legată la fiecare pornire a OS-ului (#1) — e pasul care scoate cel mai mult Windows din drum și dă centrului lucru în OS fără cost de API (C-221 C).
3. Drumul TUF → stație direct în OS (#3), apoi notele pe TUF (#4).
4. Pornirea dublă nouă / bună (#2) — abia cu ea stația poate rămâne doar în OS fără risc.
5. Răspunsul modelului pe placă în OS (#5) — cel mai mare; până atunci chatul merge pe TUF.

Surse: `stare/cyber-universe.md`, `stare/laborator-tuf.md`, `stare/kronos.md`, `integrare/cyber-gpu/C-221/raspuns_C-221_AD_drumul_ram_placa.md` §5.
