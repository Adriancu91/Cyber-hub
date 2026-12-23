//! Un cititor JSON mic, doar pentru teste (vectorii sunt ASCII, cu `\uXXXX`). Numerele rămân ca text, ca să se citească
//! exact (`f64::from_str` pe forma scurtă scrisă de Python dă același număr).
#![allow(dead_code)]

use std::collections::BTreeMap;

#[derive(Debug, Clone)]
pub enum J {
    Nul,
    Bool(bool),
    Num(String),
    Text(String),
    Lista(Vec<J>),
    Obiect(Vec<(String, J)>),
}

impl J {
    pub fn get(&self, k: &str) -> &J {
        match self {
            J::Obiect(v) => v.iter().find(|e| e.0 == k).map(|e| &e.1).unwrap_or(&J::Nul),
            _ => &J::Nul,
        }
    }
    pub fn are(&self, k: &str) -> bool {
        matches!(self, J::Obiect(v) if v.iter().any(|e| e.0 == k))
    }
    pub fn s(&self) -> &str {
        match self {
            J::Text(s) => s,
            _ => panic!("nu e text: {:?}", self),
        }
    }
    pub fn b(&self) -> bool {
        match self {
            J::Bool(b) => *b,
            _ => panic!("nu e bool: {:?}", self),
        }
    }
    pub fn f(&self) -> f64 {
        match self {
            J::Num(s) => s.parse().unwrap(),
            _ => panic!("nu e număr: {:?}", self),
        }
    }
    pub fn i(&self) -> i64 {
        match self {
            J::Num(s) => s.parse().unwrap(),
            _ => panic!("nu e întreg: {:?}", self),
        }
    }
    pub fn l(&self) -> &[J] {
        match self {
            J::Lista(v) => v,
            _ => panic!("nu e listă: {:?}", self),
        }
    }
    pub fn o(&self) -> &[(String, J)] {
        match self {
            J::Obiect(v) => v,
            _ => panic!("nu e obiect: {:?}", self),
        }
    }
    pub fn nul(&self) -> bool {
        matches!(self, J::Nul)
    }
    pub fn harta_text(&self) -> BTreeMap<String, String> {
        self.o()
            .iter()
            .map(|(k, v)| (k.clone(), v.s().to_string()))
            .collect()
    }
}

pub fn citeste(s: &str) -> J {
    let b = s.as_bytes();
    let mut i = 0;
    let v = valoare(b, &mut i);
    spatii(b, &mut i);
    assert_eq!(i, b.len(), "text în plus după JSON");
    v
}

fn spatii(b: &[u8], i: &mut usize) {
    while *i < b.len() && matches!(b[*i], b' ' | b'\n' | b'\r' | b'\t') {
        *i += 1;
    }
}

fn valoare(b: &[u8], i: &mut usize) -> J {
    spatii(b, i);
    match b[*i] {
        b'{' => {
            *i += 1;
            let mut v = Vec::new();
            spatii(b, i);
            if b[*i] == b'}' {
                *i += 1;
                return J::Obiect(v);
            }
            loop {
                spatii(b, i);
                let k = text(b, i);
                spatii(b, i);
                assert_eq!(b[*i], b':');
                *i += 1;
                v.push((k, valoare(b, i)));
                spatii(b, i);
                match b[*i] {
                    b',' => *i += 1,
                    b'}' => {
                        *i += 1;
                        return J::Obiect(v);
                    }
                    c => panic!("așteptam , sau }} la {}: {}", i, c as char),
                }
            }
        }
        b'[' => {
            *i += 1;
            let mut v = Vec::new();
            spatii(b, i);
            if b[*i] == b']' {
                *i += 1;
                return J::Lista(v);
            }
            loop {
                v.push(valoare(b, i));
                spatii(b, i);
                match b[*i] {
                    b',' => *i += 1,
                    b']' => {
                        *i += 1;
                        return J::Lista(v);
                    }
                    c => panic!("așteptam , sau ] la {}: {}", i, c as char),
                }
            }
        }
        b'"' => J::Text(text(b, i)),
        b't' => {
            *i += 4;
            J::Bool(true)
        }
        b'f' => {
            *i += 5;
            J::Bool(false)
        }
        b'n' => {
            *i += 4;
            J::Nul
        }
        _ => {
            let st = *i;
            while *i < b.len() && matches!(b[*i], b'-' | b'+' | b'.' | b'e' | b'E' | b'0'..=b'9') {
                *i += 1;
            }
            J::Num(std::str::from_utf8(&b[st..*i]).unwrap().to_string())
        }
    }
}

fn hex4(b: &[u8], i: usize) -> u32 {
    u32::from_str_radix(std::str::from_utf8(&b[i..i + 4]).unwrap(), 16).unwrap()
}

fn text(b: &[u8], i: &mut usize) -> String {
    assert_eq!(b[*i], b'"');
    *i += 1;
    let mut s = String::new();
    loop {
        let c = b[*i];
        *i += 1;
        match c {
            b'"' => return s,
            b'\\' => {
                let e = b[*i];
                *i += 1;
                match e {
                    b'"' => s.push('"'),
                    b'\\' => s.push('\\'),
                    b'/' => s.push('/'),
                    b'b' => s.push('\u{8}'),
                    b'f' => s.push('\u{c}'),
                    b'n' => s.push('\n'),
                    b'r' => s.push('\r'),
                    b't' => s.push('\t'),
                    b'u' => {
                        let mut u = hex4(b, *i);
                        *i += 4;
                        if (0xD800..0xDC00).contains(&u) {
                            assert_eq!(&b[*i..*i + 2], b"\\u");
                            let lo = hex4(b, *i + 2);
                            *i += 6;
                            u = 0x10000 + ((u - 0xD800) << 10) + (lo - 0xDC00);
                        }
                        s.push(char::from_u32(u).expect("surogat singur"));
                    }
                    _ => panic!("escape necunoscut"),
                }
            }
            _ => s.push(c as char),
        }
    }
}
