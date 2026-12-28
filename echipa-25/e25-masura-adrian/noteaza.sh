#!/usr/bin/env bash
# noteaza — numara notele lui Adrian la „lista fixa de intrebari” (vezi REGULA.md).
# Scris de noi, de la zero (e25-masura-adrian, 28 dec 2026). Doar bash + awk + sha256sum; fara alte programe.
# Nu judeca nimic: doar verifica forma fisierelor si numara literele puse de om.
#
#   noteaza.sh pregateste --rulare NUME [--forma ...] INTREBARI RASPUNSURI DOSAR
#       -> DOSAR/masura-NUME-de-citit.txt (intrebare + raspuns, de citit) si DOSAR/note-NUME.txt (de completat)
#   noteaza.sh numara --rulare NUME [--data AAAA-LL-ZZ] [--conditii c1] [--lista NUME] [--forma ...]
#                     [--tabel RULARI.md] [--iesire numaratori.json] INTREBARI RASPUNSURI NOTE
#       -> numaratori.json (doar numere) + un rand in tabelul rularilor
#
# Forma implicita (REGULA.md §2): S=10,F=10,C=10,J=10,N=10.
set -euo pipefail
export LC_ALL=C

moare() { echo "noteaza: $*" >&2; exit 1; }

sha() { # amprenta SHA-256 a ce vine pe intrare
  if command -v sha256sum >/dev/null 2>&1; then sha256sum | cut -d' ' -f1
  elif command -v shasum >/dev/null 2>&1; then shasum -a 256 | cut -d' ' -f1
  else moare "lipseste programul sha256sum"; fi
}

