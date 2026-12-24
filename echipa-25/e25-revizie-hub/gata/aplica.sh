#!/usr/bin/env bash
# Runda a patra a reviziei hub-ului (e25-revizie-hub, 24 dec 2026): pune părțile 1–3 cu o singură comandă.
# Se rulează din rădăcina hub-ului:  bash echipa-25/e25-revizie-hub/gata/aplica.sh [--fara-4]
# Face trei commituri (REGULI §9: întâi copiile întregi, apoi versiunile scurte; apoi partea 4, propunerile rămase).
# Cu --fara-4 se opresc după al doilea. Nu împinge: `git push` îl dai tu.
# Se oprește la prima problemă; nimic nu se șterge.
set -euo pipefail
G=echipa-25/e25-revizie-hub/gata
A=arhiva/2026-12-24
[ -f COMENZI.md ] && [ -d "$G" ] || { echo "Rulează din rădăcina hub-ului."; exit 1; }
FARA4=0; [ "${1:-}" = "--fara-4" ] && FARA4=1
[ -z "$(git status --porcelain -- COMENZI.md ACUM.md placa/COADA.md laborator-tuf/COADA-UNELTE.md RESURSE.md PROIECTE.md README.md PANOU.md PLAN-15DEC.md REGULI.md DECIZII.md PLAN-OS.md placa/GHID_OPUS.md in-lucru/README.md posta/centru.md posta/kronos-exec.md centru/PREDARE.md idei arhiva/idei $A)" ] \
  || { echo "Fișierele au schimbări necomise: întâi commit sau git stash."; exit 1; }

# Formele pe care le-am citit (24 dec 07:50). Dacă s-au schimbat, ACUM / „Acum” nu se pun (le refac pe forma nouă).
ACUM_BAZA=3c1b469c4f94bb91060a5bcc6e0969afd2e1dbecf5041952b25fd91bfba6be06
PLACA_ACUM_BAZA=c739cfcd0008f53cc4819d714d2ad0a1179e2019bd4cc2b7fb3e3f3464b724f2
acum_ok=1; [ "$(sha256sum ACUM.md | cut -d' ' -f1)" = "$ACUM_BAZA" ] || { acum_ok=0; echo "ATENȚIE: ACUM.md s-a schimbat după 07:50 — nu-l înlocuiesc."; }
placa_sha=$(python3 -c "
import hashlib;t=open('placa/COADA.md',encoding='utf-8').read();i=t.index('## Acum');j=t.index('## Jurnalul plăcii')
print(hashlib.sha256(t[i:j].encode()).hexdigest())")
placa_ok=1; [ "$placa_sha" = "$PLACA_ACUM_BAZA" ] || { placa_ok=0; echo "ATENȚIE: „Acum” din placa/COADA.md s-a schimbat — nu-l înlocuiesc."; }

echo "== 1. copiile întregi în $A"
mkdir -p "$A"
for p in COMENZI.md:COMENZI.md laborator-tuf/COADA-UNELTE.md:COADA-UNELTE.md ACUM.md:ACUM.md placa/COADA.md:placa-COADA.md; do
  src=${p%%:*}; dst=$A/${p##*:}
  if [ -e "$dst" ]; then cmp -s "$src" "$dst" || { echo "$dst există și e altul: mă opresc."; exit 1; }
  else cp -p "$src" "$dst"; fi
  cmp "$src" "$dst" && echo "  $src → $dst (identic la octet)"
done
git add "$A"
git commit -q -m "centru: arhiva 24 dec - copii intregi COMENZI, COADA-UNELTE, ACUM, placa/COADA (REGULI 9; propunerea e25-revizie-hub)"

echo "== 2. versiunile scurte"
python3 $G/scurteaza_comenzi.py --aplica | tail -3
python3 $G/scurteaza_coada_unelte.py --aplica | tail -2
if [ $acum_ok = 1 ]; then cp $G/ACUM.md ACUM.md; echo "  ACUM.md pus din $G/ACUM.md"; fi
if [ $placa_ok = 1 ]; then python3 - "$G/placa-COADA-acum.md" <<'PY'
import sys
t=open('placa/COADA.md',encoding='utf-8').read(); nou=open(sys.argv[1],encoding='utf-8').read()
i=t.index('## Acum'); j=t.index('## Jurnalul plăcii')
open('placa/COADA.md','w',encoding='utf-8').write(t[:i]+nou.rstrip('\n')+'\n\n'+t[j:])
print('  „Acum” din placa/COADA.md înlocuit')
PY
fi

echo "== 3. verificarea"
python3 $G/scurteaza_comenzi.py --verifica
python3 $G/scurteaza_coada_unelte.py --verifica
wc -c COMENZI.md; wc -l laborator-tuf/COADA-UNELTE.md ACUM.md placa/COADA.md
git add COMENZI.md laborator-tuf/COADA-UNELTE.md ACUM.md placa/COADA.md "$A"
git commit -q -m "centru: COMENZI sub 80 KB, COADA-UNELTE sub 100 de randuri, ACUM si placa/COADA la zi (propunerea e25-revizie-hub, gata/CITESTE.md)"
if [ $FARA4 = 0 ]; then
  echo "== 4. propunerile rămase (partea 4)"
  python3 $G/propuneri.py --aplica
  git add -A -- RESURSE.md PROIECTE.md README.md PANOU.md PLAN-15DEC.md REGULI.md DECIZII.md PLAN-OS.md placa/GHID_OPUS.md in-lucru/README.md posta/centru.md posta/kronos-exec.md centru/PREDARE.md idei arhiva/idei COMENZI.md "$A"
  git commit -q -m "centru: propunerile ramase ale reviziei hub-ului (1.4, 1.6, 1.7, 1.10-1.12, 2.9, 3.3, 3.5, 4.1, 4.2, 4.5; e25-revizie-hub, gata/CITESTE.md)"
fi
git log --oneline -3
echo "Gata. Verifică cu ochii: git show --stat HEAD~1 HEAD; apoi git push."
