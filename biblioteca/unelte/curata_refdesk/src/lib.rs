//! `curata_refdesk`: curățarea firelor din arhivele „Reference desk” ale Wikipediei EN (rețeta `discutii-en` D1).
//!
//! Regulile sunt cele din `biblioteca/rafturi/discutii.md` §3–§3d, scrise înainte de program și probate pe trei probe de
//! câte 30 de fire: **R1–R9** (semnături, nume, legături rupte, blocuri cu spațiu în față, citate lungi după Î24, fire
//! rupte, medicină, cele două condiții Î2/Î10, adulți și jigniri), **F1–F15** (îndreptările după proba a doua și a treia)
//! și **R10** (orice adresă IP rămasă → firul afară). Programul urmează pas cu pas martorul Python
//! (`retete/discutii-en/martor/curata_proba3.py` + `curata_proba4.py`) și trebuie să scoată exact ce scoate el
//! (`tests/compara.sh`). Nu rescrie nimic din textul oamenilor: doar scoate marcaj, semnături și nume.
//!
//! Biblioteca e `no_std + alloc`; programul `src/bin/curata_refdesk.rs` (cu `std`) citește și scrie fișierele.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

pub mod json;
pub mod re;
pub mod tabele;

use re::{Re, I, M, S};

// ---------------------------------------------------------------------------------------------------------------------
// Ajutoare pe text (`Vec<char>`), cu înțelesul celor din Python.

fn s(v: &[char]) -> String {
    v.iter().collect()
}
fn v(t: &str) -> Vec<char> {
    t.chars().collect()
}
/// Câte cuvinte are textul: șirurile de `[A-Za-z0-9']` (ca `words()` din martor).
pub fn cuvinte(t: &[char]) -> usize {
    let mut n = 0;
    let mut in_c = false;
    for &c in t {
        let e = c.is_ascii_alphanumeric() || c == '\'';
        if e && !in_c {
            n += 1;
        }
        in_c = e;
    }
    n
}
fn cuvinte_s(t: &str) -> usize {
    cuvinte(&v(t))
}
/// `str.strip(semne)`
fn strip_cu<'a>(t: &'a [char], semne: &[char]) -> &'a [char] {
    let mut a = 0;
    let mut b = t.len();
    while a < b && semne.contains(&t[a]) {
        a += 1;
    }
    while b > a && semne.contains(&t[b - 1]) {
        b -= 1;
    }
    &t[a..b]
}
/// `str.strip()` (spațiile Unicode, ca `str.isspace`)
fn strip_sp(t: &[char]) -> &[char] {
    let mut a = 0;
    let mut b = t.len();
    while a < b && re::e_spatiu(t[a]) {
        a += 1;
    }
    while b > a && re::e_spatiu(t[b - 1]) {
        b -= 1;
    }
    &t[a..b]
}
fn rstrip_sp(t: &[char]) -> &[char] {
    let mut b = t.len();
    while b > 0 && re::e_spatiu(t[b - 1]) {
        b -= 1;
    }
    &t[..b]
}
fn linii(t: &[char]) -> Vec<&[char]> {
    t.split(|&c| c == '\n').collect()
}
fn uneste(l: &[Vec<char>], cu: char) -> Vec<char> {
    let mut o = Vec::new();
    for (k, x) in l.iter().enumerate() {
        if k > 0 {
            o.push(cu);
        }
        o.extend_from_slice(x);
    }
    o
}
fn contine(t: &[char], ac: &[char]) -> bool {
    !ac.is_empty() && t.windows(ac.len()).any(|w| w == ac)
}

// ---------------------------------------------------------------------------------------------------------------------
// `html.unescape` (HTML5): referințe numerice și cu nume, inclusiv cele vechi fără `;`.

