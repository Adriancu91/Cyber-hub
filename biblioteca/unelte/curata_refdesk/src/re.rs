//! Expresii regulate mici, scrise de noi, cu înțelesul celor din Python `re` (aceeași ordine de încercare: stânga,
//! apoi lacom/leneș cum cere tiparul), cât îi trebuie curățării. Merge pe `char`, nu pe octeți.
//!
//! Ce știe: concatenare, `|`, grupuri `( )` și `(?: )`, steagurile `(?i)`, `(?m)`, `(?s)` la începutul tiparului,
//! `* + ? {m} {m,} {m,n} {,n}` (și leneșe, cu `?` după), `.`, `^`, `$`, `\b`, `\B`, `\A`, `\Z`, clasele `[...]` (cu `^`,
//! intervale, `\d \D \s \S \w \W`), `\xHH`, `\n \t \r \f \v`, orice alt semn scăpat cu `\` e literal.
//! Ce nu știe (nu-i trebuie): priviri înainte/înapoi, trimiteri înapoi în tipar, grupuri cu nume.
//! Clasele `\w \d \s` și potrivirea fără majuscule urmează tabelele din `tabele.rs` (generate din Python).
use crate::tabele;
use alloc::string::String;
use alloc::vec;
use alloc::vec::Vec;

pub const I: u8 = 1;
pub const M: u8 = 2;
pub const S: u8 = 4;

fn in_tab(t: &[(u32, u32)], c: char) -> bool {
    let c = c as u32;
    let (mut lo, mut hi) = (0usize, t.len());
    while lo < hi {
        let mid = (lo + hi) / 2;
        if t[mid].1 < c {
            lo = mid + 1;
        } else if t[mid].0 > c {
            hi = mid;
        } else {
            return true;
        }
    }
    false
}
pub fn e_cuvant(c: char) -> bool {
    if c.is_ascii() {
        return c.is_ascii_alphanumeric() || c == '_';
    }
    in_tab(tabele::CUVANT, c)
}
pub fn e_cifra(c: char) -> bool {
    if c.is_ascii() {
        return c.is_ascii_digit();
    }
    in_tab(tabele::CIFRA, c)
}
pub fn e_spatiu(c: char) -> bool {
    in_tab(tabele::SPATIU, c)
}
/// Litera mică simplă (ca `Py_UNICODE_TOLOWER`), plus cele trei potriviri în plus ale lui Python (`ı`, `ſ`).
pub fn mic(c: char) -> char {
    if c.is_ascii() {
        return c.to_ascii_lowercase();
    }
    match c {
        '\u{131}' => 'i',
        '\u{17F}' => 's',
        _ => c.to_lowercase().next().unwrap_or(c),
    }
}
fn mare(c: char) -> char {
    if c.is_ascii() {
        return c.to_ascii_uppercase();
    }
    let mut u = c.to_uppercase();
    match (u.next(), u.next()) {
        (Some(x), None) => x,
        _ => c,
    }
}

#[derive(Clone, Debug)]
enum Item {
    Ch(char),
    Interval(char, char),
    Cifra(bool),
    Spatiu(bool),
    Cuvant(bool),
}
#[derive(Clone, Debug)]
struct Clasa {
    items: Vec<Item>,
    neg: bool,
}
impl Clasa {
    fn are(&self, c: char) -> bool {
        let mut ok = false;
        for it in &self.items {
            let x = match *it {
                Item::Ch(a) => a == c,
                Item::Interval(a, b) => a <= c && c <= b,
                Item::Cifra(p) => e_cifra(c) == p,
                Item::Spatiu(p) => e_spatiu(c) == p,
                Item::Cuvant(p) => e_cuvant(c) == p,
            };
            if x {
                ok = true;
                break;
            }
        }
        ok != self.neg
    }
}

