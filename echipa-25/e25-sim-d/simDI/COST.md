# SIM-DI „Dicționarul la ieșire” (fișa `idei/2026-12-25-adrian-tokenizare-cuantizare-fuziune.md` §5) — NERULAT: cât ar costa (2026-12-25 19:45)

Nota centrului (25 dec 18:30): „SIM-DI doar cu modelul 6 × 384 dacă îl ai deja antrenat (altfel spune cât costă și aștepți)”.
**Nu-l am.** Modelele 6 × 384 din „Memoria numărată” (pașii 1–2) au fost antrenate în altă parte și nu sunt în hub (un model 6 × 384 are 12,3 M
parametri, ~49 MB pe 32 de biți: peste limita de 1 MB a hub-ului, deci nici n-ar putea trece de la o sesiune la alta). Mașina mea e nouă la fiecare sesiune.

## Cât ar costa (SOCOTEALĂ, nemăsurată pe 6 × 384)
- Antrenarea liniei de bază 6 × 384 ca în „Memoria numărată” pasul 1 (4.000 de pași): acolo 0,75 s pe pas (RAPORT-PASUL-1). Aici, pe 2 nuclee, S6 la d = 256
  merge cu 0,62 s pe pas; la d = 384 blocurile cer ~2,25 × calculul și capul ~1,5 × → **~1,2–1,4 s pe pas, ~80–95 de minute pe sămânță**.
- Regula zgomotului (2 semințe pentru linia de bază) → **~3 ore de antrenare**, toate în aceeași sesiune (modelul nu poate fi salvat în hub).
  Asta calcă regula „bucăți de cel mult 20 de minute cu rezultatul în hub” — ar trebui o excepție a centrului (sau o singură sămânță, cu zgomotul luat din RAPORT-PASUL-1: 0,28 %).
- Arborele cuvintelor: dicționarul ortografic rospell (LGPL 2.1 / MPL 1.1) și UniMorph (CC BY-SA 3.0), deja citite și folosite la SIM-RSF-0 → ~20 de minute
  (arborele pe simbolurile BPE, apoi nota cu arborele pornit la câteva ε, alese pe o bucată de reglaj, nu pe probă).
- **Total: ~3,5 ore de procesor într-o singură sesiune.**

## A doua condiție a fișei
Fișa cere „≥ 1 % în plus peste tabelul numărat”. Kronos a închis S240 („memoria numărată NU se pornește”, `jurnal/kronos.md`, 25 dec 12:20), deci tabelul
nu va sta lângă model. Nu știu dacă a doua condiție rămâne (atunci trebuie refăcut și tabelul numărat, încă ~30 de minute) sau cade. **Aștept centrul.**