fn entitate(nume: &str) -> Option<&'static str> {
    tabele::ENTITATI.binary_search_by(|(k, _)| (*k).cmp(nume)).ok().map(|i| tabele::ENTITATI[i].1)
}
fn ref_numerica(num: Option<u32>, o: &mut String) {
    let n = match num {
        Some(n) => n,
        None => {
            o.push('\u{FFFD}');
            return;
        }
    };
    if let Ok(i) = tabele::REF_INLOCUITE.binary_search_by(|(k, _)| k.cmp(&n)) {
        o.push(char::from_u32(tabele::REF_INLOCUITE[i].1).unwrap());
        return;
    }
    if (0xD800..=0xDFFF).contains(&n) || n > 0x10FFFF {
        o.push('\u{FFFD}');
        return;
    }
    if tabele::REF_SCOASE.binary_search(&n).is_ok() {
        return;
    }
    o.push(char::from_u32(n).unwrap());
}
/// Ca `html.unescape` din Python (tiparul lui: `&(#[0-9]+;?|#[xX][0-9a-fA-F]+;?|[^\t\n\f <&#;]{1,32};?)`).
pub fn unescape(t: &str) -> String {
    if !t.contains('&') {
        return String::from(t);
    }
    let c: Vec<char> = t.chars().collect();
    let mut o = String::with_capacity(t.len());
    let mut i = 0;
    while i < c.len() {
        if c[i] != '&' {
            o.push(c[i]);
            i += 1;
            continue;
        }
        let j = i + 1;
        // numeric
        if c.get(j) == Some(&'#') {
            let hex = matches!(c.get(j + 1), Some('x') | Some('X'));
            let d0 = if hex { j + 2 } else { j + 1 };
            let mut k = d0;
            while k < c.len() && (if hex { c[k].is_ascii_hexdigit() } else { c[k].is_ascii_digit() }) {
                k += 1;
            }
            if k > d0 {
                let mut n: Option<u32> = Some(0);
                for &d in &c[d0..k] {
                    let x = d.to_digit(16).unwrap();
                    n = n.and_then(|n| n.checked_mul(if hex { 16 } else { 10 })).and_then(|n| n.checked_add(x));
                }
                let n = n.filter(|&n| n <= 0x10FFFF);
                if c.get(k) == Some(&';') {
                    k += 1;
                }
                ref_numerica(n, &mut o);
                i = k;
                continue;
            }
            o.push('&');
            i += 1;
            continue;
        }
        // cu nume: 1–32 de semne din [^\t\n\f <&#;], apoi ';' dacă e
        let mut k = j;
        while k < c.len() && k - j < 32 && !matches!(c[k], '\t' | '\n' | '\u{c}' | ' ' | '<' | '&' | '#' | ';') {
            k += 1;
        }
        if k == j {
            o.push('&');
            i += 1;
            continue;
        }
        if c.get(k) == Some(&';') {
            k += 1;
        }
        let nume: String = c[j..k].iter().collect();
        if let Some(val) = entitate(&nume) {
            o.push_str(val);
        } else {
            let nc: Vec<char> = nume.chars().collect();
            let mut gasit = false;
            let mut x = nc.len().saturating_sub(1);
            while x > 1 {
                let pref: String = nc[..x].iter().collect();
                if let Some(val) = entitate(&pref) {
                    o.push_str(val);
                    o.extend(nc[x..].iter());
                    gasit = true;
                    break;
                }
                x -= 1;
            }
            if !gasit {
                o.push('&');
                o.push_str(&nume);
            }
        }
        i = k;
    }
    o
}

// ---------------------------------------------------------------------------------------------------------------------
// Tiparele (aceleași ca în martor; vezi comentariile de acolo pentru fiecare regulă).

const TS: &str = r"\d{1,2}:\d{2}, \d{1,2} [A-Z][a-z]+ \d{4} \(UTC\)";
const IP4: &str = r"\b(?:\d{1,3}\.){3}\d{1,3}\b";
const IP6: &str = r"\b(?:[0-9A-Fa-f]{1,4}:){4,7}[0-9A-Fa-f]{1,4}\b";
const GOL: &str = "(?:[ \\t]*\x01)+[ \\t]*";

pub struct Reguli {
    usr: Re,
    ts: Re,
    med: Re,
    adult: Re,
    medb: Re,
    quote_intro: Re,
    comentariu: Re,
    small: Re,
    q_scoate: Re,
    q_prop: Re,
    blockquote: Re,
    sablon_citat: Re,
    r1_semn: Re,
    ts_rand: Re,
    ts_in_rand: Re,
    sablon: Re,
    fisier: Re,
    leg_interna: Re,
    leg_ext_text: Re,
    leg_ext_goala: Re,
    leg_rupta: Re,
    etichete: Re,
    ref_gol: Re,
    bold: Re,
    f1: Re,
    f2_anon: Re,
    f3: Re,
    f5_a: Re,
    f5_b: Re,
    f5_c: Re,
    f5_d: Re,
    inceput_semn: Re,
    anonim: Re,
    citat_ghilimele: Re,
    titlu: Re,
    // F10–F15
    ip: Re,
    f10: Re,
    f11: Re,
    f12: Re,
    f13: Re,
    f15_n: Re,
    f15: Re,
    semn: Re,
    liniuta: Re,
}