#[derive(Clone, Debug)]
enum Nod {
    Gol,
    Ch(char),
    Punct,
    Clasa(Clasa),
    Bol,
    Eol,
    Inceput,
    Sfarsit,
    SfarsitZ,
    Granita(bool),
    Grup(Option<usize>, alloc::boxed::Box<Nod>),
    Sir(Vec<Nod>),
    Sau(Vec<Nod>),
    Rep(alloc::boxed::Box<Nod>, u32, Option<u32>, bool),
}

#[derive(Clone, Copy, Debug)]
enum Ins {
    Ch(char),
    Punct,
    Oricare,
    Clasa(usize),
    Bol,
    Eol,
    Inceput,
    Sfarsit,
    SfarsitZ,
    Granita(bool),
    Split(usize, usize),
    Jmp(usize),
    Save(usize),
    Gata,
}

pub struct Re {
    prog: Vec<Ins>,
    clase: Vec<Clasa>,
    pub grupuri: usize,
    icase: bool,
    /// primul semn, dacă tiparul trebuie să înceapă cu un semn anume (grăbește căutarea)
    primul: Option<char>,
    /// un semn care trebuie să fie în orice potrivire (dacă lipsește din restul textului, nu se mai caută)
    necesar: Option<char>,
    /// cel mai lung șir de semne care trebuie să fie, la rând, în orice potrivire
    sir_necesar: Vec<char>,
    /// nicio potrivire nu poate trece peste un `\n` (niciun pas al tiparului nu consumă `\n`)
    fara_nl: bool,
}

struct Parser<'a> {
    p: &'a [char],
    i: usize,
    grup: usize,
    steaguri: u8,
}

