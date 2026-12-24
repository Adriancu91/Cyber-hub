//! Ghicirea limbii (REGULI-CURATARE.md §4): română / engleză / altceva / scurt, din trigramele de litere. Tabelele
//! (`tabele_limba.rs`) sunt numărători făcute din UD_Romanian-RRT și UD_English-EWT (CC BY-SA 4.0), împărțirea `train`.

use crate::dubluri::mic;
use crate::litere::e_litera;
use crate::tabele_limba::{CHEI, EN, NEVAZUT_EN, NEVAZUT_RO, RO};
use alloc::string::String;
use alloc::vec::Vec;

/// Sub atâtea litere: „scurt” (nu se ghicește).
pub const MIN_LITERE: usize = 10;
/// Media pe trigramă (la mie) sub care textul e „altceva”: aleasă pe `dev` (`unelte/proba_limba.py`); nu se mai schimbă.
pub const PRAG_MII: i64 = -7875;

/// Textul normalizat: literele (§0) făcute mici, orice altceva un singur spațiu, fără spațiu la capete.
pub fn norm(t: &str) -> Vec<char> {
    let mut out = Vec::new();
    let mut sp = true;
    for c in t.chars() {
        if e_litera(c) {
            out.push(mic(c));
            sp = false;
        } else if !sp {
            out.push(' ');
            sp = true;
        }
    }
    if out.last() == Some(&' ') {
        out.pop();
    }
    out
}

pub struct Tabel {
    chei: Vec<[char; 3]>,
}

impl Tabel {
    pub fn nou() -> Tabel {
        let c: Vec<char> = CHEI.chars().collect();
        Tabel { chei: c.chunks(3).map(|x| [x[0], x[1], x[2]]).collect() }
    }
    fn val(&self, g: &[char; 3]) -> (i64, i64) {
        match self.chei.binary_search(g) {
            Ok(i) => (RO[i] as i64, EN[i] as i64),
            Err(_) => (NEVAZUT_RO as i64, NEVAZUT_EN as i64),
        }
    }
}

#[derive(Clone, Debug, PartialEq)]
pub struct Verdict {
    pub limba: &'static str,
    pub litere: usize,
    pub trigrame: usize,
    pub ro_mii: i64,
    pub en_mii: i64,
}

pub fn ghiceste(tab: &Tabel, text: &str) -> Verdict {
    ghiceste_cu(tab, text, PRAG_MII)
}

/// Ca `ghiceste`, cu pragul „altceva” dat (sita folosește unul pentru texte întregi, §5).
pub fn ghiceste_cu(tab: &Tabel, text: &str, prag: i64) -> Verdict {
    let n0 = norm(text);
    let litere = n0.iter().filter(|&&c| c != ' ').count();
    let mut s = Vec::with_capacity(n0.len() + 2);
    s.push(' ');
    s.extend_from_slice(&n0);
    s.push(' ');
    let (mut sro, mut sen, mut n) = (0i64, 0i64, 0usize);
    if s.len() >= 3 {
        for w in s.windows(3) {
            let (a, b) = tab.val(&[w[0], w[1], w[2]]);
            sro += a;
            sen += b;
            n += 1;
        }
    }
    let (mro, men) = if n > 0 { (sro.div_euclid(n as i64), sen.div_euclid(n as i64)) } else { (0, 0) };
    let limba = if litere < MIN_LITERE {
        "scurt"
    } else {
        let (best, mb) = if sro > sen { ("ro", mro) } else { ("en", men) };
        if mb >= prag { best } else { "altceva" }
    };
    Verdict { limba, litere, trigrame: n, ro_mii: mro, en_mii: men }
}

/// Pentru `curata --limba`: un rând pe text și rezumatul.
pub fn raport(docs: &[(String, String)]) -> (String, String) {
    use crate::jurnal::sir_json;
    use alloc::format;
    let tab = Tabel::nou();
    let mut r = String::new();
    let mut nr = [0usize; 4];
    for (id, t) in docs {
        let v = ghiceste(&tab, t);
        r.push_str("{\"id\":");
        sir_json(&mut r, id.chars());
        r.push_str(&format!(
            ",\"limba\":\"{}\",\"litere\":{},\"trigrame\":{},\"ro_mii\":{},\"en_mii\":{}}}\n",
            v.limba, v.litere, v.trigrame, v.ro_mii, v.en_mii
        ));
        nr[["ro", "en", "altceva", "scurt"].iter().position(|&x| x == v.limba).unwrap()] += 1;
    }
    let rez = format!(
        "{{\n \"format\": \"curatare-limba\",\n \"versiune\": 1,\n \"documente\": {},\n \"ro\": {},\n \"en\": {},\n \"altceva\": {},\n \"scurt\": {},\n \"prag_mii\": {},\n \"min_litere\": {}\n}}\n",
        docs.len(), nr[0], nr[1], nr[2], nr[3], PRAG_MII, MIN_LITERE
    );
    (r, rez)
}