# Un singur program awk, cu mai multe moduri (variabila «mod»):
#   canon  : INTREBARI                  -> lista in forma curata (pentru amprenta)
#   sablon : INTREBARI                  -> fisierul de note, gol
#   citit  : INTREBARI RASPUNSURI       -> foaia de citit
#   json   : INTREBARI RASPUNSURI NOTE  -> numaratori.json
#   rand   : INTREBARI RASPUNSURI NOTE  -> randul de tabel
# Mesajele de eroare dau doar numere de randuri, niciodata textul intrebarilor.
read -r -d '' AWK <<'EOF' || true
function err(m) { print "noteaza: " m > "/dev/stderr"; nerr++ }
function trim(s) { sub(/^[ \t]+/, "", s); sub(/[ \t]+$/, "", s); return s }
function doua(n) { return (n < 10 ? "0" n : "" n) }
function nr(x) { return (x == "" ? 0 : x + 0) }
function jum(j, g,   d) { d = 2 * g + j; return (d % 2 == 0 ? (d / 2) "" : int(d / 2) ",5") }
FNR == 1 { fi++; sub(/^\357\273\277/, "") }
{ sub(/\r$/, "") }
fi == 1 {
  if ($0 ~ /^[ \t]*$/ || $0 ~ /^#/) next
  if ($0 !~ /^[0-9][0-9]*[ \t]+[SFCJNsfcjn][ \t]+[^ \t]/) {
    err(F1 ", randul " FNR ": nu are forma «numar litera intrebare» (litera: S, F, C, J sau N)"); next
  }
  nq++
  num = $0; sub(/[ \t].*$/, "", num)
  rest = $0; sub(/^[0-9]+[ \t]+/, "", rest)
  qfel[nq] = toupper(substr(rest, 1, 1)); qtxt[nq] = trim(substr(rest, 2)); nfel[qfel[nq]]++
  if (num + 0 != nq) err(F1 ", randul " FNR ": are numarul " num ", dar ar trebui " doua(nq))
  next
}
fi == 2 { al[++nal] = $0; next }
fi == 3 { nl[++nnl] = $0; next }
END {
  feluri = "SFCJN"
  # --- forma listei (cate intrebari din fiecare fel) ---
  if (nq == 0) err(F1 ": nu am gasit nicio intrebare")
  np = split(forma, p, ",")
  for (i = 1; i <= np; i++) { split(p[i], kv, "="); cere[kv[1]] = kv[2] + 0 }
  for (i = 1; i <= 5; i++) { f = substr(feluri, i, 1)
    if (nr(nfel[f]) != nr(cere[f])) err(F1 ": felul " f " are " nr(nfel[f]) " intrebari, regula cere " nr(cere[f]))
  }
  if (mod == "canon") {
    if (nerr) exit 1
    for (k = 1; k <= nq; k++) print doua(k) " " qfel[k] " " qtxt[k]
    exit 0
  }
  if (mod == "sablon") {
    if (nerr) exit 1
    print "# Notele lui Adrian. Dupa fiecare numar scrie o litera: b = bine, g = gresit, j = pe jumatate."
    for (k = 1; k <= nq; k++) print doua(k) " "
    exit 0
  }
  # --- raspunsurile ---
  dialog = 0
  for (i = 1; i <= nal; i++) if (al[i] ~ /^Întrebare:/) { dialog = 1; break }
  na = 0
  if (dialog) {
    inans = 0
    for (i = 1; i <= nal; i++) { s = al[i]
      if (s ~ /^Întrebare:/) {
        na++; are[na] = 0; inans = 0
        if (na <= nq && trim(substr(s, length("Întrebare:") + 1)) != qtxt[na])
          err(F2 ", randul " i ": intrebarea a " na "-a nu e aceeasi cu cea din lista")
      } else if (s ~ /^Răspuns:/) {
        if (na == 0 || are[na]) err(F2 ", randul " i ": «Răspuns:» fara «Întrebare:» inaintea lui")
        else { are[na] = 1; ans[na] = trim(substr(s, length("Răspuns:") + 1)); inans = 1 }
      } else if (s ~ /^[ \t]*$/) { continue }
      else if (inans) ans[na] = trim(ans[na] " " trim(s))
      else err(F2 ", randul " i ": nu incepe nici cu «Întrebare:», nici cu «Răspuns:»")
    }
    for (k = 1; k <= na; k++) if (!are[k]) err(F2 ": intrebarea a " k "-a nu are rand «Răspuns:»")
  } else {
    for (i = 1; i <= nal; i++) { s = al[i]
      if (s ~ /^[ \t]*$/) continue
      if (s !~ /^[0-9][0-9]*([ \t].*)?$/) { err(F2 ", randul " i ": nu incepe cu numarul intrebarii"); continue }
      na++
      num = s; sub(/[ \t].*$/, "", num)
      rest = s; sub(/^[0-9]+/, "", rest); ans[na] = trim(rest)
      if (num + 0 != na) err(F2 ", randul " i ": are numarul " num ", dar ar trebui " doua(na))
    }
  }
  if (na != nq) err(F2 ": are " na " raspunsuri, iar lista are " nq " intrebari")
  if (mod == "citit") {
    if (nerr) exit 1
    for (k = 1; k <= nq; k++) { print doua(k) " [" qfel[k] "]"; print "Întrebare: " qtxt[k]; print "Răspuns: " ans[k]; print "" }
    exit 0
  }
  # --- notele ---
  goale = ""; lipsa = ""
  for (i = 1; i <= nnl; i++) { s = nl[i]
    if (s ~ /^[ \t]*$/ || s ~ /^#/) continue
    if (s ~ /^[0-9][0-9]*[ \t]*$/) { goale = goale " " (s + 0); continue }
    if (s !~ /^[0-9][0-9]*[ \t]+[bgjBGJ][ \t]*$/) { err(F3 ", randul " i ": trebuie «numar litera», cu litera b, g sau j"); continue }
    num = s; sub(/[ \t].*$/, "", num); num += 0
    t = s; sub(/^[0-9]+[ \t]+/, "", t); lit = tolower(substr(t, 1, 1))
    if (num < 1 || num > nq) { err(F3 ", randul " i ": numarul " num " nu e in lista (1–" nq ")"); continue }
    if (num in nota) { err(F3 ", randul " i ": intrebarea " num " are deja o nota mai sus"); continue }
    nota[num] = lit
  }
  if (goale != "") err(F3 ": fara litera la intrebarile:" goale)
  for (k = 1; k <= nq; k++) if (!(k in nota)) lipsa = lipsa " " k
  if (lipsa != "" ) err(F3 ": lipsesc notele pentru intrebarile:" lipsa)
  if (nerr) exit 1
  # --- numaratoarea ---
  gol = 0
  for (k = 1; k <= nq; k++) { c[qfel[k], nota[k]]++; tot[nota[k]]++; if (ans[k] == "") gol++ }
  B = nr(tot["b"]); G = nr(tot["g"]); J = nr(tot["j"])
  if (mod == "json") {
    print "{"
    print "  \"format\": \"masura-adrian-numaratori\","
    print "  \"version\": 1,"
    print "  \"lista\": \"" lista "\","
    print "  \"rulare\": \"" rulare "\","
    print "  \"data\": \"" data "\","
    print "  \"conditii\": \"" conditii "\","
    print "  \"sha256_lista\": \"" shal "\","
    print "  \"sha256_raspunsuri\": \"" shar "\","
    print "  \"sha256_note\": \"" shan "\","
    print "  \"intrebari\": " nq ","
    print "  \"fara_raspuns\": " gol ","
    print "  \"total\": {\"bine\": " B ", \"jumatate\": " J ", \"gresit\": " G "},"
    print "  \"jumatati_de_greseala\": " (2 * G + J) ","
    print "  \"pe_fel\": {"
    for (i = 1; i <= 5; i++) { f = substr(feluri, i, 1)
      print "    \"" f "\": {\"intrebari\": " nr(nfel[f]) ", \"bine\": " nr(c[f, "b"]) ", \"jumatate\": " nr(c[f, "j"]) ", \"gresit\": " nr(c[f, "g"]) "}" (i < 5 ? "," : "")
    }
    print "  }"
    print "}"
  } else if (mod == "rand") {
    r = "| " rulare " | " data " | " lista " | " conditii " | " B " | " J " | " G " | " gol " | " jum(J, G)
    for (i = 1; i <= 5; i++) { f = substr(feluri, i, 1); r = r " | " nr(c[f, "b"]) "/" nr(c[f, "j"]) "/" nr(c[f, "g"]) }
    print r " | " substr(shal, 1, 16) " |"
  }
}
EOF

CAP_TABEL='# Rulările măsurătorii „lista lui Adrian” (doar numere; un rând pe rulare, scris de `noteaza.sh`)

| rulare | data | lista | condiții | bine | pe jumătate | greșit | fără răspuns | greșeli (g + j÷2) | S b/j/g | F b/j/g | C b/j/g | J b/j/g | N b/j/g | amprenta listei |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|'

nume_bun() { case "$1" in ''|*[!A-Za-z0-9._-]*) return 1;; esac; [ "${#1}" -le 64 ]; }

cmd="${1:-}"; [ $# -gt 0 ] && shift
rulare=""; data=""; conditii="c1"; lista=""; forma="S=10,F=10,C=10,J=10,N=10"; tabel=""; iesire="numaratori.json"
poz=()
while [ $# -gt 0 ]; do
  case "$1" in
    --rulare|--data|--conditii|--lista|--forma|--tabel|--iesire)
      [ $# -ge 2 ] || moare "dupa $1 trebuie o valoare"
      case "$1" in
        --rulare) rulare="$2";; --data) data="$2";; --conditii) conditii="$2";; --lista) lista="$2";;
        --forma) forma="$2";; --tabel) tabel="$2";; --iesire) iesire="$2";;
      esac; shift 2;;
    --*) moare "nu cunosc optiunea $1";;
    *) poz+=("$1"); shift;;
  esac