impl Reguli {
    pub fn noi() -> Reguli {
        let tag = "</?(?:span|div|font|br|p|i|b|u|s|del|ins|sup|sub|code|tt|pre|nowiki|ref|references|math|center|big|\
                   blockquote|poem|syntaxhighlight|source|hr|table|tr|td|th|ul|ol|li|dl|dd|dt|strike|em|strong|abbr|\
                   gallery|small)\\b[^>]*>";
        Reguli {
            usr: Re::nou(r"\[\[(?:User|User talk|Special:Contributions)(?:/|:)([^\]|/#]+)[^\]]*\]\]"),
            ts: Re::nou(TS),
            med: Re::cu(
                "\\b(mg|milligrams?|dose|doses|dosage|overdos\\w*|prescri\\w+|medication\\w*|my doctor|your doctor|\
                 pills?|tablets?|ibuprofen|paracetamol|acetaminophen|aspirin|opioid\\w*|antibiotic\\w*|antidepressant\\w*)\\b",
                I,
            ),
            adult: Re::cu(
                r"\b(vagina\w*|penis\w*|bj|blowjob\w*|porn\w*|whore\w*|slut\w*|fuck\w*|cunt\w*|dick|tits?|boobs?|horny|masturbat\w*)\b",
                I,
            ),
            medb: Re::nou(
                r"\b(diagnos\w*|symptoms?|diseases?|cancers?|tumou?rs?|syndromes?|hypo\w*thyroid\w*|hyper\w*thyroid\w*|infections?|HIV|AIDS|disorders?)\b",
            ),
            quote_intro: Re::cu(r"\b(says|said|writes|wrote|states|reads)\s*:\s*$", I),
            comentariu: Re::cu(r"<!--.*?-->", S),
            small: Re::cu(r"<small[^>]*>.*?</small>", S),
            q_scoate: Re::nou(r"<[^>]+>|\{\{[^|]*\||\}\}"),
            q_prop: Re::nou(r"[.!?](\s|$)"),
            blockquote: Re::cu(r"<blockquote>.*?</blockquote>", S | I),
            sablon_citat: Re::cu(r"\{\{\s*(?:quote|talkquote|tq|quotation|blockquote|cquote)\s*\|[^{}]*\}\}", I),
            r1_semn: Re::nou(r"[-–—~ ]*\[\[(?:User|User talk|Special:Contributions)[^\n]*"),
            ts_rand: Re::nou(&(String::from(r"[^\n]*") + TS + r"[^\n]*")),
            ts_in_rand: Re::nou(&(String::from(r"\s*\S*\s*\(?") + TS + r".*$")),
            sablon: Re::nou(r"\{\{[^{}]*\}\}"),
            fisier: Re::cu(r"\[\[(?:File|Image|Category):[^\]]*\]\]", I),
            leg_interna: Re::nou(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]"),
            leg_ext_text: Re::nou(r"\[https?://\S+ ([^\]]+)\]"),
            leg_ext_goala: Re::nou(r"\[https?://\S+\]"),
            leg_rupta: Re::nou(r"\[?https?://\S+"),
            etichete: Re::cu(tag, I),
            ref_gol: Re::nou(r"<ref[^>]*/>"),
            bold: Re::nou(r"'''?"),
            f1: Re::cu(r"[-–—\s]*\(?\s*Preceding unsigned comment added by[^\n]*", I),
            f2_anon: Re::cu(r"\s*-{2,}\s*Anonymous\b[^\n]*", I),
            f3: Re::nou(r"\s*-{2,}[^\n]{0,40}\d{1,2}:\d{2}[^\n]{0,10}UTC[^\n]*"),
            f5_a: Re::nou(&(String::from(",") + GOL + r"([.!?])")),
            f5_b: Re::nou(&(String::from(GOL) + r"([,.;:!?])")),
            f5_c: Re::nou("(?m)([ \\t]*(--+|—|–|←|→|¦|\\+|\\(|\x01))+[ \\t]*$"),
            f5_d: Re::nou(&(String::from("(?m),?") + GOL + "$")),
            inceput_semn: Re::nou(r"^(←|\+|--|—)\s*"),
            anonim: Re::cu(r"(Anonymous|anon)[ ,.]*.*\d{4}.*", I),
            citat_ghilimele: Re::nou(r#"["“].{0,}["”]\.?"#),
            titlu: Re::nou(r"(?m)^==([^=].*?)==\s*$"),
            ip: Re::nou(&(String::from(IP4) + "|" + IP6)),
            f10: Re::nou(&(String::from(r"[ \t]*\{[^{}\n]{0,80}(?:") + IP4 + "|" + IP6 + r")[^{}\n]{0,20}\}")),
            f11: Re::nou(r"[ \t]*\[link\]"),
            f12: Re::nou(r"(?m)^[ \t:*#]*=+[ \t]*(.*?)[ \t]*=+[ \t]*$"),
            f13: Re::nou(r"\b(?:Bold text|Italic text|Link title|Headline text|Insert non-formatted text here)\b"),
            f15_n: Re::nou(r"\((?:EC|ec)(?:x\d+)?\b[^()\n]{0,200}\)"),
            f15: Re::nou(r"[ \t]*\((?:EC|ec)(?:x\d+)?\b[^()\n]{0,200}\)[ \t]*"),
            semn: Re::nou(
                r"(?m)^(.*?\S)[ \t]+[-–—]{1,2}[ \t]?([A-Z][\w'’.-]{1,25}(?: [A-Z][\w'’.-]{1,25})?)\.?[ \t]*$",
            ),
            liniuta: Re::nou(r"(?m)([.!?])[ \t]*-[ \t]*$"),
        }
    }

    /// Numele de utilizator din semnăturile unui text (ca `users()` din martor), fără dubluri, în ordine.
    pub fn utilizatori(&self, t: &[char]) -> Vec<String> {
        let mut u: Vec<String> = Vec::new();
        for p in self.usr.toate(t) {
            let (a, b) = p.g(1).unwrap();
            let x: String = s(strip_sp(&t[a..b])).replace('_', " ");
            if !u.contains(&x) {
                u.push(x);
            }
        }
        u
    }
}

/// Ce s-a numărat la un fir.
#[derive(Default, Clone, Debug)]
pub struct Stat {
    pub citat: usize,
    pub citat_cuv: usize,
    pub bloc: usize,
    pub semn_mana: usize,
    pub nume_f14: usize,
    pub ec_f15: usize,
}

/// Un fir după curățare.
pub struct Rezultat {
    pub text: String,
    /// motivele pentru care firul nu trece (gol = trece)
    pub motive: Vec<&'static str>,
    pub stat: Stat,
    /// câte nume au fost înlocuite cu `<NUME>` (R2 + F14)
    pub nume: usize,
}

/// O pagină de arhivă împărțită pe fire: numele din semnăturile întregii pagini și (titlu, corp) pentru fiecare fir.
pub fn fire(r: &Reguli, pagina: &str) -> (Vec<String>, Vec<(String, String)>) {
    let t = unescape(&unescape(pagina));
    let t = v(&t);
    let u = r.utilizatori(&t);
    let p = r.titlu.imparte(&t);
    let mut o = Vec::new();
    let mut k = 1;
    while k + 1 < p.len() {
        let h = p[k].clone().unwrap_or_default();
        let h = r.leg_interna.inlocuieste(&h, "\\1");
        let corp = p[k + 1].clone().unwrap_or_default();
        o.push((s(strip_sp(&h)), s(&corp)));
        k += 2;
    }
    (u, o)
}

fn nume_inlocuite(c: Vec<char>, nume: &[String], n: &mut usize) -> Vec<char> {
    let mut nume: Vec<&String> = nume.iter().collect();
    // cele lungi întâi (ca în martor); la lungimi egale, în ordinea alfabetică (martorul ia ordinea mulțimii)
    nume.sort_by(|a, b| b.chars().count().cmp(&a.chars().count()).then(a.cmp(b)));
    let mut c = c;
    for u in nume {
        if u.chars().count() < 3 {
            continue;
        }
        let tip = Re::nou(&(String::from(r"\b") + &re::scapa(u) + r"\b"));
        let k = tip.numara(&c);
        if k > 0 {
            *n += k;
            c = tip.inlocuieste(&c, "<NUME>");
        }
    }
    c
}

impl Reguli {
    fn citat(&self, t: &[char], p: &re::Pot, st: &mut Stat) -> String {
        let m = &t[p.start()..p.end()];
        let inner = self.q_scoate.inlocuieste(m, "");
        let n = self.q_prop.numara(&inner);
        if cuvinte(&inner) > 50 || n > 2 {
            st.citat += 1;
            st.citat_cuv += cuvinte(&inner);
            return String::from(" \x00Q ");
        }
        s(&inner)
    }

