//! Sita (REGULI-CURATARE.md §5): reguli cu nume, înaintea cititorilor, doar pentru ce poate judeca un program. Un text
//! iese `deoparte` (nu se șterge: stă deoparte, cu numele regulii), `semn` (trece la cititori, cu semnul) sau `trece`.
//! Ce nu poate judeca un program (`GRESIT`, `URAT`, `DELICAT`, `OAMENI`, `VECHI`) rămâne al cititorilor.

use crate::dubluri::cuvinte_norm;
use crate::jurnal::sir_json;
use crate::limba::{ghiceste_cu, norm, Tabel};
use crate::litere::{e_litera, RO_DIA};
use alloc::format;
use alloc::string::String;
use alloc::vec::Vec;

/// SCURT sub atâtea cuvinte (pus dinainte).
pub const MIN_CUVINTE: usize = 25;
/// MARCAJ: semnele de marcaj, la mie din semnele textului; ales pe `dev` (`unelte/proba_sita.py`); nu se mai schimbă.
pub const PRAG_MARCAJ_MII: usize = 100;
/// LIMBA: media pe trigramă sub care textul întreg e „altceva”; aleasă pe `dev` (texte întregi); nu se mai schimbă.
pub const PRAG_LIMBA_MII: i64 = -8125;
pub const SENSURI_MAX_CUV: usize = 600;
pub const SENSURI_FRAZE: [&str; 4] = ["se poate referi la", "se mai poate referi la", "se pot referi la", "dezambiguizare"];
pub const TAIAT_MIN_CUV: usize = 8;
pub const TERMINALE: &str = ".!?…\"”“»)]’'}>";
pub const LACUNE_MIN: usize = 3;
pub const LACUNE_LA_MIE: usize = 5;
pub const DIA_MIN_LITERE: usize = 300;
pub const DIA_PRAG_MII: usize = 2;
/// Regulile care pun textul deoparte (`TAIAT` e semn: pe `dev` scotea 2,9 % din textele bune, peste 1 %).
pub const SCOT: [&str; 5] = ["GOL", "SCURT", "MARCAJ", "LIMBA", "SENSURI"];
pub const TOATE: [&str; 10] =
    ["GOL", "SCURT", "MARCAJ", "LIMBA", "SENSURI", "TAIAT", "MARCAJ_PUTIN", "COADA_LISTA", "LACUNE", "FARA_DIACRITICE"];

fn spatiu(c: char) -> bool {
    matches!(c, ' ' | '\t' | '\r' | '\u{b}' | '\u{c}' | '\u{a0}')
}

fn cifra(c: char) -> bool {
    c.is_ascii_digit()
}

fn incepe(t: &[char], i: usize, p: &str) -> bool {
    let mut k = i;
    for c in p.chars() {
        if k >= t.len() || t[k] != c {
            return false;
        }
        k += 1;
    }
    true
}

/// Rândurile (despărțite de `\n`), ca (început, sfârșit) în semne.
fn randuri(t: &[char]) -> Vec<(usize, usize)> {
    let mut r = Vec::new();
    let mut p = 0;
    for (i, &c) in t.iter().enumerate() {
        if c == '\n' {
            r.push((p, i));
            p = i + 1;
        }
    }
    r.push((p, t.len()));
    r
}

/// (semne de marcaj, semne ale textului), fără spații și rânduri noi.
pub fn marcaj(t: &[char]) -> (usize, usize) {
    let n = t.len();
    let mut m = alloc::vec![false; n];
    for i in 0..n {
        let c = t[i];
        if i + 1 < n {
            let d = (c, t[i + 1]);
            if matches!(d, ('{', '{') | ('}', '}') | ('[', '[') | (']', ']') | ('{', '|') | ('|', '}')) {
                m[i] = true;
                m[i + 1] = true;
            }
        }
        if c == '\'' && (i == 0 || t[i - 1] != '\'') {
            let mut j = i;
            while j < n && t[j] == '\'' {
                j += 1;
            }
            if j - i >= 2 {
                for x in &mut m[i..j] {
                    *x = true;
                }
            }
        }
        if c == '<' {
            let mut j = i + 1;
            if j < n && t[j] == '/' {
                j += 1;
            }
            if j < n && t[j].is_ascii_alphabetic() {
                let mut k = j;
                while k < n && k - i <= 200 && !matches!(t[k], '<' | '>' | '\n') {
                    k += 1;
                }
                if k < n && k - i <= 200 && t[k] == '>' {
                    for x in &mut m[i..=k] {
                        *x = true;
                    }
                }
            }
        }
        if c == '&' {
            let mut j = i + 1;
            let k;
            let ok;
            if j < n && t[j] == '#' {
                j += 1;
                if j < n && (t[j] == 'x' || t[j] == 'X') {
                    j += 1;
                    let mut q = j;
                    while q < n && q - j < 6 && t[q].is_ascii_hexdigit() {
                        q += 1;
                    }
                    k = q;
                } else {
                    let mut q = j;
                    while q < n && q - j < 7 && cifra(t[q]) {
                        q += 1;
                    }
                    k = q;
                }
                ok = k > j && k < n && t[k] == ';';
            } else {
                let mut q = j;
                while q < n && q - j < 8 && t[q].is_ascii_alphabetic() {
                    q += 1;
                }
                k = q;
                ok = k - j >= 2 && k < n && t[k] == ';';
            }
            if ok {
                for x in &mut m[i..=k] {
                    *x = true;
                }
            }
        }
        if (incepe(t, i, "http://") || incepe(t, i, "https://") || incepe(t, i, "www."))
            && (i == 0 || !(e_litera(t[i - 1]) || cifra(t[i - 1])))
        {
            let mut k = i;
            while k < n && !spatiu(t[k]) && t[k] != '\n' {
                m[k] = true;
                k += 1;
            }
        }
    }
    for (a, b) in randuri(t) {
        let mut s = a;
        while s < b && spatiu(t[s]) {
            s += 1;
        }
        if s < b && (t[s] == '|' || t[s] == '!' || incepe(&t[..b], s, "{|")) {
            for x in &mut m[a..b] {
                *x = true;
            }
        }
    }
    let mut sem = 0;
    let mut mar = 0;
    for i in 0..n {
        if !spatiu(t[i]) && t[i] != '\n' {
            sem += 1;
            if m[i] {
                mar += 1;
            }
        }
    }
    (mar, sem)
}

