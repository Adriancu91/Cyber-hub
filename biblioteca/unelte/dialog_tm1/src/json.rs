//! JSON mic, scris de noi (RFC 8259), luat din `curata_refdesk` / `sita_intern` (tot ale noastre); în plus `intrari` (cheile de sus ale unui obiect, cu bucata fiecăruia) și `sir_json` scris ca `json.dumps` din Python.
use alloc::string::String;
use alloc::vec::Vec;

#[derive(Debug, PartialEq)]
pub enum Val {
    Nul,
    Bool(bool),
    Num(f64),
    Sir(String),
    Lista(Vec<Val>),
    Obiect(Vec<(String, Val)>),
}

impl Val {
    pub fn camp(&self, k: &str) -> Option<&Val> {
        match self {
            Val::Obiect(v) => v.iter().find(|(a, _)| a == k).map(|(_, b)| b),
            _ => None,
        }
    }
    pub fn sir(&self) -> Option<&str> {
        match self {
            Val::Sir(s) => Some(s),
            _ => None,
        }
    }
}

struct P<'a> {
    b: &'a [u8],
    i: usize,
}

pub fn citeste(t: &str) -> Result<Val, &'static str> {
    let mut p = P { b: t.as_bytes(), i: 0 };
    let v = p.val(0)?;
    p.ws();
    if p.i != p.b.len() {
        return Err("rest dupa valoare");
    }
    Ok(v)
}

impl<'a> P<'a> {
    fn ws(&mut self) {
        while self.i < self.b.len() && matches!(self.b[self.i], b' ' | b'\t' | b'\n' | b'\r') {
            self.i += 1;
        }
    }
    fn val(&mut self, adanc: u32) -> Result<Val, &'static str> {
        if adanc > 64 {
            return Err("prea adanc");
        }
        self.ws();
        match self.b.get(self.i) {
            None => Err("sfarsit neasteptat"),
            Some(b'{') => {
                self.i += 1;
                let mut v = Vec::new();
                self.ws();
                if self.b.get(self.i) == Some(&b'}') {
                    self.i += 1;
                    return Ok(Val::Obiect(v));
                }
                loop {
                    self.ws();
                    let k = self.sir()?;
                    self.ws();
                    if self.b.get(self.i) != Some(&b':') {
                        return Err("lipseste :");
                    }
                    self.i += 1;
                    let x = self.val(adanc + 1)?;
                    v.push((k, x));
                    self.ws();
                    match self.b.get(self.i) {
                        Some(b',') => self.i += 1,
                        Some(b'}') => {
                            self.i += 1;
                            return Ok(Val::Obiect(v));
                        }
                        _ => return Err("obiect stricat"),
                    }
                }
            }
            Some(b'[') => {
                self.i += 1;
                let mut v = Vec::new();
                self.ws();
                if self.b.get(self.i) == Some(&b']') {
                    self.i += 1;
                    return Ok(Val::Lista(v));
                }
                loop {
                    v.push(self.val(adanc + 1)?);
                    self.ws();
                    match self.b.get(self.i) {
                        Some(b',') => self.i += 1,
                        Some(b']') => {
                            self.i += 1;
                            return Ok(Val::Lista(v));
                        }
                        _ => return Err("lista stricata"),
                    }
                }
            }
            Some(b'"') => Ok(Val::Sir(self.sir()?)),
            Some(b't') => self.cuvant("true", Val::Bool(true)),
            Some(b'f') => self.cuvant("false", Val::Bool(false)),
            Some(b'n') => self.cuvant("null", Val::Nul),
            Some(_) => self.numar(),
        }
    }
    fn cuvant(&mut self, w: &str, v: Val) -> Result<Val, &'static str> {
        if self.b[self.i..].starts_with(w.as_bytes()) {
            self.i += w.len();
            Ok(v)
        } else {
            Err("cuvant necunoscut")
        }
    }
    fn numar(&mut self) -> Result<Val, &'static str> {
        let s = self.i;
        while self.i < self.b.len() && matches!(self.b[self.i], b'-' | b'+' | b'.' | b'e' | b'E' | b'0'..=b'9') {
            self.i += 1;
        }
        let t = core::str::from_utf8(&self.b[s..self.i]).map_err(|_| "numar")?;
        t.parse::<f64>().map(Val::Num).map_err(|_| "numar stricat")
    }
    fn hex4(&mut self) -> Result<u32, &'static str> {
        if self.i + 4 > self.b.len() {
            return Err("\\u scurt");
        }
        let t = core::str::from_utf8(&self.b[self.i..self.i + 4]).map_err(|_| "\\u")?;
        self.i += 4;
        u32::from_str_radix(t, 16).map_err(|_| "\\u stricat")
    }
    fn sir(&mut self) -> Result<String, &'static str> {
        if self.b.get(self.i) != Some(&b'"') {
            return Err("lipseste \"");
        }
        self.i += 1;
        let mut o: Vec<u8> = Vec::new();
        loop {
            let c = *self.b.get(self.i).ok_or("sir neinchis")?;
            self.i += 1;
            match c {
                b'"' => break,
                b'\\' => {
                    let e = *self.b.get(self.i).ok_or("escape")?;
                    self.i += 1;
                    let ch: char = match e {
                        b'"' => '"',
                        b'\\' => '\\',
                        b'/' => '/',
                        b'b' => '\u{8}',
                        b'f' => '\u{c}',
                        b'n' => '\n',
                        b'r' => '\r',
                        b't' => '\t',
                        b'u' => {
                            let a = self.hex4()?;
                            let cp = if (0xD800..0xDC00).contains(&a) && self.b[self.i..].starts_with(b"\\u") {
                                self.i += 2;
                                let b2 = self.hex4()?;
                                if !(0xDC00..0xE000).contains(&b2) {
                                    return Err("surogat stricat");
                                }
                                0x10000 + ((a - 0xD800) << 10) + (b2 - 0xDC00)
                            } else {
                                a
                            };
                            char::from_u32(cp).unwrap_or('\u{FFFD}')
                        }
                        _ => return Err("escape necunoscut"),
                    };
                    let mut buf = [0u8; 4];
                    o.extend_from_slice(ch.encode_utf8(&mut buf).as_bytes());
                }
                _ => o.push(c),
            }
        }
        String::from_utf8(o).map_err(|_| "utf-8 stricat")
    }
}