    /// `baza()` din martor: marcajul, semnăturile, legăturile, citatele (R1, R3, R4, R5, F1–F6).
    fn baza(&self, b: &[char], birou: &str, st: &mut Stat) -> Vec<char> {
        let mut b = self.comentariu.inlocuieste(b, "");
        b = self.small.inlocuieste(&b, "");
        b = self.blockquote.inlocuieste_cu(&b, |t, p| self.citat(t, p, st));
        b = self.sablon_citat.inlocuieste_cu(&b, |t, p| self.citat(t, p, st));
        b = self.r1_semn.inlocuieste(&b, "\x01");
        b = self.ts_rand.inlocuieste_cu(&b, |t, p| s(&self.ts_in_rand.inlocuieste(&t[p.start()..p.end()], "")));
        b = self.sablon.inlocuieste(&b, "\x01");
        b = self.sablon.inlocuieste(&b, "\x01");
        b = self.fisier.inlocuieste(&b, "");
        b = self.leg_interna.inlocuieste(&b, "\\1");
        b = self.leg_ext_text.inlocuieste(&b, "\\1");
        b = self.leg_ext_goala.inlocuieste(&b, "[link]");
        b = self.leg_rupta.inlocuieste(&b, "\x01");
        b = self.etichete.inlocuieste(&b, "");
        b = self.ref_gol.inlocuieste(&b, "");
        b = self.bold.inlocuieste(&b, "");
        b = self.f1.inlocuieste(&b, "");
        b = self.f2_anon.inlocuieste(&b, "");
        b = self.f3.inlocuieste(&b, "");
        b = self.f5_a.inlocuieste(&b, "\\1");
        b = self.f5_b.inlocuieste(&b, "\\1");
        b = self.f5_c.inlocuieste(&b, "");
        b = self.f5_d.inlocuieste(&b, "");
        b.retain(|&c| c != '\x01');
        let ls = linii(&b);
        let mut out: Vec<Vec<char>> = Vec::new();
        let mut i = 0;
        let semne: [char; 4] = [' ', ':', '*', '#'];
        while i < ls.len() {
            let l = ls[i];
            if l.first() == Some(&' ') && birou != "Computing" {
                // R4: blocuri cu spațiu în față (desene, cod)
                st.bloc += 1;
                while i < ls.len() && ls[i].first() == Some(&' ') {
                    i += 1;
                }
                continue;
            }
            let x = strip_cu(l, &semne);
            let x = self.inceput_semn.inlocuieste(x, "");
            if self.anonim.tot(&x) {
                i += 1;
                continue;
            }
            let lung = cuvinte(&x) > 50;
            if lung
                && (self.citat_ghilimele.tot(&x)
                    || out.last().map_or(false, |u| self.quote_intro.exista(u)))
            {
                st.citat += 1;
                st.citat_cuv += cuvinte(&x);
                i += 1;
                if out.last().map_or(false, |u| rstrip_sp(u).last() == Some(&':')) {
                    out.pop();
                }
                continue;
            }
            out.push(l.to_vec());
            i += 1;
        }
        let mut res: Vec<Vec<char>> = Vec::new();
        let semne_t: [char; 5] = [' ', ':', '*', '#', '\t'];
        for x in out {
            let mut x = x;
            if contine(&x, &['\x00', 'Q']) {
                let fara: Vec<char> = s(&x).replace("\x00Q", "").chars().collect();
                if res.last().map_or(false, |u| rstrip_sp(u).last() == Some(&':')) && strip_cu(&fara, &semne).is_empty() {
                    res.pop();
                }
                x = fara;
            }
            if !strip_cu(&x, &semne_t).is_empty() {
                res.push(x);
            }
        }
        uneste(&res, '\n')
    }

