# Rețeta `logica-en` L1: manualul de logică *forall x* (P.D. Magnus, v1.40), din sursa LaTeX

Scrisă de sesiunea `biblioteca`, 25 dec 2026, 02:00. Fișa: `rafturi/rationament-fapte.md` §2–§2b. În hub nu e niciun
text din carte: doar adrese, sume și numărători. **Aprobarea e a lui Adrian** (sursă nouă de adus, punctul 7; e mică:
0,35 MB, scrisă de un om înainte de 2023, cu licență citită — intră în aprobarea dinainte propusă de centru la 00:15, dacă
Adrian o dă). **Declararea raftului „gata” e a centrului** (punctul 8).

## Sursa și licența
- **Licența:** CC BY 4.0 — pagina cărții `fecundity.com/logic/` și prefața sursei (`forallx-frontmatter.tex`: „This book
  is offered under a Creative Commons license … Attribution … creativecommons.org/licenses/by/4.0/”, „© 2005– by
  P.D. Magnus”), citite pe 25 dec. Ce cere: numele autorului (P.D. Magnus), titlul, licența, și că textul a fost
  schimbat (marcajul scos). Ultima versiune, 1.40, din 29 dec 2017 (`fecundity.com/logic/version.html`).
- **Regulile site-ului:** `fecundity.com/robots.txt` oprește doar `/codex`, `/maintain`, `/secure` și formularele. Sursa
  se ia din depozitul public `github.com/OpenLogicProject/forallx`, **commitul `b9a872431eb97287fa039103db92a4bf27768b4b`**
  (`master` pe 25 dec, citit cu `git ls-remote`; data lui n-am putut-o citi din sesiune: la aducere, `git log -1`).

## Ce se aduce (doar aceste 9 fișiere, 345.272 o. — MĂSURAT, aduse aici la acel commit, aceleași octeți ca pe `master`)
| fișier | octeți | SHA-256 |
|---|---|---|
| `forallx-frontmatter.tex` (licența; nu intră pe raft) | 1.905 | `933ad05ce9f2da05819639cee0358f98b4614bf1cdf9fddf669473393e8bcd01` |
| `forallx.sty` (macrourile; doar pentru tabel, nu intră pe raft) | 26.363 | `81383a3fe5c8acf447273d35a3420b52d732fd5d8cffcd58b45e4f56658bd1a7` |
| `forallx-ch1-intro.tex` | 25.268 | `ee9c033ae7983e1ec744f2319f720543d75f32021879164550537a06028f7410` |
| `forallx-ch2-sentential.tex` | 45.017 | `10a1af35e979cd4c2ea83e4d47a13923792c2fc4fc8307184cc9a2ee068e20f3` |
| `forallx-ch3-truthtables.tex` | 27.486 | `a5de386c2d66cf54ffd9b83b5e4452103620b60f098de5c4aec90363cf441394` |
| `forallx-ch4-predicate.tex` | 78.830 | `9faf423575fee7ad12c6437514cb26b85799e61c85932bf2f9e1817b690df262` |
| `forallx-ch5-semantics.tex` | 63.985 | `a0d608b446181d3053b98514ff1c8f7b871c74d77aaf26e13d371f0a96490cc9` |
| `forallx-ch6-proofs.tex` | 70.513 | `4ff203b7d54cad96274567c3e8c8f4bf3b44375c661f837f072deae1859ddef6` |
| `forallx-app-notation.tex` | 5.905 | `52b01bbd71fb107eb167ce12ac45aa3574632745328fbd903a62015dd0332124` |
Adresa fiecăruia: `https://raw.githubusercontent.com/OpenLogicProject/forallx/b9a872431eb97287fa039103db92a4bf27768b4b/<fișier>`,
câte o cerere la o secundă. **Ales (criteriu scris înainte de probă):** capitolele 1–6 și anexa de notație; **nu** se aduc
anexa de soluții și fișa-rezumat (chei scurte și tabele, nu text) — ~12 % din octeții cărții.

## Cum se curăță (pe TUF, fără nicio descărcare în plus)
```
cd biblioteca/unelte/latex_text && cargo build --release && cargo test --release
./target/release/latex_text --iesire <biblioteca-kronos>/forallx --min-cuvinte 300 \
  --macrouri ../../retete/logica-en/forallx-macrouri.tsv --medii-afara proof \
  --paragraf-dupa-lista earg,ekey --medii-formula displaymath \
  --sursa forallx-1.40 --licenta "CC BY 4.0, P.D. Magnus, forall x (fecundity.com/logic); marcajul scos" \
  <dosar>/forallx-ch1-intro.tex … <dosar>/forallx-app-notation.tex
```
**Așteptat (MĂSURAT aici, aceleași fișiere; îndreptat 25 dec 03:50 după schimbările din `latex_text`, `rafturi/rationament-fapte.md`
§4d-a — înainte: 39.799):** 7 module, **39.790 de cuvinte**,
6 paragrafe-șablon scoase (R2), 103 medii scoase (demonstrații, tabele), 69 de paragrafe care anunțau o demonstrație
scoase (R5), 4.243 de macrouri desfăcute, 79 de exemple numerotate, 170 de trimiteri rezolvate. Altă cifră → mă uit
înainte de orice. În hub vine doar `numaratori.json`, ca `biblioteca/manifeste/forallx-1.40.json`.

## Proba (citită de mine; `rafturi/rationament-fapte.md` §2b)
Proba 1: 11 / 30 (fără R8). Proba 2: 21 / 30 (R8 cu două greșeli de program). **Proba 3 (sămânța 20261228): 29 / 30
curate**; singurul rest (o formulă mare `displaymath` stricată) e îndreptat prin R4c și verificat. Textul e în engleză,
scris de un om, fără date personale; exercițiile rămân (fără soluții).