/// Cheile de sus ale unui obiect JSON, cu locul valorii fiecăreia (`[început, sfârșit)` în octeți), fără să țină în
/// memorie tot arborele: fiecare valoare e citită și lăsată. Așa se poate trece printr-un fișier de sute de MB.
pub fn intrari(t: &str) -> Result<Vec<(String, usize, usize)>, &'static str> {
    let mut p = P { b: t.as_bytes(), i: 0 };
    let mut o = Vec::new();
    p.ws();
    if p.b.get(p.i) != Some(&b'{') {
        return Err("nu e obiect");
    }
    p.i += 1;
    p.ws();
    if p.b.get(p.i) == Some(&b'}') {
        p.i += 1;
    } else {
        loop {
            p.ws();
            let k = p.sir()?;
            p.ws();
            if p.b.get(p.i) != Some(&b':') {
                return Err("lipseste :");
            }
            p.i += 1;
            p.ws();
            let s = p.i;
            let _ = p.val(1)?;
            o.push((k, s, p.i));
            p.ws();
            match p.b.get(p.i) {
                Some(b',') => p.i += 1,
                Some(b'}') => {
                    p.i += 1;
                    break;
                }
                _ => return Err("obiect stricat"),
            }
        }
    }
    p.ws();
    if p.i != p.b.len() {
        return Err("rest dupa valoare");
    }
    Ok(o)
}

/// Elementele de sus ale unei liste JSON, cu locul fiecăruia (`[început, sfârșit)` în octeți), fără tot arborele în
/// memorie (ca [`intrari`], pentru `self-dialogs.json`, care e o listă).
pub fn elemente(t: &str) -> Result<Vec<(usize, usize)>, &'static str> {
    let mut p = P { b: t.as_bytes(), i: 0 };
    let mut o = Vec::new();
    p.ws();
    if p.b.get(p.i) != Some(&b'[') {
        return Err("nu e lista");
    }
    p.i += 1;
    p.ws();
    if p.b.get(p.i) == Some(&b']') {
        p.i += 1;
    } else {
        loop {
            p.ws();
            let s = p.i;
            let _ = p.val(1)?;
            o.push((s, p.i));
            p.ws();
            match p.b.get(p.i) {
                Some(b',') => p.i += 1,
                Some(b']') => {
                    p.i += 1;
                    break;
                }
                _ => return Err("lista stricata"),
            }
        }
    }
    p.ws();
    if p.i != p.b.len() {
        return Err("rest dupa valoare");
    }
    Ok(o)
}

/// Un șir scris ca JSON, la octet ca `json.dumps(..., ensure_ascii=False)` din Python
/// (`\b` și `\f` cu litera lor, celelalte semne de control ca `\u00xx`).
pub fn sir_json(t: &str) -> String {
    let mut o = String::with_capacity(t.len() + 2);
    o.push('"');
    for c in t.chars() {
        match c {
            '"' => o.push_str("\\\""),
            '\\' => o.push_str("\\\\"),
            '\n' => o.push_str("\\n"),
            '\r' => o.push_str("\\r"),
            '\t' => o.push_str("\\t"),
            '\u{8}' => o.push_str("\\b"),
            '\u{c}' => o.push_str("\\f"),
            c if (c as u32) < 0x20 => {
                const H: &[u8; 16] = b"0123456789abcdef";
                let n = c as u32;
                o.push_str("\\u00");
                o.push(H[(n >> 4) as usize] as char);
                o.push(H[(n & 15) as usize] as char);
            }
            c => o.push(c),
        }
    }
    o.push('"');
    o
}