done

case "$cmd" in pregateste|numara) ;; *) sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'; exit 2;; esac
[ "${#poz[@]}" -eq 3 ] || moare "trebuie trei cai: intrebarile, raspunsurile si notele (la «numara») sau dosarul (la «pregateste»)"
Q="${poz[0]}"; R="${poz[1]}"; N="${poz[2]}"
nume_bun "$rulare" || moare "--rulare trebuie dat: doar litere fara diacritice, cifre, punct, liniuta (cel mult 64)"
case "$forma" in *[!SFCJN0-9=,]*|'') moare "--forma arata asa: S=10,F=10,C=10,J=10,N=10";; esac
[ -s "$Q" ] || moare "nu gasesc (sau e gol) fisierul de intrebari: $Q"
[ -s "$R" ] || moare "nu gasesc (sau e gol) fisierul de raspunsuri: $R"
[ -n "$lista" ] || { lista="$(basename "$Q")"; lista="${lista%.txt}"; }

ruleaza() { # $1 = modul, restul = fisierele
  local mod="$1"; shift
  awk -v mod="$mod" -v forma="$forma" -v F1="intrebari" -v F2="raspunsuri" -v F3="note" \
      -v lista="$lista" -v rulare="$rulare" -v data="$data" -v conditii="$conditii" \
      -v shal="${SHAL:-}" -v shar="${SHAR:-}" -v shan="${SHAN:-}" "$AWK" "$@"
}

