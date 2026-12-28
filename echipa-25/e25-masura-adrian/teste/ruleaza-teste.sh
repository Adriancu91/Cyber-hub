#!/usr/bin/env bash
# Testele uneltei noteaza.sh, pe FISIERE INVENTATE (cuvinte de umplutura, nu intrebari adevarate).
# Numerele asteptate sunt socotite de mana si scrise aici inaintea rularii.
#   Lista de proba: 8 randuri — 01 S, 02 S, 03 F, 04 F, 05 C, 06 C, 07 J, 08 N  (forma S=2,F=2,C=2,J=1,N=1)
#   Notele: 01 b, 02 j, 03 b, 04 g, 05 g, 06 b, 07 j, 08 b ; raspunsul 05 e gol
#   => bine 4, pe jumatate 2, gresit 2, fara raspuns 1, jumatati de greseala 2*2+2 = 6, greseli 3
#      S 1/1/0, F 1/0/1, C 1/0/1, J 0/1/0, N 1/0/0   (bine/jumatate/gresit)
set -uo pipefail
export LC_ALL=C
AICI="$(cd "$(dirname "$0")" && pwd)"; U="$AICI/../noteaza.sh"
D="$(mktemp -d)"; trap 'rm -rf "$D"' EXIT
F="S=2,F=2,C=2,J=1,N=1"
bune=0; rele=0
ok()  { bune=$((bune+1)); echo "  bine   : $1"; }
rau() { rele=$((rele+1)); echo "  GRESIT : $1"; }
merge()  { local n="$1"; shift; if "$@" >"$D/out" 2>"$D/err"; then ok "$n"; else rau "$n (a refuzat: $(head -1 "$D/err"))"; fi; }
refuza() { local n="$1" cuv="$2"; shift 2; if "$@" >"$D/out" 2>"$D/err"; then rau "$n (trebuia refuzat)"; elif grep -q -- "$cuv" "$D/err"; then ok "$n"; else rau "$n (refuzat, dar fara «$cuv»: $(head -1 "$D/err"))"; fi; }
egal()   { if [ "$2" = "$3" ]; then ok "$1"; else rau "$1: asteptat «$2», iesit «$3»"; fi; }

printf '%s\n' '# lista de proba, inventata' '01 S umplutura alfa unu' '02 S umplutura alfa doi' '03 F umplutura beta unu' \
  '04 F umplutura beta doi' '' '05 C umplutura gama unu' '06 C umplutura gama doi' '07 J umplutura delta unu' '08 N umplutura epsilon unu' > "$D/lista-proba-01.txt"
printf '%s\n' '01 iesire zeta 1' '02 iesire zeta 2' '03 iesire zeta 3' '04 iesire zeta 4' '05' '06 iesire zeta 6' '07 iesire zeta 7' '08 iesire zeta 8' > "$D/raspunsuri-t1.txt"
printf '%s\n' '# note' '01 b' '02 j' '03 b' '04 g' '05 g' '06 b' '07 j' '08 b' > "$D/note-t1.txt"
Q="$D/lista-proba-01.txt"; R="$D/raspunsuri-t1.txt"; N="$D/note-t1.txt"