impl<'a> Parser<'a> {
    fn peek(&self) -> Option<char> {
        self.p.get(self.i).copied()
    }
    fn sau(&mut self) -> Nod {
        let mut v = vec![self.sir()];
        while self.peek() == Some('|') {
            self.i += 1;
            v.push(self.sir());
        }
        if v.len() == 1 { v.pop().unwrap() } else { Nod::Sau(v) }
    }
    fn sir(&mut self) -> Nod {
        let mut v = Vec::new();
        while let Some(c) = self.peek() {
            if c == '|' || c == ')' {
                break;
            }
            let a = self.atom();
            let a = self.cuantor(a);
            v.push(a);
        }
        if v.len() == 1 { v.pop().unwrap() } else { Nod::Sir(v) }
    }
    fn numar(&mut self) -> Option<u32> {
        let s = self.i;
        while self.peek().map_or(false, |c| c.is_ascii_digit()) {
            self.i += 1;
        }
        if s == self.i {
            return None;
        }
        let mut n: u32 = 0;
        for &c in &self.p[s..self.i] {
            n = n * 10 + (c as u32 - '0' as u32);
        }
        Some(n)
    }
    fn cuantor(&mut self, a: Nod) -> Nod {
        let (min, max) = match self.peek() {
            Some('*') => { self.i += 1; (0, None) }
            Some('+') => { self.i += 1; (1, None) }
            Some('?') => { self.i += 1; (0, Some(1)) }
            Some('{') => {
                let s = self.i;
                self.i += 1;
                let m = self.numar();
                let r = if self.peek() == Some('}') {
                    self.i += 1;
                    m.map(|m| (m, Some(m)))
                } else if self.peek() == Some(',') {
                    self.i += 1;
                    let n = self.numar();
                    if self.peek() == Some('}') {
                        self.i += 1;
                        Some((m.unwrap_or(0), n))
                    } else {
                        None
                    }
                } else {
                    None
                };
                match r {
                    Some(x) => x,
                    None => {
                        self.i = s;
                        return a;
                    }
                }
            }
            _ => return a,
        };
        let lenes = if self.peek() == Some('?') { self.i += 1; true } else { false };
        Nod::Rep(alloc::boxed::Box::new(a), min, max, lenes)
    }
    fn scapat(&mut self) -> char {
        let c = self.p[self.i];
        self.i += 1;
        match c {
            'n' => '\n',
            't' => '\t',
            'r' => '\r',
            'f' => '\u{c}',
            'v' => '\u{b}',
            'a' => '\u{7}',
            'x' => {
                let h: String = self.p[self.i..self.i + 2].iter().collect();
                self.i += 2;
                char::from_u32(u32::from_str_radix(&h, 16).expect("\\x")).unwrap()
            }
            _ => c,
        }
    }
    fn atom(&mut self) -> Nod {
        let c = self.p[self.i];
        self.i += 1;
        match c {
            '.' => Nod::Punct,
            '^' => if self.steaguri & M != 0 { Nod::Bol } else { Nod::Inceput },
            '$' => if self.steaguri & M != 0 { Nod::Eol } else { Nod::SfarsitZ },
            '(' => {
                let nr = if self.peek() == Some('?') {
                    self.i += 1;
                    let k = self.p[self.i];
                    self.i += 1;
                    if k == ':' {
                        None
                    } else {
                        // steaguri: (?m) (?i) (?s) — doar la începutul tiparului (verificat în `nou`)
                        let mut k = k;
                        loop {
                            match k {
                                'i' => self.steaguri |= I,
                                'm' => self.steaguri |= M,
                                's' => self.steaguri |= S,
                                ')' => return Nod::Gol,
                                _ => panic!("steag necunoscut"),
                            }
                            k = self.p[self.i];
                            self.i += 1;
                        }
                    }
                } else {
                    self.grup += 1;
                    Some(self.grup)
                };
                let n = self.sau();
                assert_eq!(self.peek(), Some(')'), "lipseste )");
                self.i += 1;
                Nod::Grup(nr, alloc::boxed::Box::new(n))
            }
            '[' => Nod::Clasa(self.clasa()),
            '\\' => {
                let k = self.p[self.i];
                match k {
                    'd' | 'D' | 's' | 'S' | 'w' | 'W' => {
                        self.i += 1;
                        let it = match k {
                            'd' => Item::Cifra(true),
                            'D' => Item::Cifra(false),
                            's' => Item::Spatiu(true),
                            'S' => Item::Spatiu(false),
                            'w' => Item::Cuvant(true),
                            _ => Item::Cuvant(false),
                        };
                        Nod::Clasa(Clasa { items: vec![it], neg: false })
                    }
                    'b' => { self.i += 1; Nod::Granita(true) }
                    'B' => { self.i += 1; Nod::Granita(false) }
                    'A' => { self.i += 1; Nod::Inceput }
                    'Z' => { self.i += 1; Nod::Sfarsit }
                    _ => Nod::Ch(self.scapat()),
                }
            }
            _ => Nod::Ch(c),
        }
    }
    fn clasa(&mut self) -> Clasa {
        let mut neg = false;
        if self.peek() == Some('^') {
            neg = true;
            self.i += 1;
        }
        let mut items = Vec::new();
        let mut primul = true;
        loop {
            let c = self.p[self.i];
            if c == ']' && !primul {
                self.i += 1;
                break;
            }
            primul = false;
            self.i += 1;
            let a = if c == '\\' {
                let k = self.p[self.i];
                match k {
                    'd' => { self.i += 1; items.push(Item::Cifra(true)); continue; }
                    'D' => { self.i += 1; items.push(Item::Cifra(false)); continue; }
                    's' => { self.i += 1; items.push(Item::Spatiu(true)); continue; }
                    'S' => { self.i += 1; items.push(Item::Spatiu(false)); continue; }
                    'w' => { self.i += 1; items.push(Item::Cuvant(true)); continue; }
                    'W' => { self.i += 1; items.push(Item::Cuvant(false)); continue; }
                    _ => self.scapat(),
                }
            } else {
                c
            };
            if self.peek() == Some('-') && self.p.get(self.i + 1).map_or(false, |&x| x != ']') {
                self.i += 1;
                let b = self.p[self.i];
                self.i += 1;
                let b = if b == '\\' { self.scapat() } else { b };
                items.push(Item::Interval(a, b));
            } else {
                items.push(Item::Ch(a));
            }
        }
        Clasa { items, neg }
    }
}