if [ "$cmd" = pregateste ]; then
  [ -d "$N" ] || moare "al treilea loc trebuie sa fie un dosar care exista: $N"
  citit="$N/masura-$rulare-de-citit.txt"; note="$N/note-$rulare.txt"
  [ ! -e "$note" ] || moare "exista deja $note — nu il sterg (poate are notele tale)"
  ruleaza citit "$Q" "$R" > "$citit.tmp" || { rm -f "$citit.tmp"; exit 1; }
  mv "$citit.tmp" "$citit"
  ruleaza sablon "$Q" > "$note"
  echo "Gata. Citeste: $citit"
  echo "Completeaza: $note  (b = bine, g = gresit, j = pe jumatate)"
  exit 0
fi

# --- numara ---
[ -s "$N" ] || moare "nu gasesc (sau e gol) fisierul de note: $N"
nume_bun "$conditii" || moare "--conditii: doar litere, cifre, punct, liniuta (de exemplu c1)"
nume_bun "$lista" || moare "numele listei se ia din numele fisierului de intrebari si are semne nepotrivite (spatii, diacritice); da-l cu --lista, de exemplu --lista lista-adrian-01"
[ -n "$data" ] || data="$(date +%F)"
case "$data" in [0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]) ;; *) moare "--data arata asa: 2026-12-28";; esac

[ ! -e "$iesire" ] || moare "exista deja $iesire — nu scriu peste el; da alt nume la --iesire sau muta-l"
if [ -n "$tabel" ]; then for f in "$Q" "$R" "$N"; do
  if [ "$tabel" = "$f" ] || [ "$tabel" -ef "$f" ]; then moare "--tabel nu poate fi unul dintre cele trei fisiere de intrare"; fi
done; fi
SHAL="$(ruleaza canon "$Q" | sha)" || exit 1
SHAR="$(sha < "$R")"; SHAN="$(sha < "$N")"
JSON="$(ruleaza json "$Q" "$R" "$N")" || exit 1
RAND="$(ruleaza rand "$Q" "$R" "$N")" || exit 1

if [ -n "$tabel" ] && [ -f "$tabel" ]; then
  T='function t(s) { gsub(/\r/, "", s); gsub(/^[ \t]+|[ \t]+$/, "", s); return s }'
  if awk -F'|' -v r="$rulare" "$T"' t($2) == r { f = 1 } END { exit (f ? 0 : 1) }' "$tabel"; then
    moare "rularea «$rulare» e deja in $tabel — o rulare se trece o singura data"
  fi
  vechi="$(awk -F'|' -v l="$lista" "$T"' t($4) == l { print t($16) }' "$tabel" | sort -u)"
  for v in $vechi; do
    [ "$v" = "${SHAL:0:16}" ] || moare "lista «$lista» nu mai e aceeasi ca in $tabel (amprenta $v ≠ ${SHAL:0:16}). Lista nu se schimba: se face o lista noua, cu nume nou (REGULA.md §7)"
  done
fi

printf '%s\n' "$JSON" > "$iesire"
if [ -n "$tabel" ]; then
  [ -f "$tabel" ] || printf '%s\n' "$CAP_TABEL" > "$tabel"
  printf '%s\n' "$RAND" >> "$tabel"
fi
echo "Scris: $iesire${tabel:+ si un rand in $tabel}"
echo "$RAND"
