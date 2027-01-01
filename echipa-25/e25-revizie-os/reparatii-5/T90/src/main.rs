// Trecerea 90 (e25-revizie-os): the two checks on an `antrenare punct-nou` row of a list, as `kernel/src/shell/auto.rs`
// has them at 12a91154 (r. 369-370: the RO73-3 look ahead; r. 800: `allowed` refuses `timp` + the guarding rows),
// rewritten here as small functions; `today` = as at 12a91154, `fixed` = with ro90-1.diff (skip a leading `timp`).

fn lookahead_today(below: &[&str]) -> bool {
    below.iter().any(|c| c.split_whitespace().take(2).eq(["antrenare", "verifica-pachet"]))
}
fn lookahead_fixed(below: &[&str]) -> bool {
    below.iter().any(|c| c.split_whitespace().skip_while(|w| *w == "timp").take(2).eq(["antrenare", "verifica-pachet"]))
}
// `allowed` at r. 800: `timp` in front of one of the four guarding rows = REFUSED (it does not run).
fn timp_guard_refused(c: &str) -> bool {
    let w: Vec<&str> = c.split_whitespace().collect();
    matches!(w.as_slice(), ["timp", "antrenare", "verifica-pachet" | "punct-nou" | "punct-deoparte" | "copiaza-pachet", ..])
}

/// What happens to the agreement in a list: runs the rows in order, as the list loop does for these rows only.
/// Returns (punct-nou wrote the agreement?, a package check gave its verdict before it?).
fn run(list: &[&str], look: fn(&[&str]) -> bool) -> (bool, bool) {
    let mut verdict_before = false;
    let mut wrote = false;
    for (i, c) in list.iter().enumerate() {
        if timp_guard_refused(c) {
            continue; // refused, did not run (P6-757 sets LIST_REFUSED only after it, too late for a punct-nou above)
        }
        if c.split_whitespace().take(2).eq(["antrenare", "verifica-pachet"]) {
            verdict_before = true;
        }
        if c.split_whitespace().take(2).eq(["antrenare", "punct-nou"]) {
            if look(&list[i + 1..]) {
                continue; // RO73-3: refused, nothing written
            }
            wrote = true;
        }
    }
    (wrote, verdict_before)
}

fn main() {
    let night = "test-placa --baza --pasi-513 126500 --punct-513 4000 --start-pachet --ferestre-pachet --faza-bucati";
    let lists: Vec<(&str, Vec<&str>)> = vec![
        ("1 martor: punct-nou, verifica-pachet mai jos", vec!["antrenare punct-513", "antrenare punct-nou 117064", "antrenare verifica-pachet --forma 16x768", night]),
        ("2 punct-nou, timp antrenare verifica-pachet mai jos", vec!["antrenare punct-513", "antrenare punct-nou 117064", "timp antrenare verifica-pachet --forma 16x768", night]),
        ("3 martor: lista noptii (verifica sus, punct-nou jos)", vec!["antrenare verifica-pachet --forma 16x768", "antrenare punct-513", "antrenare punct-deoparte", "antrenare punct-nou 117064", night, "antrenare punct-513"]),
        ("4 martor: punct-nou fara verifica-pachet", vec!["antrenare punct-513", "antrenare punct-nou 117064", night]),
        ("5 martor: timp uptime mai jos", vec!["antrenare punct-nou 117064", "timp uptime", night]),
    ];
    let mut wrong = [0usize; 2];
    for (name, l) in &lists {
        let mut cells = Vec::new();
        for (k, look) in [lookahead_today as fn(&[&str]) -> bool, lookahead_fixed].into_iter().enumerate() {
            let (wrote, verdict) = run(l, look);
            // wrong = the agreement written while the list meant a package check (a verifica row, with or without timp)
            // that had not given its verdict before it.
            let meant_check = l.iter().any(|c| c.split_whitespace().skip_while(|w| *w == "timp").take(2).eq(["antrenare", "verifica-pachet"]));
            let bad = wrote && meant_check && !verdict;
            if bad {
                wrong[k] += 1;
            }
            cells.push(format!("{}: acord {}{}", if k == 0 { "azi" } else { "reparat" }, if wrote { "SCRIS" } else { "nescris" }, if bad { " (GRESIT)" } else { "" }));
        }
        println!("{:55} | {} | {}", name, cells[0], cells[1]);
    }
    println!("gresite: azi {} / {}, reparat {} / {}", wrong[0], lists.len(), wrong[1], lists.len());
}
