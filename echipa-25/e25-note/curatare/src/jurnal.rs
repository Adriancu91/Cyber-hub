//! Jurnalul de corecturi, lista cazurilor ambigue și rezumatul în cifre (formatul în `JURNAL-CORECTURI.md`).
//! JSON scris ca `json.dumps(ensure_ascii=False)` al lui Python: rândurile cu `separators=(",", ":")`, rezumatul cu
//! `indent=1`. Și întoarcerea: din text curățat + jurnal, textul de la început (proba că jurnalul e complet).

use crate::{Pas, REGULI};
use alloc::collections::BTreeMap;
use alloc::format;
use alloc::string::String;
use alloc::vec::Vec;

pub fn sir_json(out: &mut String, s: impl IntoIterator<Item = char>) {
    out.push('"');
    for c in s {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            '\n' => out.push_str("\\n"),
            '\r' => out.push_str("\\r"),
            '\t' => out.push_str("\\t"),
            '\u{8}' => out.push_str("\\b"),
            '\u{c}' => out.push_str("\\f"),
            c if (c as u32) < 0x20 => out.push_str(&format!("\\u{:04x}", c as u32)),
            c => out.push(c),
        }
    }
    out.push('"');
}

fn rand_col(t: &[char], poz: usize) -> (usize, usize) {
    let mut r = 1;
    let mut ult: Option<usize> = None;
    for (i, &c) in t[..poz].iter().enumerate() {
        if c == '\n' {
            r += 1;
            ult = Some(i);
        }
    }
    let col = match ult {
        Some(k) => poz - k,
        None => poz + 1,
    };
    (r, col)
}

/// Rândurile și coloanele tuturor pozițiilor cerute, într-o singură trecere (pozițiile crescătoare).
fn locuri(t: &[char], poz: &[usize]) -> Vec<(usize, usize)> {
    let mut r = Vec::with_capacity(poz.len());
    let mut rand = 1;
    let mut ult: Option<usize> = None;
    let mut i = 0;
    for &p in poz {
        if p < i {
            r.push(rand_col(t, p));
            continue;
        }
        while i < p {
            if t[i] == '\n' {
                rand += 1;
                ult = Some(i);
            }
            i += 1;
        }
        r.push((rand, match ult { Some(k) => p - k, None => p + 1 }));
    }
    r
}

pub fn jurnal(pasi: &[Pas]) -> String {
    let mut o = String::new();
    for p in pasi {
        let poz: Vec<usize> = p.sch.iter().map(|s| s.poz).collect();
        let loc = locuri(&p.text, &poz);
        for (k, (s, (r, c))) in p.sch.iter().zip(loc).enumerate() {
            o.push_str(&format!("{{\"pas\":{},\"regula\":", p.nr));
            sir_json(&mut o, p.regula_sch(k).chars());
            o.push_str(&format!(",\"poz\":{},\"rand\":{},\"col\":{},\"era\":", s.poz, r, c));
            sir_json(&mut o, p.text[s.poz..s.poz + s.lung].iter().copied());
            o.push_str(",\"este\":");
            sir_json(&mut o, s.nou.iter().copied());
            o.push_str("}\n");
        }
    }
    o
}

pub fn ambigue(pasi: &[Pas]) -> String {
    let mut o = String::new();
    for p in pasi {
        let poz: Vec<usize> = p.amb.iter().map(|s| s.poz).collect();
        let loc = locuri(&p.text, &poz);
        for (a, (r, c)) in p.amb.iter().zip(loc) {
            o.push_str(&format!("{{\"pas\":{},\"regula\":", p.nr));
            sir_json(&mut o, p.regula.chars());
            o.push_str(&format!(",\"poz\":{},\"rand\":{},\"col\":{},\"text\":", a.poz, r, c));
            sir_json(&mut o, p.text[a.poz..a.poz + a.lung].iter().copied());
            o.push_str(",\"motiv\":");
            sir_json(&mut o, a.motiv.chars());
            o.push_str("}\n");
        }
    }
    o
}

