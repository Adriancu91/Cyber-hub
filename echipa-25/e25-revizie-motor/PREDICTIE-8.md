# Predicția pentru proba-jucărie Q8-COL (scrisă 24 dec 2026, 13:37, ÎNAINTEA rulării; nu se schimbă)

**Ce măsor (SIMULARE pe procesor, numere aleatoare, nu text, nu model):** gradientul unei matrice dW = dYᵀ·X peste 24 de ferestre × 512 simboluri
(12.288 de rânduri), adunat pe micro-loturi ca în motor: fiecare micro-lot își rotunjește dY și X la int8 cu **o scară pe coloană, peste rândurile
micro-lotului lui** (ca `q8_train.rs`, `job_launches_into`, ramura `Product::Dw`). Compar eroarea relativă (norma Frobenius) față de produsul exact în f64:
- 6 × 4 (4 micro-loturi de 3.072 de rânduri: A2, noaptea 1) · 3 × 8 (8 micro-loturi de 1.536: brațul B) · 12 × 2 (2 de 6.144: forma lui Kronos, doar ca reper).
- Două feluri de date: normale (Gauss) și cu cozi grele (Student cu 3 grade, ca activările cu valori mari rare).

**Predicția:**
1. Eroarea relativă e de ordinul **1–3 %** la Gauss pentru toate formele.
2. La 3 × 8 eroarea e **mai mică** decât la 6 × 4: cu **3–6 %** (relativ) la Gauss, cu **10–25 %** la cozi grele (maximul pe coloană crește mai încet peste mai puține rânduri).
3. Diferența dintre forme e mult mai mică decât eroarea însăși: nu schimbă ordinul de mărime.
Pragul de „contează”: dacă 3 × 8 față de 6 × 4 diferă cu **peste 10 %** la Gauss, o scriu ca diferență de rețetă care trebuie notată la comparația B / A2.
