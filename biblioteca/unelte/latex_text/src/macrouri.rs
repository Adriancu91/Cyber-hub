//! **R8** (25 dec 2026, pentru *forall x*): macrourile proprii ale unei cărți, desfăcute după un tabel scris de mână
//! din fișierul ei de stil (`.sty`), înainte de restul regulilor — cum le-ar desface TeX.
//!
//! Tabelul (TSV, un rând pe macrou, `#` = comentariu): `nume ⇥ argumente ⇥ fel ⇥ înlocuire`, cu `#1`, `#2` în înlocuire.
//! Felurile:
//! - `m` — de formulă (ca `\ensuremath`): într-o formulă se pune înlocuirea; în text, înlocuirea între `$…$`;
//! - `t` — de text: înlocuirea se pune așa cum e, în modul în care se află;
//! - `e` — eticheta unui exemplu numerotat (ca `\ex{eticheta}` = `\refstepcounter{…}\arabic{…}.\label{…}`, numărătoarea
//!   reluată la fiecare `\chapter`): se pune „N.” și se ține minte eticheta;
//! - `r` — trimiterea (`\ref{eticheta}`): numărul exemplului, dacă eticheta e a unui exemplu; altfel rămâne neschimbată
//!   (și o scoate apoi regula obișnuită).
//! Coloana `argumente` poate începe cu `o` (de ex. `o1`): macroul ia întâi un argument opțional `[…]`, dacă e, pus în
//! înlocuire ca `#0` (25 dec 2026, pentru cărțile transcrise de voluntari: `\Tag[eqn]{(1)}`).
//! După un macrou fără argumente, spațiile (și un singur capăt de rând) se sar, ca în TeX după un nume de comandă.
use alloc::collections::BTreeMap;
use alloc::string::{String, ToString};
use alloc::vec::Vec;

#[derive(Clone, Debug, PartialEq)]
pub struct Macro {
    pub nume: String,
    pub argumente: usize,
    /// ia întâi un argument opțional `[…]` (`#0` în înlocuire)
    pub optional: bool,
    pub fel: char,
    pub inlocuire: String,
}

/// Citește tabelul. Întoarce eroarea cu numărul rândului.
pub fn citeste(tsv: &str) -> Result<Vec<Macro>, String> {
    let mut v = Vec::new();
    for (k, r) in tsv.lines().enumerate() {
        if r.trim().is_empty() || r.starts_with('#') {
            continue;
        }
        let c: Vec<&str> = r.splitn(4, '\t').collect();
        if c.len() < 3 {
            return Err(alloc::format!("randul {}: trebuie nume, argumente, fel, inlocuire", k + 1));
        }
        let a = c[1].trim();
        let optional = a.starts_with('o');
        let a = a.trim_start_matches('o');
        let argumente = if a.is_empty() { 0 } else { a.parse().map_err(|_| alloc::format!("randul {}: argumente", k + 1))? };
        let fel = c[2].trim().chars().next().unwrap_or('?');
        if !"mter".contains(fel) {
            return Err(alloc::format!("randul {}: fel necunoscut", k + 1));
        }
        v.push(Macro { nume: c[0].trim().to_string(), argumente, optional, fel, inlocuire: c.get(3).unwrap_or(&"").to_string() });
    }
    Ok(v)
}

/// Ce s-a desfăcut.
#[derive(Default, Clone, Debug, PartialEq)]
pub struct NumarMacro {
    pub desfacute: u32,
    pub exemple: u32,
    pub trimiteri_rezolvate: u32,
}

struct D<'a> {
    m: &'a [Macro],
    exemple: BTreeMap<String, u32>,
    n: NumarMacro,
}

fn e_litera(c: char) -> bool {
    c.is_ascii_alphabetic()
}

/// Un argument: un grup `{…}` (fără acoladele de margine), un nume de comandă sau un singur semn.
fn argument(b: &[char], i: &mut usize) -> String {
    while *i < b.len() && (b[*i] == ' ' || b[*i] == '\t' || b[*i] == '\n') {
        *i += 1;
    }
    if *i >= b.len() {
        return String::new();
    }
    if b[*i] == '{' {
        let mut adanc = 0usize;
        let st = *i + 1;
        while *i < b.len() {
            match b[*i] {
                '\\' => { *i += 1; }
                '{' => adanc += 1,
                '}' => {
                    adanc -= 1;
                    if adanc == 0 {
                        let s: String = b[st..*i].iter().collect();
                        *i += 1;
                        return s;
                    }
                }
                _ => {}
            }
            *i += 1;
        }
        return b[st..].iter().collect();
    }
    if b[*i] == '\\' {
        let st = *i;
        *i += 1;
        if *i < b.len() && e_litera(b[*i]) {
            while *i < b.len() && e_litera(b[*i]) { *i += 1; }
        } else if *i < b.len() {
            *i += 1;
        }
        return b[st..*i].iter().collect();
    }
    *i += 1;
    b[*i - 1..*i].iter().collect()
}