pub fn rezumat(intrare: &[char], iesire: &[char], pasi: &[Pas]) -> String {
    let mut lista: Vec<&str> = REGULI.to_vec();
    if pasi.iter().any(|p| p.regula == "forma.lipire_rand") {
        lista.push("forma.lipire_rand");
    }
    let mut reg = alloc::vec![0usize; lista.len()];
    let mut amb: BTreeMap<&str, usize> = BTreeMap::new();
    for p in pasi {
        for j in 0..p.sch.len() {
            let k = lista.iter().position(|&r| r == p.regula_sch(j)).unwrap();
            reg[k] += 1;
        }
        for a in &p.amb {
            *amb.entry(a.motiv).or_insert(0) += 1;
        }
    }
    let mut o = String::new();
    o.push_str("{\n \"format\": \"curatare-rezumat\",\n \"versiune\": 1,\n");
    o.push_str(&format!(" \"caractere_intrare\": {},\n \"caractere_iesire\": {},\n", intrare.len(), iesire.len()));
    o.push_str(&format!(" \"corecturi\": {},\n \"reguli\": {{\n", reg.iter().sum::<usize>()));
    for (i, r) in lista.iter().enumerate() {
        o.push_str("  ");
        sir_json(&mut o, r.chars());
        o.push_str(&format!(": {}{}\n", reg[i], if i + 1 < lista.len() { "," } else { "" }));
    }
    o.push_str(&format!(" }},\n \"ambigue\": {},\n \"ambigue_pe_motiv\": ", amb.values().sum::<usize>()));
    if amb.is_empty() {
        o.push_str("{},\n");
    } else {
        o.push_str("{\n");
        let n = amb.len();
        for (i, (m, v)) in amb.iter().enumerate() {
            o.push_str("  ");
            sir_json(&mut o, m.chars());
            o.push_str(&format!(": {}{}\n", v, if i + 1 < n { "," } else { "" }));
        }
        o.push_str(" },\n");
    }
    let pierdute = iesire.iter().filter(|&&c| c == '\u{FFFD}').count();
    o.push_str(&format!(" \"semne_pierdute_U+FFFD\": {}\n}}\n", pierdute));
    o
}

/// O intrare de jurnal citită dintr-un rând.
#[derive(Clone, Debug, PartialEq)]
pub struct Intrare {
    pub pas: u64,
    pub regula: String,
    pub poz: u64,
    pub era: Vec<char>,
    pub este: Vec<char>,
}

struct Cit<'a> {
    s: &'a [char],
    i: usize,
}

impl<'a> Cit<'a> {
    fn sari(&mut self) {
        while self.i < self.s.len() && matches!(self.s[self.i], ' ' | '\t' | '\r' | '\n') {
            self.i += 1;
        }
    }
    fn vine(&mut self, c: char) -> Result<(), String> {
        self.sari();
        if self.s.get(self.i) == Some(&c) {
            self.i += 1;
            Ok(())
        } else {
            Err(format!("aștept „{}” la semnul {}", c, self.i))
        }
    }
    fn hex4(&mut self) -> Result<u32, String> {
        let mut v = 0;
        for _ in 0..4 {
            let d = self.s.get(self.i).and_then(|c| c.to_digit(16)).ok_or_else(|| String::from("\\u greșit"))?;
            v = v * 16 + d;
            self.i += 1;
        }
        Ok(v)
    }
    fn sir(&mut self) -> Result<Vec<char>, String> {
        self.vine('"')?;
        let mut r = Vec::new();
        loop {
            let c = *self.s.get(self.i).ok_or_else(|| String::from("șir neterminat"))?;
            self.i += 1;
            match c {
                '"' => return Ok(r),
                '\\' => {
                    let e = *self.s.get(self.i).ok_or_else(|| String::from("șir neterminat"))?;
                    self.i += 1;
                    r.push(match e {
                        '"' => '"',
                        '\\' => '\\',
                        '/' => '/',
                        'n' => '\n',
                        'r' => '\r',
                        't' => '\t',
                        'b' => '\u{8}',
                        'f' => '\u{c}',
                        'u' => {
                            let a = self.hex4()?;
                            let v = if (0xD800..0xDC00).contains(&a) && self.s.get(self.i) == Some(&'\\') && self.s.get(self.i + 1) == Some(&'u') {
                                self.i += 2;
                                let b = self.hex4()?;
                                0x10000 + ((a - 0xD800) << 10) + (b - 0xDC00)
                            } else {
                                a
                            };
                            char::from_u32(v).ok_or_else(|| String::from("\\u fără semn"))?
                        }
                        _ => return Err(String::from("scăpare necunoscută")),
                    });
                }
                c => r.push(c),
            }
        }
    }
    fn numar(&mut self) -> Result<u64, String> {
        self.sari();
        let a = self.i;
        let mut v: u64 = 0;
        while let Some(d) = self.s.get(self.i).and_then(|c| c.to_digit(10)) {
            v = v.checked_mul(10).and_then(|v| v.checked_add(d as u64)).ok_or_else(|| String::from("număr prea mare"))?;
            self.i += 1;
        }
        if self.i == a {
            return Err(format!("aștept un număr la semnul {}", a));
        }
        Ok(v)
    }
}