    /// F10–F15 (martorul `curata_proba4.py`, `f10_14`).
    fn f10_15(&self, c: Vec<char>, st: &mut Stat) -> Vec<char> {
        let mut c = self.f10.inlocuieste(&c, "");
        c = self.f11.inlocuieste(&c, "");
        c = self.f12.inlocuieste(&c, "\\1");
        c = self.f13.inlocuieste(&c, "");
        st.ec_f15 += self.f15_n.numara(&c);
        c = self.f15.inlocuieste(&c, " ");
        let mut nume: Vec<String> = Vec::new();
        let mut semn_mana = 0;
        c = self.semn.inlocuieste_cu(&c, |t, p| {
            let (a, b) = p.g(1).unwrap();
            if cuvinte(&t[a..b]) >= 4 {
                let (x, y) = p.g(2).unwrap();
                let n = s(&t[x..y]);
                if !nume.contains(&n) {
                    nume.push(n);
                }
                semn_mana += 1;
                return s(&t[a..b]);
            }
            s(&t[p.start()..p.end()])
        });
        st.semn_mana += semn_mana;
        c = self.liniuta.inlocuieste(&c, "\\1");
        let mut n = 0;
        c = nume_inlocuite(c, &nume, &mut n);
        st.nume_f14 += n;
        let semne_t: [char; 5] = [' ', ':', '*', '#', '\t'];
        let ls: Vec<Vec<char>> = linii(&c).into_iter().filter(|l| !strip_cu(l, &semne_t).is_empty()).map(|l| l.to_vec()).collect();
        uneste(&ls, '\n')
    }