struct Compilator {
    prog: Vec<Ins>,
    clase: Vec<Clasa>,
    dotall: bool,
}
impl Compilator {
    fn pune(&mut self, i: Ins) -> usize {
        self.prog.push(i);
        self.prog.len() - 1
    }
    fn nod(&mut self, n: &Nod) {
        match n {
            Nod::Gol => {}
            Nod::Ch(c) => { self.pune(Ins::Ch(*c)); }
            Nod::Punct => { let i = if self.dotall { Ins::Oricare } else { Ins::Punct }; self.pune(i); }
            Nod::Clasa(c) => {
                self.clase.push(c.clone());
                let k = self.clase.len() - 1;
                self.pune(Ins::Clasa(k));
            }
            Nod::Bol => { self.pune(Ins::Bol); }
            Nod::Eol => { self.pune(Ins::Eol); }
            Nod::Inceput => { self.pune(Ins::Inceput); }
            Nod::Sfarsit => { self.pune(Ins::Sfarsit); }
            Nod::SfarsitZ => { self.pune(Ins::SfarsitZ); }
            Nod::Granita(b) => { self.pune(Ins::Granita(*b)); }
            Nod::Grup(nr, x) => {
                if let Some(g) = nr { self.pune(Ins::Save(2 * g)); }
                self.nod(x);
                if let Some(g) = nr { self.pune(Ins::Save(2 * g + 1)); }
            }
            Nod::Sir(v) => { for x in v { self.nod(x); } }
            Nod::Sau(v) => {
                let mut salturi = Vec::new();
                for (k, x) in v.iter().enumerate() {
                    if k + 1 < v.len() {
                        let sp = self.pune(Ins::Split(0, 0));
                        self.nod(x);
                        salturi.push(self.pune(Ins::Jmp(0)));
                        let urm = self.prog.len();
                        self.prog[sp] = Ins::Split(sp + 1, urm);
                    } else {
                        self.nod(x);
                    }
                }
                let fin = self.prog.len();
                for s in salturi { self.prog[s] = Ins::Jmp(fin); }
            }
            Nod::Rep(x, min, max, lenes) => {
                for _ in 0..*min { self.nod(x); }
                match max {
                    None => {
                        // x*  : L: split(corp, afară); corp; jmp L
                        let l = self.pune(Ins::Split(0, 0));
                        self.nod(x);
                        self.pune(Ins::Jmp(l));
                        let afara = self.prog.len();
                        self.prog[l] = if *lenes { Ins::Split(afara, l + 1) } else { Ins::Split(l + 1, afara) };
                    }
                    Some(mx) => {
                        // copiile opționale, una în alta: (x(x(x)?)?)?
                        let mut sp = Vec::new();
                        for _ in *min..*mx {
                            sp.push(self.pune(Ins::Split(0, 0)));
                            self.nod(x);
                        }
                        let fin = self.prog.len();
                        for s in sp {
                            self.prog[s] = if *lenes { Ins::Split(fin, s + 1) } else { Ins::Split(s + 1, fin) };
                        }
                    }
                }
            }
        }
    }
}

fn primul_semn(n: &Nod) -> Option<char> {
    match n {
        Nod::Ch(c) => Some(*c),
        Nod::Grup(_, x) => primul_semn(x),
        Nod::Sir(v) => v.first().and_then(primul_semn),
        Nod::Rep(x, min, _, _) if *min > 0 => primul_semn(x),
        _ => None,
    }
}

fn necesar(n: &Nod) -> Option<char> {
    match n {
        Nod::Ch(c) => Some(*c),
        Nod::Grup(_, x) => necesar(x),
        Nod::Sir(v) => v.iter().find_map(necesar),
        Nod::Rep(x, min, _, _) if *min > 0 => necesar(x),
        _ => None,
    }
}