/// Se termină textul cu numele unei comenzi (`\nume`)?
fn termina_in_comanda(x: &str) -> bool {
    let v: Vec<char> = x.chars().collect();
    let mut j = v.len();
    while j > 0 && e_litera(v[j - 1]) { j -= 1; }
    j < v.len() && j > 0 && v[j - 1] == '\\' && (j < 2 || v[j - 2] != '\\')
}

const MEDII_FORMULA: &[&str] = &[
    "displaymath", "equation", "equation*", "align", "align*", "eqnarray", "eqnarray*", "math",
    // 25 dec 2026 (cărțile lui Boole): mediile de formulă AMS
    "alignat", "alignat*", "gather", "gather*", "multline", "multline*", "flalign", "flalign*",
];

impl<'a> D<'a> {
    fn gaseste(&self, n: &str) -> Option<&'a Macro> {
        self.m.iter().find(|x| x.nume == n)
    }
    /// Prima trecere: numerele exemplelor (`fel = e`), reluate la fiecare `\chapter`.
    fn aduna_exemple(&mut self, b: &[char]) {
        let mut i = 0;
        let mut nr = 0u32;
        while i < b.len() {
            if b[i] == '\\' {
                i += 1;
                let st = i;
                while i < b.len() && e_litera(b[i]) { i += 1; }
                if i == st { i += 1; continue; }
                let nume: String = b[st..i].iter().collect();
                if nume == "chapter" {
                    nr = 0;
                } else if self.gaseste(&nume).map_or(false, |x| x.fel == 'e') {
                    nr += 1;
                    let et = argument(b, &mut i);
                    self.exemple.insert(et, nr);
                }
                continue;
            }
            i += 1;
        }
    }
    fn inlocuieste(&self, mc: &Macro, args: &[String], opt: &str) -> String {
        let mut o = String::new();
        let c: Vec<char> = mc.inlocuire.chars().collect();
        let mut k = 0;
        while k < c.len() {
            if c[k] == '#' && k + 1 < c.len() && c[k + 1].is_ascii_digit() {
                let a = c[k + 1] as usize - '0' as usize;
                if a == 0 { o.push_str(opt); }
                if a >= 1 && a <= args.len() { o.push_str(&args[a - 1]); }
                k += 2;
            } else {
                o.push(c[k]);
                k += 1;
            }
        }
        o
    }
    fn desfa(&mut self, s: &str, mut formula: bool, adanc: u32) -> String {
        let b: Vec<char> = s.chars().collect();
        let mut o = String::with_capacity(s.len());
        // unde s-a închis ultima formulă `$…$` (în `o`); o formulă care se deschide chiar acolo se lipește de ea,
        // ca să nu iasă `$…$$…$` (care s-ar citi `$$`)
        let mut capat: Option<usize> = None;
        let mut i = 0;
        while i < b.len() {
            let c = b[i];
            if c == '$' {
                if i + 1 < b.len() && b[i + 1] == '$' { o.push_str("$$"); i += 2; capat = None; }
                else if !formula && capat == Some(o.len()) {
                    o.pop();
                    i += 1;
                    if termina_in_comanda(&o) && i < b.len() && e_litera(b[i]) { o.push(' '); }
                }
                else { o.push('$'); i += 1; if formula { capat = Some(o.len()); } }
                formula = !formula;
                continue;
            }
            if c != '\\' {
                o.push(c);
                i += 1;
                continue;
            }
            // `\x` cu x care nu e literă: se copiază întreg; `\(` `\[` deschid o formulă, `\)` `\]` o închid
            if i + 1 < b.len() && !e_litera(b[i + 1]) {
                match b[i + 1] {
                    '(' | '[' => formula = true,
                    ')' | ']' => formula = false,
                    _ => {}
                }
                o.push(c);
                o.push(b[i + 1]);
                i += 2;
                continue;
            }
            let st = i + 1;
            let mut j = st;
            while j < b.len() && e_litera(b[j]) { j += 1; }
            let nume: String = b[st..j].iter().collect();
            // textul din `\mbox{…}` și rudele lui e text, chiar într-o formulă
            if matches!(nume.as_str(), "mbox" | "text" | "textrm" | "textit" | "textbf" | "hbox") {
                let mut k = j;
                while k < b.len() && (b[k] == ' ' || b[k] == '\t') { k += 1; }
                if k < b.len() && b[k] == '{' {
                    let a = argument(&b, &mut k);
                    let x = self.desfa(&a, false, adanc + 1);
                    o.push('\\');
                    o.push_str(&nume);
                    o.push('{');
                    o.push_str(&x);
                    o.push('}');
                    i = k;
                    continue;
                }
            }
            if nume == "begin" || nume == "end" {
                let mut k = j;
                let m = argument(&b, &mut k);
                if MEDII_FORMULA.contains(&m.as_str()) { formula = nume == "begin"; }
                o.extend(b[i..k].iter());
                i = k;
                continue;
            }
            let mc = match (adanc < 12).then(|| self.gaseste(&nume)).flatten() {
                Some(m) => m,
                None => {
                    o.extend(b[i..j].iter());
                    i = j;
                    continue;
                }
            };
            let mut k = j;
            // forma cu stea a unui macrou din tabel (`\ssection*{…}`): steaua nu e argument (25 dec 2026)
            if k < b.len() && b[k] == '*' && mc.argumente > 0 { k += 1; }
            let mut opt = String::new();
            if mc.optional {
                let mut q = k;
                while q < b.len() && (b[q] == ' ' || b[q] == '\t') { q += 1; }
                if q < b.len() && b[q] == '[' {
                    let mut e = q + 1;
                    while e < b.len() && b[e] != ']' { e += 1; }
                    if e < b.len() { opt = b[q + 1..e].iter().collect(); k = e + 1; }
                }
            }
            let mut args = Vec::new();
            for _ in 0..mc.argumente { args.push(argument(&b, &mut k)); }
            if mc.argumente == 0 && opt.is_empty() {
                // TeX: după numele unei comenzi, spațiile și un capăt de rând nu se văd
                while k < b.len() && (b[k] == ' ' || b[k] == '\t') { k += 1; }
                if k < b.len() && b[k] == '\n' {
                    let mut q = k + 1;
                    while q < b.len() && (b[q] == ' ' || b[q] == '\t') { q += 1; }
                    if q >= b.len() || b[q] != '\n' { k = q; }
                }
            }
            match mc.fel {
                'e' => {
                    let nr = self.exemple.get(args.first().map(|x| x.as_str()).unwrap_or("")).copied().unwrap_or(0);
                    o.push_str(&alloc::format!("{}.", nr));
                    self.n.exemple += 1;
                }
                'r' => {
                    let et = args.first().cloned().unwrap_or_default();
                    match self.exemple.get(et.trim()) {
                        Some(nr) => { o.push_str(&alloc::format!("{}", nr)); self.n.trimiteri_rezolvate += 1; }
                        None => o.extend(b[i..k].iter()),
                    }
                }
                'm' => {
                    let x = self.inlocuieste(mc, &args, &opt);
                    let x = self.desfa(&x, true, adanc + 1);
                    if x.trim().is_empty() {
                        // un macrou de formulă gol nu lasă `$$` (care s-ar citi ca formulă mare deschisă)
                    } else if formula {
                        o.push_str(&x);
                        // `\neg` urmat de `A` nu trebuie să devină `\negA` (alt nume de comandă)
                        if termina_in_comanda(&x) && k < b.len() && e_litera(b[k]) { o.push(' '); }
                    } else {
                        if capat == Some(o.len()) { o.pop(); } else { o.push('$'); }
                        o.push_str(&x);
                        o.push('$');
                        capat = Some(o.len());
                    }
                    self.n.desfacute += 1;
                }
                _ => {
                    let x = self.inlocuieste(mc, &args, &opt);
                    let x = self.desfa(&x, formula, adanc + 1);
                    // un macrou fără text singur pe rândul lui (`\PageSep{2}`) nu face rând gol, deci nici paragraf nou
                    // (25 dec 2026)
                    if x.is_empty() && (o.ends_with('\n') || o.is_empty()) {
                        while k < b.len() && (b[k] == ' ' || b[k] == '\t') { k += 1; }
                        if k < b.len() && b[k] == '\n' { k += 1; }
                    }
                    o.push_str(&x);
                    if termina_in_comanda(&x) && k < b.len() && e_litera(b[k]) { o.push(' '); }
                    self.n.desfacute += 1;
                }
            }
            i = k;
        }
        o
    }
}

/// R8: desface macrourile din tabel în tot textul (fără comentarii).
pub fn desfa(s: &str, m: &[Macro], n: &mut NumarMacro) -> String {
    let mut d = D { m, exemple: BTreeMap::new(), n: NumarMacro::default() };
    let b: Vec<char> = s.chars().collect();
    d.aduna_exemple(&b);
    let o = d.desfa(s, false, 0);
    n.desfacute += d.n.desfacute;
    n.exemple += d.n.exemple;
    n.trimiteri_rezolvate += d.n.trimiteri_rezolvate;
    o
}
