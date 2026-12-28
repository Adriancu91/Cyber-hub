# „Mai avem loc pentru un model mai mare?” — rezumat pentru Adrian (centrul, 28 dec 17:11)

Cererea: Adrian, 28 dec 15:22 (`DECIZII.md`, comanda C-215 partea C). **Doar socoteală pe hârtie: nimic măsurat pe placă, nimic schimbat în noaptea de 5 ianuarie.**
Sursele: `echipa-25/e25-revizie-motor/MAI-MARE.md` (memoria și pașii), `integrare/cyber-gpu/C-215/studiu_C-215_mai_mare_cyber-gpu.md` (verificarea: aceleași cifre, la cel mult 2 MiB, pe 12 forme), `integrare/kronos/C-215/studiu_C-215_mai_mare_kronos.md` (textul).

## Răspunsul scurt
**Loc pe placă mai este. Text nu.** Peste ~20 de straturi, frâna nu mai e placa, ci textul — mai ales cel românesc.

## Placa de azi (8 GB)
| Mărimea | Greutăți | Încape? | Pași pe noapte |
|---|---|---|---|
| 12 straturi (noaptea 2) | 98 mil. | da | ~119.500 |
| **16 straturi (linia nouă)** | 126 mil. | da, probat pe placă în faza rapidă | ~93.600 |
| 20 de straturi | 155 mil. | da, cu loturi mai mici (pas cu ~15 % mai lent) | ~73.600 |
| 24 de straturi | 183 mil. | da, cu marjă mică — întâi o probă | ~62.400 |
| 28 de straturi și peste; mai lat | 211 mil. + | nu | — |

## O placă nouă
- **24 GB:** încape tot ce s-a cerut, până la 420 de milioane de greutăți; plafonul de memorie e pe la 560 de milioane.
- **48 GB:** pentru mărimile cerute nu aduce nimic față de 24 GB; plafonul urcă spre 1,16 miliarde.
- **Mai mare = mai puțini pași pe noapte** (cel mai mare cerut: ~34.400–43.800 pe noapte).
- **Placa nouă se simte doar pe jumătate:** în faza rapidă procesorul ține ~76 % din pas. Acolo e de lucrat înainte.

## Textul (regula lui Kronos, împrumutată din literatură, neprobată la noi)
- Fiecare greutate vrea ~20 de simboluri văzute, din text citit de cel mult ~4 ori.
- **16 straturi cere ~0,63 miliarde de simboluri unice; avem ~0,6–0,7 miliarde doar cu felia de cărți pentru copii.** Suntem la limită.
- 24 de straturi ar cere ~0,92 miliarde, iar româna ar scădea sub un sfert din amestec.
- 420 de milioane de greutăți ar cere ~2,1 miliarde: **de 3–10 ori mai mult text decât avem.** Pe textul de azi ar învăța pe de rost.

## Ai avut dreptate: lucrurile puse deoparte încep să conteze la mărime
- **„Fără `acc`”** (deja scris, oprit implicit): eliberează 4 octeți pe greutate — singur face 20 de straturi să încapă cu lotul rapid, la limită.
- **„Refac în loc să țin”:** la 20 de straturi ține lotul rapid → ~8 % mai iute.
- **„Adam pe 16 biți”:** încă 4 octeți pe greutate, dar schimbă cifrele învățării — cere probă și „da” separat.
- **Lotul 12 × 2:** închis pe 8 GB, pe 24 GB ar da ~8 % la pas.
- **Starea AdamW în RAM:** ar deschide 28–32 de straturi pe 8 GB, cu pasul +38 %.
- Nu se redeschid: harta greutății, ieșirea ieftină, stiva / rampa — au picat pe criteriul lor, nu din lipsă de mărime.

## Ordinea propusă (nimic hotărât)
1. Linia de 16 straturi, de pe 5 ianuarie.
2. Trei măsurători pe ea: numărătoarea adevărată a textului, semnul „pe de rost”, curba pe text repetat.
3. Abia apoi, dacă textul ajunge: propunere pentru 20 sau 24 de straturi pe placa de azi, cu „da”-ul lui Adrian.
4. Placa de 24 GB are rost pentru Kronos când avem de câteva ori mai mult text bun; până atunci ajută doar la viteză.

## Ce oprește azi o mărime mai mare în cod
OS-ul primește doar 12 sau 16 straturi; biblioteca plăcii cel mult 24, doar la lățimea de azi. Refuzurile sunt curate. Lărgirea cere hotărârea lui Kronos și „da”-ul lui Adrian.
