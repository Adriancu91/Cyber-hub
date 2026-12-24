//! `alege_titluri`: raftul „ales” după o listă de titluri (pasul B8, `biblioteca/rafturi/rationament-fapte.md` §1).
//!
//! Două lucruri, aceleași la fiecare rulare:
//! 1. [`pagina_din_xml`] + [`legaturi`]: dintr-o bucată de arhivă wiki (XML-ul desfăcut al unui flux bz2), textul paginii cu
//!    un `id` dat, apoi țintele legăturilor `[[…]]` din spațiul principal: fără `:` (alte spații, alte limbi), fără ce
//!    urmează după `|` sau `#`, `_` → spațiu, spațiile de la capete tăiate, prima literă mare, fiecare o singură dată, în
//!    ordinea în care apar.
//! 2. [`alege`]: din `rafturi.tsv` (`id⇥titlu⇥…`, scris de `raft` din `e25-pachete`) rândurile al căror titlu e în listă.
//! Nu schimbă niciun text și nu scrie nimic din pagini în afara listei de titluri.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

/// Entitățile XML ale arhivei (`&lt;` `&gt;` `&amp;` `&quot;` `&#39;` / `&apos;`); restul rămâne cum e.
pub fn decodeaza_xml(s: &str) -> String {
    let mut o = String::with_capacity(s.len());
    let mut r = s;
    while let Some(p) = r.find('&') {
        o.push_str(&r[..p]);
        r = &r[p..];
        let mut gasit = false;
        for (e, c) in [("&lt;", '<'), ("&gt;", '>'), ("&quot;", '"'), ("&#39;", '\''), ("&apos;", '\''), ("&amp;", '&')] {
            if r.starts_with(e) { o.push(c); r = &r[e.len()..]; gasit = true; break; }
        }
        if !gasit { o.push('&'); r = &r[1..]; }
    }
    o.push_str(r);
    o
}

/// Textul (decodat) al paginii cu `id`-ul dat (primul `<id>` din `<page>`), dacă e în bucată.
pub fn pagina_din_xml(xml: &str, id: u64) -> Option<String> {
    let cauta = alloc::format!("<id>{}</id>", id);
    let mut r = xml;
    while let Some(a) = r.find("<page>") {
        let rest = &r[a..];
        let z = rest.find("</page>").map(|z| z + 7).unwrap_or(rest.len());
        let pg = &rest[..z];
        let primul_id = pg.find("<id>").map(|p| &pg[p..]).and_then(|q| q.find("</id>").map(|e| &q[..e + 5]));
        if primul_id == Some(cauta.as_str()) {
            let t = pg.find("<text")?;
            let t = &pg[t..];
            let inceput = t.find('>')? + 1;
            if t[..inceput].ends_with("/>") { return Some(String::new()); }
            let sfarsit = t.find("</text>")?;
            return Some(decodeaza_xml(&t[inceput..sfarsit]));
        }
        r = &rest[z..];
    }
    None
}

/// Țintele legăturilor din spațiul principal (regula 1 de sus).
pub fn legaturi(text: &str) -> Vec<String> {
    let mut o: Vec<String> = Vec::new();
    let mut r = text;
    while let Some(p) = r.find("[[") {
        r = &r[p + 2..];
        let z = match r.find("]]") { Some(z) => z, None => break };
        let tinta = &r[..z];
        let tinta = tinta.split(|c| c == '|' || c == '#').next().unwrap_or("");
        let tinta: String = tinta.chars().map(|c| if c == '_' { ' ' } else { c }).collect();
        let tinta = tinta.trim();
        if !tinta.is_empty() && !tinta.contains(':') && !tinta.contains('[') {
            let mut ch = tinta.chars();
            let mut t = String::new();
            if let Some(c0) = ch.next() { for u in c0.to_uppercase() { t.push(u); } }
            t.push_str(ch.as_str());
            if !o.contains(&t) { o.push(t); }
        }
        r = &r[z + 2..];
    }
    o
}

/// Rândurile din `rafturi.tsv` cu titlul (coloana a doua) în listă; întoarce și titlurile din listă negăsite.
pub fn alege<'a>(lista: &[String], rafturi: &'a str) -> (Vec<&'a str>, Vec<String>) {
    let mut gasite = Vec::new();
    let mut vazute: Vec<&str> = Vec::new();
    for rand in rafturi.lines() {
        let mut c = rand.split('\t');
        let _id = c.next();
        if let Some(t) = c.next() {
            if lista.iter().any(|x| x == t) { gasite.push(rand); vazute.push(t); }
        }
    }
    let lipsa = lista.iter().filter(|x| !vazute.iter().any(|v| v == x)).cloned().collect();
    (gasite, lipsa)
}