echo "1. Numaratoarea obisnuita"
merge "ruleaza" "$U" numara --rulare t1 --data 2026-12-28 --forma "$F" --tabel "$D/RULARI.md" --iesire "$D/n1.json" "$Q" "$R" "$N"
SHA16="$(grep -o '"sha256_lista": "[0-9a-f]*' "$D/n1.json" | sed 's/.*"//' | cut -c1-16)"
egal "total"        '  "total": {"bine": 4, "jumatate": 2, "gresit": 2},' "$(grep '"total"' "$D/n1.json")"
egal "fara raspuns" '  "fara_raspuns": 1,' "$(grep '"fara_raspuns"' "$D/n1.json")"
egal "jumatati"     '  "jumatati_de_greseala": 6,' "$(grep '"jumatati_de_greseala"' "$D/n1.json")"
egal "felul S"      '    "S": {"intrebari": 2, "bine": 1, "jumatate": 1, "gresit": 0},' "$(grep '"S":' "$D/n1.json")"
egal "felul F"      '    "F": {"intrebari": 2, "bine": 1, "jumatate": 0, "gresit": 1},' "$(grep '"F":' "$D/n1.json")"
egal "felul C"      '    "C": {"intrebari": 2, "bine": 1, "jumatate": 0, "gresit": 1},' "$(grep '"C":' "$D/n1.json")"
egal "felul J"      '    "J": {"intrebari": 1, "bine": 0, "jumatate": 1, "gresit": 0},' "$(grep '"J":' "$D/n1.json")"
egal "felul N"      '    "N": {"intrebari": 1, "bine": 1, "jumatate": 0, "gresit": 0}' "$(grep '"N":' "$D/n1.json")"
egal "randul de tabel" "| t1 | 2026-12-28 | lista-proba-01 | c1 | 4 | 2 | 2 | 1 | 3 | 1/1/0 | 1/0/1 | 1/0/1 | 0/1/0 | 1/0/0 | $SHA16 |" "$(tail -1 "$D/RULARI.md")"
egal "amprenta are 16 semne" 16 "${#SHA16}"
if command -v jq >/dev/null 2>&1; then egal "JSON valid (jq)" 8 "$(jq .intrebari "$D/n1.json")"; fi
if grep -q -e umplutura -e zeta "$D/n1.json" "$D/RULARI.md"; then rau "iesirile contin text din intrebari/raspunsuri"; else ok "iesirile au doar numere (niciun cuvant din intrebari sau raspunsuri)"; fi

echo "2. Fisiere salvate din Windows (rand \\r\\n, semn de inceput), litere mari, numere fara zero"
for f in lista-proba-01 raspunsuri-t1; do printf '\357\273\277' > "$D/w-$f.txt"; sed 's/$/\r/' "$D/$f.txt" >> "$D/w-$f.txt"; done
printf '\357\273\277' > "$D/w-note.txt"; printf '%s\r\n' '1 B' '2 J' '3 B' '4 G' '5 G' '6 B' '7 J' '8 B' >> "$D/w-note.txt"
merge "ruleaza" "$U" numara --rulare t2 --data 2026-12-28 --lista lista-proba-01 --forma "$F" --tabel "$D/RULARI.md" --iesire "$D/n2.json" "$D/w-lista-proba-01.txt" "$D/w-raspunsuri-t1.txt" "$D/w-note.txt"
egal "aceleasi numere" "$(grep -e total -e pe_fel -A6 "$D/n1.json" | grep -v sha)" "$(grep -e total -e pe_fel -A6 "$D/n2.json" | grep -v sha)"
egal "aceeasi amprenta a listei" "$(grep sha256_lista "$D/n1.json")" "$(grep sha256_lista "$D/n2.json")"

echo "3. Raspunsuri in forma Întrebare: / Răspuns:"
{ for k in 1 2 3 4 5 6 7 8; do sed -n "/^0$k /p" "$Q" | sed 's/^0[0-9] [SFCJN] /Întrebare: /'; if [ $k = 5 ]; then echo 'Răspuns:'; else echo "Răspuns: iesire zeta $k"; fi; echo; done; } > "$D/dialog.txt"
merge "ruleaza" "$U" numara --rulare t3 --data 2026-12-28 --forma "$F" --iesire "$D/n3.json" "$Q" "$D/dialog.txt" "$N"
egal "aceleasi numere" "$(grep -e '"total"' -e fara_raspuns "$D/n1.json")" "$(grep -e '"total"' -e fara_raspuns "$D/n3.json")"
sed '0,/umplutura alfa doi/s//umplutura alfa trei/' "$D/dialog.txt" > "$D/dialog-alt.txt"
refuza "intrebare alta decat in lista" "nu e aceeasi" "$U" numara --rulare t3b --forma "$F" --iesire "$D/x.json" "$Q" "$D/dialog-alt.txt" "$N"