fn linii_pline(t: &[char]) -> Vec<(usize, usize)> {
    randuri(t).into_iter().filter(|&(a, b)| t[a..b].iter().any(|&c| !spatiu(c))).collect()
}

fn cuv(t: &[char]) -> usize {
    let s: String = t.iter().collect();
    cuvinte_norm(&s).len()
}

fn sensuri(t: &[char], s: &str, n: usize) -> bool {
    if n >= SENSURI_MAX_CUV {
        return false;
    }
    let mut nt = String::from(" ");
    nt.extend(norm(s).iter());
    nt.push(' ');
    if !SENSURI_FRAZE.iter().any(|f| nt.contains(&format!(" {} ", f))) {
        return false;
    }
    let lp = linii_pline(t);
    if lp.len() < 3 {
        return false;
    }
    let scurte = lp[1..].iter().filter(|&&(a, b)| cuv(&t[a..b]) <= 15).count();
    scurte * 10 >= 6 * (lp.len() - 1)
}

fn taiat(t: &[char]) -> bool {
    let lp = linii_pline(t);
    let Some(&(a, mut b)) = lp.last() else { return false };
    if cuv(&t[a..b]) < TAIAT_MIN_CUV {
        return false;
    }
    while b > a && spatiu(t[b - 1]) {
        b -= 1;
    }
    !TERMINALE.contains(t[b - 1])
}

fn e_lista(l: &[char]) -> bool {
    let mut s = 0;
    while s < l.len() && spatiu(l[s]) {
        s += 1;
    }
    if s < l.len() && matches!(l[s], '*' | '-' | '•' | '–' | '#') {
        return true;
    }
    let mut j = s;
    while j < l.len() && cifra(l[j]) {
        j += 1;
    }
    if j > s && j < l.len() && (l[j] == '.' || l[j] == ')') {
        return true;
    }
    cuv(l) <= 4
}

fn coada_lista(t: &[char]) -> bool {
    let lp = linii_pline(t);
    if lp.len() < 8 {
        return false;
    }
    let k = core::cmp::max(5, (3 * lp.len() + 9) / 10);
    let coada = &lp[lp.len() - k..];
    let li = coada.iter().filter(|&&(a, b)| e_lista(&t[a..b])).count();
    li * 10 >= 8 * coada.len()
}

/// Câte urme de valori lipsă: paranteze goale, spații înainte de semn, două spații între cuvinte, virgule dublate.
pub fn lacune(t: &[char]) -> usize {
    let n = t.len();
    let mut k = 0;
    for i in 0..n {
        let c = t[i];
        if c == '(' {
            let mut j = i + 1;
            while j < n && matches!(t[j], ' ' | ',' | ';' | '–' | '-') {
                j += 1;
            }
            if j < n && t[j] == ')' {
                k += 1;
            }
        } else if matches!(c, ',' | '.' | ';' | ':') && i > 0 && t[i - 1] == ' ' {
            let mut j = i - 1;
            while j > 0 && t[j] == ' ' {
                j -= 1;
            }
            if t[j] != ' ' && (e_litera(t[j]) || cifra(t[j])) && (i + 1 == n || spatiu(t[i + 1]) || t[i + 1] == '\n') {
                k += 1;
            }
        } else if c == ' ' && i > 0 && e_litera(t[i - 1]) {
            let mut j = i;
            while j < n && t[j] == ' ' {
                j += 1;
            }
            if j - i >= 2 && j < n && e_litera(t[j]) {
                k += 1;
            }
        }
        if c == ',' {
            let mut j = i + 1;
            while j < n && t[j] == ' ' {
                j += 1;
            }
            if j < n && t[j] == ',' {
                k += 1;
            }
        }
    }
    k
}