/// Cel mai lung șir de semne literale, la rând, din partea de sus a tiparului (deci prezent în orice potrivire).
fn sir_necesar(n: &Nod) -> Vec<char> {
    let mut best: Vec<char> = Vec::new();
    let v: &[Nod] = match n {
        Nod::Sir(v) => v,
        Nod::Ch(_) => core::slice::from_ref(n),
        Nod::Grup(_, x) => return sir_necesar(x),
        _ => return best,
    };
    let mut cur: Vec<char> = Vec::new();
    for x in v {
        match x {
            Nod::Ch(c) => cur.push(*c),
            Nod::Gol | Nod::Bol | Nod::Eol | Nod::Inceput | Nod::Sfarsit | Nod::SfarsitZ | Nod::Granita(_) => {}
            _ => {
                if cur.len() > best.len() { best = core::mem::take(&mut cur); } else { cur.clear(); }
                let sub = sir_necesar(x);
                if matches!(x, Nod::Grup(..)) && sub.len() > best.len() { best = sub; }
            }
        }
    }
    if cur.len() > best.len() { best = cur; }
    best
}
/// Poate tiparul să consume un `\n`?
fn poate_nl(n: &Nod, dotall: bool) -> bool {
    match n {
        Nod::Ch(c) => *c == '\n',
        Nod::Punct => dotall,
        Nod::Clasa(c) => c.are('\n'),
        Nod::Grup(_, x) | Nod::Rep(x, _, _, _) => poate_nl(x, dotall),
        Nod::Sir(v) | Nod::Sau(v) => v.iter().any(|x| poate_nl(x, dotall)),
        _ => false,
    }
}

/// O potrivire: pozițiile (în semne) ale fiecărui grup; grupul 0 e toată potrivirea.
#[derive(Clone, Debug)]
pub struct Pot {
    pub cap: Vec<Option<usize>>,
}
impl Pot {
    pub fn g(&self, k: usize) -> Option<(usize, usize)> {
        match (self.cap[2 * k], self.cap[2 * k + 1]) {
            (Some(a), Some(b)) => Some((a, b)),
            _ => None,
        }
    }
    pub fn start(&self) -> usize { self.cap[0].unwrap() }
    pub fn end(&self) -> usize { self.cap[1].unwrap() }
}

enum Pas {
    Ramura(usize, usize),
    Pune(usize, Option<usize>),
}

impl Re {
    pub fn nou(tipar: &str) -> Re {
        Re::cu(tipar, 0)
    }
    pub fn cu(tipar: &str, steaguri: u8) -> Re {
        let p: Vec<char> = tipar.chars().collect();
        let mut ps = Parser { p: &p, i: 0, grup: 0, steaguri };
        let n = ps.sau();
        assert!(ps.i == p.len(), "tipar neinchis: {}", tipar);
        let st = ps.steaguri;
        let mut c = Compilator { prog: Vec::new(), clase: Vec::new(), dotall: st & S != 0 };
        c.pune(Ins::Save(0));
        c.nod(&n);
        c.pune(Ins::Save(1));
        c.pune(Ins::Gata);
        let primul = if st & I != 0 { None } else { primul_semn(&n) };
        let necesar = if st & I != 0 { None } else { necesar(&n) };
        let sir_necesar = if st & I != 0 { Vec::new() } else { sir_necesar(&n) };
        let fara_nl = !poate_nl(&n, st & S != 0);
        Re { prog: c.prog, clase: c.clase, grupuri: ps.grup, icase: st & I != 0, primul, necesar, sir_necesar, fara_nl }
    }