echo "4. Jumatatea de greseala"
sed 's/^08 b/08 j/' "$N" > "$D/note-t4.txt"
merge "ruleaza" "$U" numara --rulare t4 --data 2026-12-28 --forma "$F" --iesire "$D/n4.json" "$Q" "$R" "$D/note-t4.txt"
egal "greseli 3,5 in rand" "3,5" "$(tail -1 "$D/out" | awk -F'|' '{gsub(/ /,"",$10); print $10}')"

echo "5. Refuzuri"
rm -f "$D/x.json"
sed '/^04 /d' "$N" > "$D/n-lipsa.txt";          refuza "nota lipsa"            "lipsesc notele pentru intrebarile: 4" "$U" numara --rulare r1 --forma "$F" --iesire "$D/x.json" "$Q" "$R" "$D/n-lipsa.txt"
sed 's/^04 g/04 /' "$N" > "$D/n-gol.txt";       refuza "numar fara litera"     "fara litera la intrebarile: 4" "$U" numara --rulare r2 --forma "$F" --iesire "$D/x.json" "$Q" "$R" "$D/n-gol.txt"
sed 's/^04 g/04 x/' "$N" > "$D/n-x.txt";        refuza "litera necunoscuta"    "litera b, g sau j" "$U" numara --rulare r3 --forma "$F" --iesire "$D/x.json" "$Q" "$R" "$D/n-x.txt"
{ cat "$N"; echo '04 b'; } > "$D/n-dublu.txt";  refuza "nota dublata"          "are deja o nota" "$U" numara --rulare r4 --forma "$F" --iesire "$D/x.json" "$Q" "$R" "$D/n-dublu.txt"
{ cat "$N"; echo '09 b'; } > "$D/n-plus.txt";   refuza "nota in afara listei"  "nu e in lista" "$U" numara --rulare r5 --forma "$F" --iesire "$D/x.json" "$Q" "$R" "$D/n-plus.txt"
sed '$d' "$R" > "$D/r-scurt.txt";               refuza "raspuns lipsa"         "are 7 raspunsuri" "$U" numara --rulare r6 --forma "$F" --iesire "$D/x.json" "$Q" "$D/r-scurt.txt" "$N"
refuza "forma regulii (10 din fiecare) pe lista de 8" "regula cere 10" "$U" numara --rulare r7 --iesire "$D/x.json" "$Q" "$R" "$N"
sed 's/^03 F/03 X/' "$Q" > "$D/q-fel.txt";      refuza "fel necunoscut"        "numar litera intrebare" "$U" numara --rulare r8 --forma "$F" --iesire "$D/x.json" "$D/q-fel.txt" "$R" "$N"
sed '/^03 /d' "$Q" > "$D/q-gol.txt";            refuza "numar sarit in lista"  "dar ar trebui 03" "$U" numara --rulare r9 --forma "$F" --iesire "$D/x.json" "$D/q-gol.txt" "$R" "$N"
refuza "nume de rulare cu semne nepotrivite" "rulare" "$U" numara --rulare 'a b"c' --forma "$F" --iesire "$D/x.json" "$Q" "$R" "$N"
if [ -e "$D/x.json" ]; then rau "la refuz s-a scris totusi un fisier"; else ok "la refuz nu se scrie nimic"; fi

echo "6. Paza tabelului"
randuri="$(wc -l < "$D/RULARI.md")"
refuza "aceeasi rulare de doua ori" "deja in" "$U" numara --rulare t1 --forma "$F" --tabel "$D/RULARI.md" --iesire "$D/x.json" "$Q" "$R" "$N"
mkdir "$D/alt"; sed 's/umplutura beta doi/umplutura beta doi./' "$Q" > "$D/alt/lista-proba-01.txt"
refuza "lista schimbata (un punct in plus)" "nu mai e aceeasi" "$U" numara --rulare t9 --forma "$F" --tabel "$D/RULARI.md" --iesire "$D/x.json" "$D/alt/lista-proba-01.txt" "$R" "$N"
egal "tabelul a ramas neatins" "$randuri" "$(wc -l < "$D/RULARI.md")"
cp "$D/alt/lista-proba-01.txt" "$D/lista-proba-02.txt"
merge "lista noua, cu nume nou, e primita" "$U" numara --rulare t10 --data 2026-12-28 --forma "$F" --tabel "$D/RULARI.md" --iesire "$D/n10.json" "$D/lista-proba-02.txt" "$R" "$N"

