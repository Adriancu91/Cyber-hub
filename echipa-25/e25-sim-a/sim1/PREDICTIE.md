# SIM-1 · Harta greutății — PREDICȚIE (scrisă înaintea oricărei rulări, 23 dec 2026, ~18:05)

SIMULARE pe procesor (2 nuclee), model mic. Nu spune nimic despre placă sau despre Kronos.

## Ce se rulează (fixat acum, nu se schimbă după cifre)
- Text: Wikipedia în română, 8,0 MB antrenare (2.070 articole, 2,59 mil. simboluri), 0,5 MB probă nevăzută (133 articole, alte articole). Manifest: `date/MANIFEST.json`.
- Model: 4 × 256, 4 capete, fereastră 128, vocabular 4.096 (din textul de antrenare), 4,24 mil. parametri.
- Lot 16 ferestre; AdamW (0,9 / 0,95, wd 0,1), încălzire 100 de pași, apoi rata **constantă** 1e-3, tăiere gradient 1,0.
  De ce constantă: proba întreabă „la ce pas ajunge brațul la nota finală a lui B0”; cu rată care scade spre final, notele de la mijloc n-ar fi comparabile cu cea de la capăt.
- **Bugetul: 3.000 de pași-echivalenți** pentru fiecare braț. L-am ales din viteza măsurată (0,26 s/pas), ca un braț să încapă în ~14 minute (limita e 20). Asta e „limita scrisă dinainte”. Dacă B0 nu s-a aplatizat până atunci (nota scade cu mai mult de 1 % în ultimele 20 % din buget), scriu asta în rezultat ca limită a probei, nu schimb bugetul.
- Harta: 2.000 de bucăți egale din șirul de antrenare (~1.300 simboluri fiecare); la fiecare 500 de pași, o fereastră la întâmplare din fiecare bucată; probabilitatea unei bucăți = 0,8 × pierderea ei / suma + 0,2 / 2.000. O măsurare = 2.000 ferestre × 1/3 = 41,7 pași scăzuți din buget (H1: 5 hărți = 208 pași; H2: 3 hărți = 125 pași).
- Brațe: B0 sămânța 1 și 2; H1 și H2 cu sămânța 1. H2 e identic cu B0-s1 în prima jumătate (aceeași sămânță, aceleași ferestre), deci pornește din starea salvată a lui B0-s1 la pasul 1.500.
- Nota: biți pe octet pe 640 de ferestre fixe din proba nevăzută (82.560 de simboluri), la fiecare 150 de pași-echivalenți.

## Ce cred că iese
- B0 la 100 %: în jur de 1,6–1,9 biți/octet. Cred că **nu se aplatizează** de tot în 3.000 de pași (modelul vede textul de ~2,4 ori).
- Zgomotul între cele două semințe B0: ~0,01 biți/octet.
- Harta: diferența dintre bucăți e mică la pierdere medie pe bucată (cred raport probabilitate max/min între 2 și 4), deci alegerea se schimbă puțin.
- **H1: nu trece pragul.** Cred că ajunge la nota finală a lui B0 abia pe la 95–100 % din buget sau deloc; la 100 % e în zgomot față de B0 (±0,01). Pericol: bucățile „grele” sunt tabele, liste de nume și text străin, care nu ajută proba obișnuită.
- **H2: nu trece pragul,** cel mult un câștig sub zgomot.
- Verdictul pe care îl aștept: „nu ajută în această simulare”. Câștigul ar apărea mai degrabă când textul se repetă de multe ori (ca la conversațiile lui Kronos), nu la ~2,4 treceri.