    fn la(&self, t: &[char], start: usize, stiva: &mut Vec<Pas>, cap: &mut Vec<Option<usize>>) -> Option<Pot> {
        cap.clear();
        cap.resize(2 * (self.grupuri + 1), None);
        stiva.clear();
        stiva.push(Pas::Ramura(0, start));
        while let Some(p) = stiva.pop() {
            let (mut pc, mut i) = match p {
                Pas::Ramura(pc, i) => (pc, i),
                Pas::Pune(k, v) => { cap[k] = v; continue; }
            };
            loop {
                match self.prog[pc] {
                    Ins::Ch(c) => {
                        match t.get(i) {
                            Some(&x) if x == c || (self.icase && mic(x) == mic(c)) => { i += 1; pc += 1; }
                            _ => break,
                        }
                    }
                    Ins::Punct => match t.get(i) { Some(&x) if x != '\n' => { i += 1; pc += 1; } _ => break },
                    Ins::Oricare => { if i < t.len() { i += 1; pc += 1; } else { break; } }
                    Ins::Clasa(k) => {
                        match t.get(i) {
                            Some(&x) => {
                                let cl = &self.clase[k];
                                let ok = cl.are(x) || (self.icase && (cl.are(mic(x)) || cl.are(mare(x))));
                                if ok { i += 1; pc += 1; } else { break; }
                            }
                            None => break,
                        }
                    }
                    Ins::Bol => { if i == 0 || t[i - 1] == '\n' { pc += 1; } else { break; } }
                    Ins::Eol => { if i == t.len() || t[i] == '\n' { pc += 1; } else { break; } }
                    Ins::Inceput => { if i == 0 { pc += 1; } else { break; } }
                    Ins::Sfarsit => { if i == t.len() { pc += 1; } else { break; } }
                    Ins::SfarsitZ => {
                        if i == t.len() || (i + 1 == t.len() && t[i] == '\n') { pc += 1; } else { break; }
                    }
                    Ins::Granita(b) => {
                        let a = i > 0 && e_cuvant(t[i - 1]);
                        let d = i < t.len() && e_cuvant(t[i]);
                        if (a != d) == b { pc += 1; } else { break; }
                    }
                    Ins::Split(x, y) => { stiva.push(Pas::Ramura(y, i)); pc = x; }
                    Ins::Jmp(x) => pc = x,
                    Ins::Save(k) => { stiva.push(Pas::Pune(k, cap[k])); cap[k] = Some(i); pc += 1; }
                    Ins::Gata => return Some(Pot { cap: cap.clone() }),
                }
            }
        }
        None
    }