/// Hotărârea pentru un text: (verdictul, regulile atinse, rândul de raport fără `id`).
pub fn judeca(tab: &Tabel, s: &str, raft: &str) -> (&'static str, Vec<&'static str>, String) {
    let n = cuvinte_norm(s).len();
    if n == 0 || n < MIN_CUVINTE {
        let r = if n == 0 { "GOL" } else { "SCURT" };
        return ("deoparte", alloc::vec![r], format!(",\"verdict\":\"deoparte\",\"reguli\":[\"{}\"],\"cuvinte\":{}}}", r, n));
    }
    let t: Vec<char> = s.chars().collect();
    let mut r: Vec<&'static str> = Vec::new();
    let (mar, sem) = marcaj(&t);
    let mm = mar * 1000 / sem;
    if mm >= PRAG_MARCAJ_MII {
        r.push("MARCAJ");
    }
    let v = ghiceste_cu(tab, s, PRAG_LIMBA_MII);
    if v.limba != raft && v.limba != "scurt" {
        r.push("LIMBA");
    }
    if sensuri(&t, s, n) {
        r.push("SENSURI");
    }
    if taiat(&t) {
        r.push("TAIAT");
    }
    if mar > 0 && mm < PRAG_MARCAJ_MII {
        r.push("MARCAJ_PUTIN");
    }
    if coada_lista(&t) {
        r.push("COADA_LISTA");
    }
    let k = lacune(&t);
    if k >= LACUNE_MIN && k * 1000 >= LACUNE_LA_MIE * n {
        r.push("LACUNE");
    }
    let litere = t.iter().filter(|&&c| e_litera(c)).count();
    let dia = t.iter().filter(|&&c| RO_DIA.contains(c)).count();
    let dm = if litere > 0 { dia * 1000 / litere } else { 0 };
    if raft == "ro" && v.limba == "ro" && litere >= DIA_MIN_LITERE && dia * 1000 < DIA_PRAG_MII * litere {
        r.push("FARA_DIACRITICE");
    }
    let verdict = if r.iter().any(|x| SCOT.contains(x)) {
        "deoparte"
    } else if !r.is_empty() {
        "semn"
    } else {
        "trece"
    };
    let mut l = format!(",\"verdict\":\"{}\",\"reguli\":[", verdict);
    for (i, x) in r.iter().enumerate() {
        if i > 0 {
            l.push(',');
        }
        l.push('"');
        l.push_str(x);
        l.push('"');
    }
    l.push_str(&format!(
        "],\"cuvinte\":{},\"marcaj_mii\":{},\"limba\":\"{}\",\"diacritice_mii\":{},\"lacune\":{}}}",
        n, mm, v.limba, dm, k
    ));
    (verdict, r, l)
}

/// Raportul sitei (`.jsonl`, un rând pe text, în ordinea intrării) și rezumatul (`.json`). `raft`: „ro” sau „en”.
pub fn sita(docs: &[(String, String)], raft: &str) -> (String, String) {
    let tab = Tabel::nou();
    let mut rap = String::new();
    let mut nv = [0usize; 3];
    let mut pe = [0usize; 10];
    for (id, s) in docs {
        let (v, r, l) = judeca(&tab, s, raft);
        nv[["trece", "semn", "deoparte"].iter().position(|&x| x == v).unwrap()] += 1;
        for x in &r {
            pe[TOATE.iter().position(|y| y == x).unwrap()] += 1;
        }
        rap.push_str("{\"id\":");
        sir_json(&mut rap, id.chars());
        rap.push_str(&l);
        rap.push('\n');
    }
    let mut rez = format!(
        "{{\n \"format\": \"curatare-sita\",\n \"versiune\": 1,\n \"documente\": {},\n \"limba_raftului\": \"{}\",\n \"trece\": {},\n \"semn\": {},\n \"deoparte\": {},\n \"reguli\": {{\n",
        docs.len(),
        raft,
        nv[0],
        nv[1],
        nv[2]
    );
    for (i, x) in TOATE.iter().enumerate() {
        rez.push_str(&format!("  \"{}\": {}{}\n", x, pe[i], if i + 1 < TOATE.len() { "," } else { "" }));
    }
    rez.push_str(&format!(
        " }},\n \"min_cuvinte\": {},\n \"prag_marcaj_mii\": {},\n \"prag_limba_mii\": {}\n}}\n",
        MIN_CUVINTE, PRAG_MARCAJ_MII, PRAG_LIMBA_MII
    ));
    (rap, rez)
}
