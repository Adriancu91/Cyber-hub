# Cheia de semnare a actualizărilor — pașii lui Adrian pe TUF (C-203 p. 3, C-205)

Doar Adrian face cheia. Niciun agent nu o vede. Durează 2 minute.
**FĂCUTĂ de Adrian (22 dec ~10:10).** Partea publică: `wip/tuf-cheie-publica` (`7fee3c4`). Pașii de mai jos rămân pentru o cheie nouă (`din-hartie` reface aceeași cheie).

1. Pe TUF, deschide un terminal și scrie:
   ```
   cd ~/proiecte/cyber-universe && tools/cheie-actualizari.py nou
   ```
2. Pe ecran apar 64 de caractere (16 grupe de câte 4). **Copiază-le de mână pe hârtie.**
   Hârtia se ține ascunsă. Cu ea se poate reface cheia dacă se pierde.
3. Apasă **Enter**. Ecranul se curăță.
4. Spune „gata” în sesiunea Laborator TUF.

După „gata”, laboratorul pune în repo **doar partea publică** (`boot/initrd/etc/cheie-actualizari.pub`), pe o ramură `wip/tuf-*`.
Sesiunea OS o unește în `main`. Partea secretă stă doar în GitHub (secretul `CHEIE_SEMNARE_ACTUALIZARI`) și pe hârtie.

Dacă apare „gh secret set a esuat”: nu s-a schimbat nimic. Spune laboratorului.