/// O valoare dintr-un obiect JSON plat.
#[derive(Clone, Debug, PartialEq)]
pub enum Val {
    Sir(Vec<char>),
    Nr(u64),
    Nul,
}

/// Citește un obiect JSON plat (valori: șiruri, numere naturale, null), cu cheile în ordine.
pub fn obiect_plat(rand: &str) -> Result<Vec<(String, Val)>, String> {
    let s: Vec<char> = rand.chars().collect();
    let mut c = Cit { s: &s, i: 0 };
    let mut r = Vec::new();
    c.vine('{')?;
    c.sari();
    if c.s.get(c.i) == Some(&'}') {
        return Ok(r);
    }
    loop {
        c.sari();
        let k: String = c.sir()?.into_iter().collect();
        c.vine(':')?;
        c.sari();
        let v = match c.s.get(c.i) {
            Some('"') => Val::Sir(c.sir()?),
            Some('n') if c.s[c.i..].starts_with(&['n', 'u', 'l', 'l']) => {
                c.i += 4;
                Val::Nul
            }
            _ => Val::Nr(c.numar()?),
        };
        r.push((k, v));
        c.sari();
        match c.s.get(c.i) {
            Some(',') => c.i += 1,
            Some('}') => break,
            _ => return Err(format!("aștept „,” sau „}}” la semnul {}", c.i)),
        }
    }
    Ok(r)
}

/// Citește un rând de jurnal (cheile necunoscute, de ex. `nota` la îndreptările de mână, se sar).
pub fn citeste_intrare(rand: &str) -> Result<Intrare, String> {
    let mut e = Intrare { pas: 0, regula: String::new(), poz: 0, era: Vec::new(), este: Vec::new() };
    let mut are = [false; 4];
    for (k, v) in obiect_plat(rand)? {
        match (k.as_str(), v) {
            ("pas", Val::Nr(n)) => { e.pas = n; are[0] = true; }
            ("poz", Val::Nr(n)) => { e.poz = n; are[1] = true; }
            ("era", Val::Sir(x)) => { e.era = x; are[2] = true; }
            ("este", Val::Sir(x)) => { e.este = x; are[3] = true; }
            ("regula", Val::Sir(x)) => e.regula = x.into_iter().collect(),
            ("pas" | "poz" | "era" | "este" | "regula", _) => return Err(format!("cheia {} are alt fel de valoare", k)),
            _ => {}
        }
    }
    if are.iter().any(|&a| !a) {
        return Err(String::from("lipsește pas, poz, era sau este"));
    }
    Ok(e)
}

/// Întoarce corecturile: pașii de la ultimul la primul; într-un pas, `poz` e în textul de la intrarea pasului, deci
/// în ieșire se mută cu cât au schimbat lungimea intrările dinaintea ei din același pas.
pub fn intoarce(iesire: &str, jurnal: &str) -> Result<String, String> {
    let mut es: Vec<Intrare> = Vec::new();
    for r in jurnal.split('\n') {
        if !r.is_empty() {
            es.push(citeste_intrare(r)?);
        }
    }
    let mut nr: Vec<u64> = es.iter().map(|e| e.pas).collect();
    nr.sort_unstable();
    nr.dedup();
    let mut t: Vec<char> = iesire.chars().collect();
    for &n in nr.iter().rev() {
        let mut mut_: i64 = 0;
        let mut loc: Vec<(usize, &Intrare)> = Vec::new();
        for e in es.iter().filter(|e| e.pas == n) {
            let q = e.poz as i64 + mut_;
            if q < 0 {
                return Err(String::from("poziție nevalidă"));
            }
            loc.push((q as usize, e));
            mut_ += e.este.len() as i64 - e.era.len() as i64;
        }
        for &(q, e) in loc.iter().rev() {
            if q + e.este.len() > t.len() || t[q..q + e.este.len()] != e.este[..] {
                return Err(format!("pasul {}: la {} nu e ce scrie în jurnal", n, q));
            }
            t.splice(q..q + e.este.len(), e.era.iter().copied());
        }
    }
    Ok(t.into_iter().collect())
}
