#!/bin/sh
# R22-3: proba pe procesor. Scoate `MINUTES_513` + `struct Minutes513` + `impl Minutes513` din gpu_i14.rs (clona OS data ca $1),
# le pune lângă un `main` care face ce fac cele două locuri de apel pentru rândurile M și O ale cererii 8da513c
# (aceleași pierderi; pasul pe perete 272,754 ms la M, 269,257 ms la O, din rezultate/2026-12-24-workstation-v4/REZULTAT.md),
# cu 2.000 de pași (rând primit de verifica-rand.py) și compară rândul „pierderea medie pe minut”.
# Pică (cod 1) dacă M și O dau rânduri diferite deși rata lor e aceeași; trece (cod 0) dacă sunt la fel.
# Al doilea argument: `azi` (secundele de perete, ca la 767590ae) sau `reparat` (pasul x 0,275 s, ca reparatie.diff).
set -e
SRC="$1/kernel/src/drivers/gpu_i14.rs"; MOD="$2"; T=$(mktemp -d)
{
  grep -n "^const MINUTES_513" "$SRC" | cut -d: -f2-
  a=$(grep -n "^struct Minutes513" "$SRC" | cut -d: -f1); b=$(awk -v s="$a" 'NR>s && /^impl Minutes513/ {f=1} f && /^}$/ {print NR; exit}' "$SRC")
  sed -n "${a},${b}p" "$SRC"
  cat <<RS
const LR_STEP_S_513: f64 = 0.275;
fn run(step_ms: f64, start_s: f64, per_step: bool) -> String {
    let mut m = Minutes513::new(0.0);
    let n = 2000usize;
    for step in 1..=n {
        let loss = 11.0f32 - (step as f32) * 0.0005;
        let secs = if per_step { step as f64 * LR_STEP_S_513 } else { start_s + step as f64 * step_ms / 1000.0 };
        m.add(secs, loss);
    }
    let end = if per_step { n as f64 * LR_STEP_S_513 } else { start_s + n as f64 * step_ms / 1000.0 };
    m.line("p", "t", true, end)
}
fn main() {
    let per_step = std::env::args().nth(1).as_deref() == Some("reparat");
    let mm = run(272.754, 1.9, per_step);
    let oo = run(269.257, 1.7, per_step);
    println!("M: {}", mm);
    println!("O: {}", oo);
    if mm == oo { println!("LA FEL: TRECE"); } else { println!("DIFERITE: PICA"); std::process::exit(1); }
}
RS
} > "$T/m.rs"
sed -i 's/format!("{}: kronos --gpu: {}: /format!("{}: {}: /' "$T/m.rs"
rustc -O --edition 2021 -o "$T/m" "$T/m.rs" 2>/dev/null
"$T/m" "$MOD"
