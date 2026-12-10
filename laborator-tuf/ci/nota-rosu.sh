#!/usr/bin/env bash
# C-193 nr. 3: a red run of `main` in the CI loop #97 leaves a note for the OS session in
# laborator-tuf/rosu-main.md (newest first): the commit, the failed scenarios and, for each, the first lines of why.
# Called by ci-tuf.sh report() from the hub folder, before its commit; it only stages the file.
#   nota-rosu.sh "<table row>" "<branch> <short sha>"
set -uo pipefail
row=$1; what=$2
[[ ${what%% *} == main && $row == *"roșu"* ]] || exit 0
f=laborator-tuf/rosu-main.md
[[ -f $f ]] || printf '# Roșu pe `main` în bucla de teste de pe TUF\n\nScris de `laborator-tuf/ci/nota-rosu.sh` la fiecare rulare roșie a lui `main` (C-193 nr. 3). Pentru sesiunea OS: ce scenariu a picat și primele rânduri din jurnalul lui. Un roșu cu „temporizator: … întreruperi într-o secundă” e de la încărcarea TUF, nu din cod. Cel mai nou e primul.\n\n<!-- note -->\n' > "$f"
failed=$(echo "$row" | awk -F'|' '{print $6}' | sed 's/`//g')
note="## $(date '+%Y-%m-%d %H:%M') · \`${what#* }\` · picat: ${failed}"$'\n'
for n in $failed; do
    log=$(ls -t "$HOME"/laborator-ci/lucru/s*/test-"$n".log 2>/dev/null | head -1)
    [[ -n $log ]] || continue
    why=$(grep -E 'lipseste|PANIC|ESUAT:|a iesit|timp' "$log" | grep -v '^\[test\] ESUAT:$' | head -4 | sed 's/^ *//; s/^/  - /')
    note+="- \`$n\`:"$'\n'"$why"$'\n'
done
python3 - "$f" "$note" <<'P'
import sys
p, note = sys.argv[1], sys.argv[2]
s = open(p).read()
s = s.replace("<!-- note -->\n", "<!-- note -->\n\n" + note, 1)
open(p, "w").write(s)
P
git add "$f"