echo "7. Pregatirea foilor"
mkdir "$D/foi"
merge "ruleaza" "$U" pregateste --rulare t1 --forma "$F" "$Q" "$R" "$D/foi"
egal "fisierul de note are 8 numere" 8 "$(grep -c '^[0-9][0-9] $' "$D/foi/note-t1.txt")"
egal "foaia de citit are 8 perechi" 8 "$(grep -c '^Răspuns:' "$D/foi/masura-t1-de-citit.txt")"
refuza "nu sterge un fisier de note care exista" "exista deja" "$U" pregateste --rulare t1 --forma "$F" "$Q" "$R" "$D/foi"
refuza "notele necompletate nu se numara" "fara litera" "$U" numara --rulare t11 --forma "$F" --iesire "$D/x.json" "$Q" "$R" "$D/foi/note-t1.txt"

echo "7b. Paze marunte"
sed 's/^\(0[0-9]\) \([SFCJN]\) /\1 \L\2 /' "$Q" > "$D/q-mici.txt"
merge "litera felului scrisa mic e primita" "$U" numara --rulare t12 --data 2026-12-28 --lista lista-proba-01 --forma "$F" --iesire "$D/n12.json" "$D/q-mici.txt" "$R" "$N"
egal "si da aceeasi amprenta a listei" "$(grep sha256_lista "$D/n1.json")" "$(grep sha256_lista "$D/n12.json")"
refuza "nu scrie peste un numaratori.json care exista" "exista deja" "$U" numara --rulare t13 --forma "$F" --iesire "$D/n1.json" "$Q" "$R" "$N"
cp "$Q" "$D/q-copie.txt"
refuza "tabelul nu poate fi fisierul de intrebari" "nu poate fi" "$U" numara --rulare t14 --forma "$F" --tabel "$D/q-copie.txt" --iesire "$D/x.json" "$D/q-copie.txt" "$R" "$N"
egal "fisierul de intrebari a ramas neatins" "$(sha256sum < "$Q")" "$(sha256sum < "$D/q-copie.txt")"

echo "8. Forma adevarata a regulii: 50 de randuri, cate 10 din fiecare fel (fara --forma)"
#   Note: g la 01–05 (felul S), j la 11–14 (felul F), restul b => bine 41, jumatate 4, gresit 5, jumatati 2*5+4 = 14, greseli 7
: > "$D/lista-proba-50.txt"; : > "$D/r50.txt"; : > "$D/n50.txt"
for k in $(seq 1 50); do
  kk=$(printf '%02d' "$k"); fel=$(echo SFCJN | cut -c$(( (k-1)/10 + 1 )))
  echo "$kk $fel umplutura rand $kk" >> "$D/lista-proba-50.txt"; echo "$kk iesire zeta $kk" >> "$D/r50.txt"
  if [ "$k" -le 5 ]; then l=g; elif [ "$k" -ge 11 ] && [ "$k" -le 14 ]; then l=j; else l=b; fi; echo "$kk $l" >> "$D/n50.txt"
done
merge "ruleaza" "$U" numara --rulare t50 --data 2026-12-28 --iesire "$D/n50.json" "$D/lista-proba-50.txt" "$D/r50.txt" "$D/n50.txt"
egal "total" '  "total": {"bine": 41, "jumatate": 4, "gresit": 5},' "$(grep '"total"' "$D/n50.json")"
egal "felul S" '    "S": {"intrebari": 10, "bine": 5, "jumatate": 0, "gresit": 5},' "$(grep '"S":' "$D/n50.json")"
egal "felul F" '    "F": {"intrebari": 10, "bine": 6, "jumatate": 4, "gresit": 0},' "$(grep '"F":' "$D/n50.json")"
egal "greseli 7 in rand" "7" "$(tail -1 "$D/out" | awk -F'|' '{gsub(/ /,"",$10); print $10}')"

echo
echo "TESTE: $bune bune, $rele gresite"
[ "$rele" -eq 0 ]