    /// Judecata unui fir (`judeca()` din martor, plus F10–F15 și R10).
    pub fn judeca(&self, titlu: &str, corp: &str, birou: &str, u: &[String]) -> Rezultat {
        let mut st = Stat::default();
        let corp_v = v(corp);
        let vorbitori = self.utilizatori(&corp_v);
        let n_semn = self.ts.numara(&corp_v);
        let c = self.baza(&corp_v, birou, &mut st);
        // R2: rândul de un singur cuvânt care e un nume din semnături → scos; numele rămase în frază → <NUME>
        let semne: [char; 4] = [' ', ':', '*', '#'];
        let ls: Vec<Vec<char>> = linii(&c)
            .into_iter()
            .filter(|l| {
                let x = s(strip_cu(l, &semne));
                !u.contains(&x)
            })
            .map(|l| l.to_vec())
            .collect();
        let c = uneste(&ls, '\n');
        let mut nume = 0;
        let c = nume_inlocuite(c, u, &mut nume);
        let mut motive: Vec<&'static str> = Vec::new();
        let blocuri: Vec<&[char]> = linii(&c).into_iter().filter(|l| !strip_sp(l).is_empty()).collect();
        let mut fp: Vec<&[char]> = Vec::new();
        for l in &blocuri {
            if l.first() == Some(&':') && !fp.is_empty() {
                break;
            }
            fp.push(l);
        }
        let primul = uneste(&fp.iter().map(|x| x.to_vec()).collect::<Vec<_>>(), ' ');
        let cs = s(&c);
        if vorbitori.len() < 2 && n_semn < 2 {
            motive.push("R8-un-vorbitor");
        }
        if !blocuri.iter().skip(1).any(|l| cuvinte(l) > 20) {
            motive.push("R8-fara-raspuns-lung");
        }
        if cuvinte(&primul) < 8 || (s(&primul).contains("[link]") && cuvinte(&primul) < 15) {
            motive.push("R6-RUPT");
        }
        let delicat = matches!(birou, "Science" | "Humanities" | "Miscellaneous");
        if delicat && self.med.exista(&c) {
            motive.push("R7-medical");
        }
        if self.adult.exista(&c) || self.adult.exista_str(titlu) {
            motive.push("R9-adulti-jignire");
        }
        if delicat && motive.is_empty() && self.medb.exista_str(&(cs.clone() + " " + titlu)) {
            motive.push("R7b-raft-medicina");
        }
        if st.citat > 0 && (cuvinte(&c) < 60 || st.citat_cuv > cuvinte(&c)) {
            motive.push("R5-fara-inteles");
        }
        // F10–F15, apoi R10
        let c = self.f10_15(c, &mut st);
        if self.ip.exista(&c) {
            motive.push("R10-IP");
        }
        let nume = nume + st.nume_f14;
        Rezultat { text: s(&c), motive, stat: st, nume }
    }
}

/// Biroul din titlul paginii („Wikipedia:Reference desk/Archives/<birou>/<zi>”), ca `title.split('/')[2]`.
pub fn birou(titlu: &str) -> &str {
    titlu.split('/').nth(2).unwrap_or("")
}

#[allow(dead_code)]
fn _folosite() -> usize {
    cuvinte_s("") + M as usize
}