    /// Prima potrivire care începe la `de` sau după (ca `re.search` de la o poziție).
    pub fn cauta_de(&self, t: &[char], de: usize) -> Option<Pot> {
        let mut stiva = Vec::new();
        let mut cap = Vec::new();
        if let Some(c) = self.necesar {
            if !t.get(de..).map_or(false, |r| r.contains(&c)) {
                return None;
            }
        }
        let mut s = de;
        // până unde se știe că rândul de la `s` are șirul necesar (doar când nicio potrivire nu trece de un rând)
        let mut viabil_pana: usize = 0;
        let pe_rand = self.fara_nl && self.sir_necesar.len() >= 2;
        while s <= t.len() {
            if pe_rand && s >= viabil_pana {
                let eol = t[s..].iter().position(|&x| x == '\n').map_or(t.len(), |k| s + k);
                let l = &self.sir_necesar;
                match t[s..eol].windows(l.len()).position(|w| w == &l[..]) {
                    Some(q) => viabil_pana = s + q + 1,
                    None => {
                        s = eol + 1;
                        continue;
                    }
                }
            }
            if let Some(c) = self.primul {
                match t[s..].iter().position(|&x| x == c) {
                    Some(k) => s += k,
                    None => return None,
                }
            }
            if let Some(p) = self.la(t, s, &mut stiva, &mut cap) {
                return Some(p);
            }
            s += 1;
        }
        None
    }
    pub fn cauta(&self, t: &[char]) -> Option<Pot> { self.cauta_de(t, 0) }
    pub fn exista(&self, t: &[char]) -> bool { self.cauta(t).is_some() }
    pub fn exista_str(&self, t: &str) -> bool { let v: Vec<char> = t.chars().collect(); self.exista(&v) }
    /// Potrivire pe tot textul (ca `re.fullmatch`): se încearcă doar de la 0 și trebuie să ajungă la capăt.
    pub fn tot(&self, t: &[char]) -> bool {
        // ca să fie la fel ca fullmatch (care caută o potrivire ce se termină la capăt, cu backtracking),
        // se adaugă la sfârșitul programului condiția de capăt
        let mut prog = self.prog.clone();
        let n = prog.len();
        prog[n - 1] = Ins::Sfarsit;
        prog.push(Ins::Gata);
        let r = Re { prog, clase: self.clase.clone(), grupuri: self.grupuri, icase: self.icase, primul: None, necesar: None, sir_necesar: Vec::new(), fara_nl: false };
        let (mut st, mut cap) = (Vec::new(), Vec::new());
        r.la(t, 0, &mut st, &mut cap).is_some()
    }
    /// Toate potrivirile, fără să se suprapună (ca `re.finditer`): după o potrivire goală, alta goală în același loc
    /// nu se mai ia (se caută de la semnul următor).
    pub fn toate(&self, t: &[char]) -> Vec<Pot> {
        let mut v = Vec::new();
        let mut de = 0;
        let mut gol_la: Option<usize> = None;
        while de <= t.len() {
            let p = match self.cauta_de(t, de) { Some(p) => p, None => break };
            let (a, b) = (p.start(), p.end());
            if a == b && gol_la == Some(a) {
                de = a + 1;
                continue;
            }
            gol_la = if a == b { Some(a) } else { None };
            de = b;
            v.push(p);
        }
        v
    }
    pub fn numara(&self, t: &[char]) -> usize { self.toate(t).len() }
    /// Înlocuire cu o funcție (ca `re.sub(tipar, funcție, text)`).
    pub fn inlocuieste_cu<F: FnMut(&[char], &Pot) -> String>(&self, t: &[char], mut f: F) -> Vec<char> {
        let mut o: Vec<char> = Vec::with_capacity(t.len());
        let mut ult = 0;
        for p in self.toate(t) {
            o.extend_from_slice(&t[ult..p.start()]);
            o.extend(f(t, &p).chars());
            ult = p.end();
        }
        o.extend_from_slice(&t[ult..]);
        o
    }
    /// Înlocuire cu un șir în care `\1`… înseamnă grupul (un grup nepotrivit dă șirul gol, ca în Python 3.5+).
    pub fn inlocuieste(&self, t: &[char], cu: &str) -> Vec<char> {
        let cu: Vec<char> = cu.chars().collect();
        self.inlocuieste_cu(t, |t, p| {
            let mut s = String::new();
            let mut k = 0;
            while k < cu.len() {
                if cu[k] == '\\' && k + 1 < cu.len() && cu[k + 1].is_ascii_digit() {
                    let g = cu[k + 1] as usize - '0' as usize;
                    if let Some((a, b)) = p.g(g) { s.extend(&t[a..b]); }
                    k += 2;
                } else {
                    s.push(cu[k]);
                    k += 1;
                }
            }
            s
        })
    }
    /// `re.split` cu grupuri: bucățile dintre potriviri și, între ele, grupurile fiecărei potriviri.
    pub fn imparte(&self, t: &[char]) -> Vec<Option<Vec<char>>> {
        let mut v = Vec::new();
        let mut ult = 0;
        for p in self.toate(t) {
            v.push(Some(t[ult..p.start()].to_vec()));
            for g in 1..=self.grupuri {
                v.push(p.g(g).map(|(a, b)| t[a..b].to_vec()));
            }
            ult = p.end();
        }
        v.push(Some(t[ult..].to_vec()));
        v
    }
}

/// Ca `re.escape`: pune `\` în fața semnelor care nu sunt litere, cifre sau `_` (din ASCII).
pub fn scapa(s: &str) -> String {
    let mut o = String::new();
    for c in s.chars() {
        if c.is_ascii() && !(c.is_ascii_alphanumeric() || c == '_') {
            o.push('\\');
        }
        o.push(c);
    }
    o
}
