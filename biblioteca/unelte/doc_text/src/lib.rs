//! `doc_text`: cititorul HTML / Markdown → text al bibliotecii (pasul B7, 24 dec 2026).
//!
//! Scoate textul scris de autori din cărțile și documentațiile de programare publicate ca pagini HTML (de ex. SICP,
//! ed. 2, MIT Press, CC BY-SA 4.0; paginile `doc/` și `ref/` ale site-ului Go, CC BY 4.0) sau ca Markdown (blogul Go),
//! după regulile scrise în `biblioteca/rafturi/programare.md` §2, aceleași la fiecare rulare:
//! - **D0** antetul (`---` … `---` sau `<!--{ … }-->`) iese; titlul rămâne primul rând; autorii (`by:`) merg în câmpul
//!   `autori` (pentru atribuire), nu în text;
//! - **D1b** (doar Markdown) incluziunile cărților Rust se desfac din fișierele alăturate ([`desfa_incluziuni`]);
//! - **D1** acțiunile de șablon `{{…}}` ies; cele care aduceau cod, imagini sau HTML din alt fișier (`code`, `play`,
//!   `image`, `video`) lasă în urmă un „loc scos” (vezi D5); din `raw` rămâne textul din șir (e al autorului);
//! - **D2** regiunile care ies întregi: `script`, `style`, `head`, `table`, `iframe`, `svg`, `noscript`, `nav`, `form`,
//!   `object`, `div` de navigare și `span` de epigraf (citatul altui autor, pus la început de capitol);
//! - **D3** marcajul iese; blocurile (`p`, `div`, `h1`–`h6`, `li` …) devin paragrafe; entitățile se decodează
//!   (cele numite din [`entitate`] și cele cu număr); una necunoscută rămâne cum e și se numără;
//! - **D4** codul rămâne literă cu literă: `<pre>`, `<tt>` cu `<br>` (felul în care SICP își scrie programele), blocurile
//!   Markdown cu ``` sau cu tab / 4 spații; **D4b** în blocurile `rust`, rândurile ascunse cititorului (`# …`) ies;
//! - **D5** imaginile: cele din tabelul de glife (litere și semne desenate ca imagini, tabel scris de noi după ce le-am
//!   văzut) devin caracterul lor; un paragraf cu altă imagine în mijlocul textului iese („gaură”); o imagine singură e
//!   un „loc scos” (la fel un tabel scos la D2): paragraful dinainte iese dacă se termină în `:` sau fără semn de sfârșit, cel de după iese dacă
//!   începe cu literă mică (fraza trecea prin formula sau codul scos); titlurile nu ies;
//! - **D6** semnele notelor de subsol (ancorele `footnote`) ies; `<sup>x</sup>` → `^x`, `<sub>x</sub>` → `_x`;
//! - **D7** ghilimelele TeX (două accente grave, două apostrofuri) → `"`, în afara codului;
//! - **D8** Markdown: legăturile rămân doar cu textul lor, imaginile ies (ca la D5), `#` din titluri, `**` / `__` și
//!   apostroafele inverse ale codului din rând ies, `_x_` / `*x*` (subliniere la margine de cuvânt) pierd semnele,
//!   definițiile de legături și comentariile HTML ies, semnul de citat `>` și `\` de la capăt de rând ies,
//!   rândurile unui paragraf se unesc.
//! - **D9** (în program) un text cu prea puține cuvinte iese întreg.
//! - **P3** (doar cu `--fara-atribuiri`; Î33, „mers pe recomandare”, 25 dec 2026): în afara codului, paranteza care
//!   începe cu `Contributed`, `Patch`, `Written`, `Implemented`, `Suggested`, `Fixed`, `Reported` sau `Original patch`
//!   (prima literă mare sau mică) și are în ea cuvântul `by` iese întreagă, cu spațiul dinaintea ei
//!   ([`scoate_atribuiri`]); paranteza fără pereche în același paragraf rămâne. Pierdem doar numele, nu ideile.
//! Nimic nu se rescrie: textul autorului trece doar prin scoaterea marcajului. Scris de noi, după regulile publice ale
//! HTML (etichete, comentarii, entități) și ale Markdown-ului de bază; fără cod luat de altundeva.
#![no_std]
extern crate alloc;
use alloc::string::{String, ToString};
use alloc::vec::Vec;

/// Numărătorile unei pagini (doar cifre; merg în `numaratori.json`).
#[derive(Default, Clone, Debug)]
pub struct Numar {
    pub antet_d0: u32,
    pub actiuni_sablon_d1: u32,
    pub incluziuni_scoase_d1: u32,
    pub raw_pastrate_d1: u32,
    pub regiuni_scoase_d2: u32,
    pub tabele_scoase_d2: u32,
    pub epigrafe_scoase_d2: u32,
    pub entitati_necunoscute_d3: u32,
    pub blocuri_cod_d4: u32,
    pub linii_ascunse_d4: u32,
    pub incluziuni_desfacute_d1: u32,
    pub glife_d5: u32,
    pub imagini_scoase_d5: u32,
    pub paragrafe_gaura_d5: u32,
    pub paragrafe_langa_scos_d5: u32,
    pub cuvinte_langa_scos_d5: u32,
    pub semne_note_d6: u32,
    pub imagini_md_d8: u32,
}

impl Numar {
    pub fn aduna(&mut self, o: &Numar) {
        self.antet_d0 += o.antet_d0; self.actiuni_sablon_d1 += o.actiuni_sablon_d1;
        self.incluziuni_scoase_d1 += o.incluziuni_scoase_d1; self.raw_pastrate_d1 += o.raw_pastrate_d1; self.regiuni_scoase_d2 += o.regiuni_scoase_d2;
        self.tabele_scoase_d2 += o.tabele_scoase_d2; self.epigrafe_scoase_d2 += o.epigrafe_scoase_d2;
        self.entitati_necunoscute_d3 += o.entitati_necunoscute_d3; self.blocuri_cod_d4 += o.blocuri_cod_d4; self.linii_ascunse_d4 += o.linii_ascunse_d4; self.incluziuni_desfacute_d1 += o.incluziuni_desfacute_d1;
        self.glife_d5 += o.glife_d5; self.imagini_scoase_d5 += o.imagini_scoase_d5;
        self.paragrafe_gaura_d5 += o.paragrafe_gaura_d5; self.paragrafe_langa_scos_d5 += o.paragrafe_langa_scos_d5; self.cuvinte_langa_scos_d5 += o.cuvinte_langa_scos_d5;
        self.semne_note_d6 += o.semne_note_d6; self.imagini_md_d8 += o.imagini_md_d8;
    }
}

/// Un paragraf sau un bloc de cod al textului scos.
#[derive(Clone, Debug, PartialEq)]
pub struct Bloc { pub text: String, pub cod: bool, pub titlu: bool }

/// O pagină citită.
#[derive(Default, Debug)]
pub struct Doc { pub titlu: String, pub autori: Vec<String>, pub blocuri: Vec<Bloc>, pub numar: Numar }

impl Doc {
    /// Textul: paragrafele despărțite de un rând gol.
    pub fn text(&self) -> String {
        let mut s = String::new();
        for b in &self.blocuri {
            if !s.is_empty() { s.push_str("\n\n"); }
            s.push_str(&b.text);
        }
        s
    }
    pub fn cuvinte(&self) -> usize { self.blocuri.iter().map(|b| b.text.split_whitespace().count()).sum() }
}

/// P3: scoate parantezele de atribuire („(Contributed by … in bpo-1234.)”) dintr-un paragraf care nu e cod.
/// Întoarce textul nou, câte paranteze au ieșit și câte cuvinte aveau.
pub fn scoate_atribuiri(t: &str) -> (String, usize, usize) {
    const CHEI: [&str; 8] = ["Contributed", "Patch", "Written", "Implemented", "Suggested", "Fixed", "Reported", "Original patch"];
    let b = t.as_bytes();
    let (mut o, mut poz, mut n, mut cuv) = (String::with_capacity(t.len()), 0usize, 0usize, 0usize);
    let mut i = 0usize;
    while i < b.len() {
        if b[i] != b'(' {
            i += 1;
            continue;
        }
        let dupa = &t[i + 1..];
        let potriveste = CHEI.iter().any(|k| {
            dupa.len() >= k.len()
                && dupa.as_bytes()[0].to_ascii_uppercase() == k.as_bytes()[0]
                && &dupa.as_bytes()[1..k.len()] == &k.as_bytes()[1..]
                && dupa[k.len()..].chars().next().map(|c| !c.is_alphanumeric()).unwrap_or(false)
        });
        if !potriveste {
            i += 1;
            continue;
        }
        // perechea ei, în același paragraf
        let (mut ad, mut j) = (0i32, None);
        for (k, c) in t[i..].char_indices() {
            if c == '(' { ad += 1; }
            if c == ')' {
                ad -= 1;
                if ad == 0 { j = Some(i + k); break; }
            }
        }
        let Some(j) = j else { i += 1; continue; };
        let inauntru = &t[i + 1..j];
        if !inauntru.split(|c: char| !c.is_alphanumeric()).any(|w| w == "by") {
            i = j + 1;
            continue;
        }
        let mut a = i;
        if a > poz && b[a - 1] == b' ' { a -= 1; }
        o.push_str(&t[poz..a]);
        n += 1;
        cuv += t[i..=j].split_whitespace().count();
        poz = j + 1;
        i = j + 1;
    }
    o.push_str(&t[poz..]);
    (o, n, cuv)
}

/// D5: tabelul de glife — numele fișierului imagine (ultima parte a adresei) → caracterul pe care îl desenează.
#[derive(Default, Clone, Debug)]
pub struct Glife { perechi: Vec<(String, String)> }

impl Glife {
    /// Rânduri `nume<TAB>caracter`; `#` începe un comentariu.
    pub fn din_tsv(s: &str) -> Glife {
        let mut perechi = Vec::new();
        for r in s.lines() {
            let r = r.trim_end_matches('\r');
            if r.starts_with('#') || r.trim().is_empty() { continue; }
            if let Some((a, b)) = r.split_once('\t') { perechi.push((a.trim().to_string(), b.trim().to_string())); }
        }
        Glife { perechi }
    }
    fn cauta(&self, src: &str) -> Option<&str> {
        let nume = src.rsplit('/').next().unwrap_or(src);
        self.perechi.iter().find(|(a, _)| a == nume).map(|(_, b)| b.as_str())
    }
}

/// D3: entitățile numite pe care le decodăm (lista noastră, după tabelul public al HTML).
pub fn entitate(n: &str) -> Option<&'static str> {
    Some(match n {
        "nbsp" => " ", "amp" => "&", "lt" => "<", "gt" => ">", "quot" => "\"", "apos" => "'",
        "mdash" => "—", "ndash" => "–", "hellip" => "…", "rsquo" => "’", "lsquo" => "‘", "ldquo" => "“",
        "rdquo" => "”", "laquo" => "«", "raquo" => "»", "copy" => "©", "reg" => "®", "trade" => "™",
        "middot" => "·", "times" => "×", "divide" => "÷", "minus" => "−", "le" => "≤", "ge" => "≥", "ne" => "≠",
        "rarr" => "→", "larr" => "←", "uarr" => "↑", "darr" => "↓", "harr" => "↔", "rArr" => "⇒", "lArr" => "⇐",
        "bull" => "•", "deg" => "°", "plusmn" => "±", "sect" => "§", "para" => "¶", "infin" => "∞",
        "eacute" => "é", "egrave" => "è", "aacute" => "á", "agrave" => "à", "iacute" => "í", "oacute" => "ó",
        "uacute" => "ú", "ouml" => "ö", "uuml" => "ü", "auml" => "ä", "ccedil" => "ç", "ntilde" => "ñ",
        "szlig" => "ß", "alpha" => "α", "beta" => "β", "gamma" => "γ", "delta" => "δ", "epsilon" => "ε",
        "lambda" => "λ", "mu" => "μ", "pi" => "π", "sigma" => "σ", "theta" => "θ", "phi" => "φ", "psi" => "ψ",
        "omega" => "ω", "Theta" => "Θ", "Sigma" => "Σ", "Delta" => "Δ", "sup2" => "²", "sup3" => "³",
        "frac12" => "½", "frac14" => "¼", "zwj" => "", "zwnj" => "", "shy" => "", "thinsp" => " ",
        "ensp" => " ", "emsp" => " ", "prime" => "′", "Prime" => "″", "sum" => "∑", "radic" => "√",
        "int" => "∫", "curren" => "¤", "ecirc" => "ê", "Aacute" => "Á", "Eacute" => "É", "asymp" => "≈", "equiv" => "≡", "forall" => "∀", "exist" => "∃", "isin" => "∈",
        "and" => "∧", "or" => "∨", "not" => "¬", "cap" => "∩", "cup" => "∪", "empty" => "∅",
        _ => return None,
    })
}

/// Decodează o entitate de la începutul lui `s` (care începe cu `&`); întoarce (textul, câți octeți a consumat).
fn decodeaza(s: &str) -> Option<(String, usize)> {
    let fin = s[1..].find(|c: char| c == ';' || c.is_whitespace() || c == '&' || c == '<').map(|i| i + 1)?;
    if !s[fin..].starts_with(';') || fin > 12 { return None; }
    let nume = &s[1..fin];
    if let Some(num) = nume.strip_prefix('#') {
        let v = if let Some(h) = num.strip_prefix('x').or_else(|| num.strip_prefix('X')) {
            u32::from_str_radix(h, 16).ok()?
        } else { num.parse::<u32>().ok()? };
        let c = char::from_u32(v)?;
        let c = if c == '\u{a0}' { ' ' } else { c };
        let mut t = String::new(); t.push(c);
        return Some((t, fin + 1));
    }
    entitate(nume).map(|t| (t.to_string(), fin + 1))
}

/// Ce lasă un „loc scos” (D1, D5).
const SANTINELA_HTML: &str = "<img src=\"__loc_scos__\">";
const SANTINELA_MD: &str = "\u{1}LOC_SCOS\u{1}";
const INCLUZIUNI: &[&str] = &["code", "play", "image", "video", "include", "rustdoc_include", "playground"];

/// D1: scoate acțiunile `{{…}}`; cele din [`INCLUZIUNI`] sunt înlocuite cu santinela dată.
pub fn scoate_sablon(s: &str, santinela: &str, n: &mut Numar) -> String {
    let mut o = String::with_capacity(s.len());
    let mut rest = s;
    while let Some(i) = rest.find("{{") {
        o.push_str(&rest[..i]);
        let dupa = &rest[i + 2..];
        // sfârșitul acțiunii: primul `}}` din afara șirurilor (`…` și "…"), fiindcă un șir poate avea cod cu `}}`
        let (mut q, mut j, mut esc) = (0u8, None, false);
        let bb = dupa.as_bytes();
        let mut k = 0;
        while k < bb.len() {
            let x = bb[k];
            if q == b'"' { if esc { esc = false; } else if x == b'\\' { esc = true; } else if x == b'"' { q = 0; } }
            else if q == b'`' { if x == b'`' { q = 0; } }
            else if x == b'"' || x == b'`' { q = x; }
            else if x == b'}' && k + 1 < bb.len() && bb[k + 1] == b'}' { j = Some(k); break; }
            k += 1;
        }
        let Some(j) = j else { o.push_str(&rest[i..]); return o; };
        let act = dupa[..j].trim_start_matches('-').trim_start();
        let fel: String = act.trim_start_matches('#').chars().take_while(|c| c.is_ascii_alphabetic() || *c == '_').collect();
        n.actiuni_sablon_d1 += 1;
        if fel == "raw" {
            // `raw` doar ferește textul de șablon: textul din șir e al autorului și rămâne
            let arg = act[3..].trim_start();
            if let Some(a) = arg.strip_prefix('`') {
                o.push_str(&a[..a.find('`').unwrap_or(a.len())]);
                n.raw_pastrate_d1 += 1;
            } else if let Some(a) = arg.strip_prefix('"') {
                let mut e = false;
                for ch in a.chars() {
                    if e { o.push(match ch { 'n' => '\n', 't' => '\t', c => c }); e = false; }
                    else if ch == '\\' { e = true; } else if ch == '"' { break; } else { o.push(ch); }
                }
                n.raw_pastrate_d1 += 1;
            }
        } else if INCLUZIUNI.contains(&fel.as_str()) {
            n.incluziuni_scoase_d1 += 1;
            o.push_str(santinela);
        }
        rest = &dupa[j + 2..];
    }
    o.push_str(rest);
    o
}

/// Constructorul de blocuri, comun pentru HTML și Markdown.
#[derive(Default)]
struct Constructor {
    iesire: Vec<Option<Bloc>>, // None = loc scos
    cur: String,
    cod: bool,
    titlu: bool,
    imagine: bool,
    numar: Numar,
}

fn strange_spatii(s: &str) -> String {
    let mut o = String::with_capacity(s.len());
    for (k, w) in s.split_whitespace().enumerate() {
        if k > 0 { o.push(' '); }
        o.push_str(w);
    }
    o
}

impl Constructor {
    fn rupe(&mut self) {
        let brut = core::mem::take(&mut self.cur);
        let (cod, titlu, imagine) = (self.cod, self.titlu, self.imagine);
        self.cod = false; self.titlu = false; self.imagine = false;
        let text = if cod {
            let linii: Vec<&str> = brut.split('\n').map(|l| l.trim_end()).collect();
            let a = linii.iter().position(|l| !l.is_empty());
            let z = linii.iter().rposition(|l| !l.is_empty());
            match (a, z) { (Some(a), Some(z)) => linii[a..=z].join("\n"), _ => String::new() }
        } else {
            strange_spatii(&brut).replace("``", "\"").replace("''", "\"")
        };
        if text.is_empty() {
            if imagine { self.iesire.push(None); }
            return;
        }
        if imagine && !cod {
            self.numar.paragrafe_gaura_d5 += 1;
            return;
        }
        if cod { self.numar.blocuri_cod_d4 += 1; }
        self.iesire.push(Some(Bloc { text, cod, titlu }));
    }

    /// D5c: paragraful dinaintea unui tabel scos care îl numește („shown in Table 71.1”, „Figure 3.2”) iese și el.
fn trimite_la_tabel(t: &str) -> bool {
    for cuv in ["Table ", "Figure "] {
        let mut from = 0;
        while let Some(p) = t[from..].find(cuv) {
            let r = &t[from + p + cuv.len()..];
            let tok: &str = r.split(|c: char| c.is_whitespace() || c == ',' || c == ')').next().unwrap_or("");
            let tok = tok.trim_end_matches('.');
            let mut parti = tok.split('.');
            let a = parti.next().unwrap_or("");
            let b = parti.next().unwrap_or("");
            if !a.is_empty() && a.chars().all(|c| c.is_ascii_alphanumeric()) && !b.is_empty() && b.chars().all(|c| c.is_ascii_digit()) { return true; }
            from += p + cuv.len();
        }
    }
    false
}

/// D5, vecinii unui loc scos; întoarce blocurile rămase.
    fn termina(mut self) -> (Vec<Bloc>, Numar) {
        self.rupe();
        let v = core::mem::take(&mut self.iesire);
        let mut scos = alloc::vec![false; v.len()];
        for i in 0..v.len() {
            if v[i].is_some() { continue; }
            if i > 0 {
                if let Some(b) = &v[i - 1] {
                    let ultim = b.text.chars().last().unwrap_or('.');
                    if !b.cod && !b.titlu && (ultim == ':' || !".?!\")'”’]".contains(ultim) || Self::trimite_la_tabel(&b.text)) { scos[i - 1] = true; }
                }
            }
            if let Some(Some(b)) = v.get(i + 1) {
                if !b.cod && !b.titlu && b.text.chars().next().map(|c| c.is_lowercase()).unwrap_or(false) { scos[i + 1] = true; }
            }
        }
        let mut o = Vec::new();
        for (i, b) in v.into_iter().enumerate() {
            match b {
                Some(b) if !scos[i] => o.push(b),
                Some(b) => { self.numar.paragrafe_langa_scos_d5 += 1; self.numar.cuvinte_langa_scos_d5 += b.text.split_whitespace().count() as u32; }
                None => {}
            }
        }
        (o, self.numar)
    }
}

const BLOCURI: &[&str] = &[
    "p", "div", "h1", "h2", "h3", "h4", "h5", "h6", "li", "ul", "ol", "dl", "dt", "dd", "tr", "td", "th",
    "blockquote", "hr", "caption", "center", "section", "article", "header", "footer", "figure", "figcaption",
    "main", "aside", "details", "summary",
];
/// D2c: clase (cuvinte întregi) ale căror elemente ies întregi: meniuri, sus/jos-ul paginii, ancorele de titlu.
const CLASE_SCOASE: &[&str] = &["sphinxsidebar", "related", "footer", "headerlink", "navheader", "navfooter", "admonition-title-link", "skip-link", "toc", "toctree-wrapper"];
const REGIUNI: &[&str] = &["script", "style", "head", "table", "iframe", "svg", "noscript", "nav", "form", "object", "title"];

fn atribut<'a>(attrs: &'a str, nume: &str) -> Option<&'a str> {
    let low = attrs.to_ascii_lowercase();
    let mut from = 0;
    while let Some(p) = low[from..].find(nume) {
        let i = from + p;
        let inainte_ok = i == 0 || !low.as_bytes()[i - 1].is_ascii_alphanumeric();
        let r = &attrs[i + nume.len()..];
        let r2 = r.trim_start();
        if inainte_ok && r2.starts_with('=') {
            let v = r2[1..].trim_start();
            if let Some(q) = v.chars().next().filter(|c| *c == '"' || *c == '\'') {
                let v = &v[1..];
                return Some(&v[..v.find(q).unwrap_or(v.len())]);
            }
            return Some(&v[..v.find(|c: char| c.is_whitespace() || c == '>').unwrap_or(v.len())]);
        }
        from = i + nume.len();
    }
    None
}

/// Citește o pagină HTML (D0–D7), cu D1 (șabloanele `{{…}}` ale site-ului Go).
pub fn din_html(intrare: &str, glife: &Glife) -> Doc { din_html_cu(intrare, glife, true) }

/// Ca `din_html`; cu `sabloane = false`, D1 nu se aplică: la paginile fără șabloane (Sphinx, DocBook) `{{` e text
/// sau cod (`'{{'` în `str.format`) și trebuie să rămână literă cu literă.
pub fn din_html_cu(intrare: &str, glife: &Glife, sabloane: bool) -> Doc {
    let mut c = Constructor::default();
    let mut titlu = String::new();
    // D0: antetul `<!--{ … }-->` (JSON): doar titlul.
    let mut s = intrare.trim_start_matches('\u{feff}');
    if s.trim_start().starts_with("<!--{") {
        if let Some(f) = s.find("}-->") {
            let antet = &s[..f];
            if let Some(p) = antet.find("\"Title\"") {
                let r = &antet[p + 7..];
                if let Some(a) = r.find('"') { let r = &r[a + 1..]; if let Some(z) = r.find('"') { titlu = r[..z].to_string(); } }
            }
            c.numar.antet_d0 += 1;
            s = &s[f + 4..];
        }
    }
    let sursa = if sabloane { scoate_sablon(s, SANTINELA_HTML, &mut c.numar) } else { String::from(s) };
    if !titlu.is_empty() { c.cur.push_str(&titlu); c.titlu = true; c.rupe(); }
    let b = sursa.as_str();
    let mut i = 0;
    let (mut in_pre, mut in_tt) = (0u32, 0u32);
    let mut spatiu = false;
    while i < b.len() {
        let rest = &b[i..];
        let ch = rest.chars().next().unwrap();
        if ch == '<' {
            if rest.starts_with("<!--") {
                i += rest.find("-->").map(|k| k + 3).unwrap_or(rest.len());
                continue;
            }
            if rest.starts_with("<!") || rest.starts_with("<?") {
                i += rest.find('>').map(|k| k + 1).unwrap_or(rest.len());
                continue;
            }
            let inchis = rest[1..].starts_with('/');
            let start = if inchis { 2 } else { 1 };
            let nume: String = rest[start..].chars().take_while(|c| c.is_ascii_alphanumeric()).collect::<String>().to_ascii_lowercase();
            // o etichetă începe cu o literă (`a < b`, `1<<24` din cod nu sunt etichete)
            if !nume.chars().next().map(|x| x.is_ascii_alphabetic()).unwrap_or(false) { c.cur.push('<'); i += 1; spatiu = false; continue; }
            // sfârșitul etichetei, cu ghilimele
            let mut k = start + nume.len();
            let bb = rest.as_bytes();
            let mut q: u8 = 0;
            while k < bb.len() {
                let x = bb[k];
                if q != 0 { if x == q { q = 0; } } else if x == b'"' || x == b'\'' { q = x; } else if x == b'>' { break; }
                k += 1;
            }
            let attrs = &rest[start + nume.len()..k.min(rest.len())];
            let auto_inchis = attrs.trim_end().ends_with('/');
            let lung = (k + 1).min(rest.len());
            i += lung;
            // D2: regiuni întregi
            let clasa = atribut(attrs, "class").unwrap_or("");
            // D2c: navigarea, căutarea și subsolul paginilor de documentație făcute de generatoare (Sphinx, DocBook):
            // `role` navigation / search / contentinfo, ori o clasă (cuvânt întreg) din `CLASE_SCOASE`; și ancora „¶”.
            let rol = atribut(attrs, "role").unwrap_or("");
            let navig = (nume == "div" && clasa.contains("navigation"))
                || matches!(rol, "navigation" | "search" | "contentinfo")
                || clasa.split_whitespace().any(|w| CLASE_SCOASE.contains(&w));
            let epigraf = nume == "span" && clasa.contains("epigraph");
            // D2d (DocBook): tabelul vine învelit, cu titlul lui („Table F.16. …”) deasupra; tot învelișul iese, ca un tabel
            let tabel = nume == "table" || (nume == "div" && clasa.split_whitespace().any(|w| matches!(w, "table" | "informaltable" | "figure" | "informalfigure")));
            let nota = (nume == "a" && (atribut(attrs, "name").map(|v| v.contains("footnote")).unwrap_or(false)
                || atribut(attrs, "href").map(|v| v.contains("#footnote")).unwrap_or(false)))
                // D6b (Sphinx): trimiterea la notă din text și eticheta notei („1”) ies; nota rămâne
                || clasa.split_whitespace().any(|w| w == "footnote-reference" || w == "fn-backref")
                || (nume == "dt" && clasa.split_whitespace().any(|w| w == "label"));
            if !inchis && !auto_inchis && (REGIUNI.contains(&nume.as_str()) || navig || epigraf || nota || tabel) {
                if nota { c.numar.semne_note_d6 += 1; while c.cur.ends_with(' ') { c.cur.pop(); } spatiu = false; }
                else if tabel { c.numar.tabele_scoase_d2 += 1; }
                else if epigraf { c.numar.epigrafe_scoase_d2 += 1; }
                else { c.numar.regiuni_scoase_d2 += 1; }
                if tabel || navig || epigraf { c.rupe(); }
                // un tabel scos e și el un „loc scos” (D5): fraza dinainte poate trimite la el
                if tabel { c.iesire.push(None); }
                i += sari_regiune(&b[i..], &nume);
                continue;
            }
            match nume.as_str() {
                "br" => { if in_pre == 0 { if in_tt > 0 { c.cod = true; } c.cur.push('\n'); } else { c.cur.push('\n'); } spatiu = false; }
                "pre" => { c.rupe(); if inchis { in_pre = in_pre.saturating_sub(1); } else { in_pre += 1; c.cod = true; } }
                "tt" => { if inchis { in_tt = in_tt.saturating_sub(1); } else { in_tt += 1; } }
                "sup" if !inchis => {
                    // D6c (DocBook): `<sup>[<a class="footnote">2</a>]</sup>` și `<sup class="para">[2] </sup>` sunt
                    // semne de notă, nu exponenți: ies întregi (nota rămâne la sfârșitul paginii)
                    let rest_sup = &b[i..];
                    let semn = rest_sup.to_ascii_lowercase().find("</sup>").map(|z| {
                        let mut t = String::new(); let mut in_tag = false;
                        for ch in rest_sup[..z].chars() { if ch == '<' { in_tag = true; } else if ch == '>' { in_tag = false; } else if !in_tag { t.push(ch); } }
                        let t = t.trim();
                        let semn = t.len() >= 3 && t.starts_with('[') && t.ends_with(']') && t[1..t.len() - 1].chars().all(|x| x.is_ascii_digit());
                        (semn, z + 6)
                    });
                    if let Some((true, lung)) = semn {
                        c.numar.semne_note_d6 += 1; i += lung;
                        while c.cur.ends_with(' ') { c.cur.pop(); } spatiu = false;
                    } else { c.cur.push('^'); spatiu = false; }
                }
                "sub" if !inchis => { c.cur.push('_'); spatiu = false; }
                "img" => {
                    let src = atribut(attrs, "src").unwrap_or("");
                    if let Some(g) = glife.cauta(src) { c.cur.push_str(g); c.numar.glife_d5 += 1; spatiu = false; }
                    else {
                        if src != "__loc_scos__" { c.numar.imagini_scoase_d5 += 1; }
                        if in_pre > 0 { if c.cur.trim().is_empty() { c.imagine = true; } }
                        else { c.imagine = true; }
                    }
                }
                x if BLOCURI.contains(&x) => {
                    // D8b: `<li><p>…` — paragraful dinăuntrul unui element de listă continuă rândul „- ”
                    if in_pre == 0 && !(x == "p" && !inchis && c.cur == "- ") {
                        c.rupe();
                        spatiu = false;
                        if !inchis && x.len() == 2 && x.starts_with('h') && x.as_bytes()[1].is_ascii_digit() { c.titlu = true; }
                        if !inchis && x == "li" { c.cur.push_str("- "); }
                    }
                }
                _ => {}
            }
            continue;
        }
        if ch == '&' {
            if let Some((t, l)) = decodeaza(rest) {
                c.cur.push_str(&t); i += l; spatiu = false; continue;
            }
            if rest[1..].chars().next().map(|c| c.is_ascii_alphanumeric() || c == '#').unwrap_or(false)
                && rest[1..].find(';').map(|p| p < 12 && rest[1..1 + p].chars().all(|c| c.is_ascii_alphanumeric() || c == '#')).unwrap_or(false) {
                c.numar.entitati_necunoscute_d3 += 1;
            }
            c.cur.push('&'); i += 1; spatiu = false; continue;
        }
        if in_pre > 0 { c.cur.push(ch); i += ch.len_utf8(); continue; }
        if ch.is_whitespace() {
            // în `<tt>`, rândul nou de după `<br>` nu înseamnă nimic; altundeva e un spațiu (`(define` + rând nou + `w`)
            if in_tt > 0 && (ch == '\n' || ch == '\r') && (c.cur.ends_with('\n') || c.cur.is_empty()) { i += 1; continue; }
            if !spatiu { c.cur.push(' '); spatiu = true; }
            i += ch.len_utf8();
            continue;
        }
        c.cur.push(ch); spatiu = false; i += ch.len_utf8();
    }
    let (blocuri, numar) = c.termina();
    Doc { titlu, autori: Vec::new(), blocuri, numar }
}

/// D2: lungimea până după eticheta de închidere a regiunii `nume` (cu cele de același fel deschise înăuntru).
fn sari_regiune(s: &str, nume: &str) -> usize {
    if nume == "script" || nume == "style" {
        let low = s.to_ascii_lowercase();
        let t = alloc::format!("</{}", nume);
        return match low.find(&t) { Some(p) => p + s[p..].find('>').map(|k| k + 1).unwrap_or(s.len() - p), None => s.len() };
    }
    let low = s.to_ascii_lowercase();
    let deschis = alloc::format!("<{}", nume);
    let inchis = alloc::format!("</{}", nume);
    let mut adancime = 1u32;
    let mut i = 0;
    while i < low.len() {
        let r = &low[i..];
        let Some(p) = r.find('<') else { return s.len(); };
        let r = &r[p..];
        let dupa = |pref: &str| r[pref.len()..].chars().next().map(|c| !c.is_ascii_alphanumeric()).unwrap_or(true);
        if r.starts_with(&inchis) && dupa(&inchis) {
            adancime -= 1;
            let k = r.find('>').map(|k| k + 1).unwrap_or(r.len());
            if adancime == 0 { return i + p + k; }
            i += p + k;
            continue;
        }
        if r.starts_with(&deschis) && dupa(&deschis) {
            let k = r.find('>').map(|k| k + 1).unwrap_or(r.len());
            if !r[..k].trim_end_matches('>').ends_with('/') { adancime += 1; }
            i += p + k;
            continue;
        }
        i += p + 1;
    }
    s.len()
}

/// D8: un rând de Markdown → text (legături, imagini, sublinieri, cod din rând, HTML din rând, entități).
fn md_rand(s: &str, c: &mut Constructor) -> String {
    let mut o = String::with_capacity(s.len());
    let b = s;
    let mut i = 0;
    let mut in_cod = false;
    while i < b.len() {
        let r = &b[i..];
        let ch = r.chars().next().unwrap();
        if ch == '`' {
            let n = r.chars().take_while(|c| *c == '`').count();
            in_cod = !in_cod; i += n; continue;
        }
        if in_cod { o.push(ch); i += ch.len_utf8(); continue; }
        if ch == '\\' {
            if let Some(n) = r[1..].chars().next().filter(|c| c.is_ascii_punctuation()) { o.push(n); i += 1 + n.len_utf8(); continue; }
        }
        if r.starts_with("![") {
            if let Some(l) = leg(r, 1) { c.numar.imagini_md_d8 += 1; c.imagine = true; i += l.2; continue; }
        }
        if ch == '[' {
            if let Some((a, z, l)) = leg(r, 0) { o.push_str(&md_rand(&r[a..z], c)); i += l; continue; }
        }
        if r.starts_with("**") || r.starts_with("__") { i += 2; continue; }
        if ch == '_' || ch == '*' {
            // subliniere simplă: deschisă după un semn care nu e literă, închisă înaintea unuia care nu e literă
            let prev_ok = o.chars().last().map(|p| !p.is_alphanumeric()).unwrap_or(true);
            let urm = r[1..].chars().next();
            if prev_ok && urm.map(|u| !u.is_whitespace() && u != ch).unwrap_or(false) {
                let corp = &r[1..];
                let mut gasit = None;
                for (k, x) in corp.char_indices() {
                    if x == '`' { break; }
                    if x == ch && k > 0 {
                        let inainte = corp[..k].chars().last().unwrap();
                        let dupa = corp[k + 1..].chars().next();
                        if !inainte.is_whitespace() && dupa.map(|d| !d.is_alphanumeric()).unwrap_or(true) { gasit = Some(k); break; }
                    }
                }
                if let Some(k) = gasit {
                    let interior = md_rand(&corp[..k], c);
                    o.push_str(&interior);
                    i += 1 + k + 1;
                    continue;
                }
            }
        }
        if ch == '<' {
            let nume: String = r[1..].trim_start_matches('/').chars().take_while(|c| c.is_ascii_alphanumeric()).collect();
            if r.starts_with("<http") {
                if let Some(z) = r.find('>') { o.push_str(&r[1..z]); i += z + 1; continue; }
            }
            if nume.chars().next().map(|x| x.is_ascii_alphabetic()).unwrap_or(false) {
                if let Some(z) = r.find('>') {
                    let low = nume.to_ascii_lowercase();
                    if low == "img" { c.numar.imagini_md_d8 += 1; c.imagine = true; }
                    if low == "br" { o.push(' '); }
                    i += z + 1; continue;
                }
            }
        }
        if ch == '&' {
            if let Some((t, l)) = decodeaza(r) { o.push_str(&t); i += l; continue; }
        }
        o.push(ch); i += ch.len_utf8();
    }
    o
}

/// O legătură `[text](adresă)` sau `[text][ref]` la începutul lui `r` (după `pref` caractere): (început text, sfârșit text, lungime).
fn leg(r: &str, pref: usize) -> Option<(usize, usize, usize)> {
    let a = pref + 1;
    let mut adanc = 1; let mut z = None;
    for (k, ch) in r[a..].char_indices() {
        if ch == '[' { adanc += 1; }
        if ch == ']' { adanc -= 1; if adanc == 0 { z = Some(a + k); break; } }
    }
    let z = z?;
    let dupa = &r[z + 1..];
    if dupa.starts_with('(') {
        let mut ad = 0;
        for (k, ch) in dupa.char_indices() {
            if ch == '(' { ad += 1; }
            if ch == ')' { ad -= 1; if ad == 0 { return Some((a, z, z + 1 + k + 1)); } }
        }
        return None;
    }
    if dupa.starts_with('[') { let k = dupa.find(']')?; return Some((a, z, z + 1 + k + 1)); }
    Some((a, z, z + 1))
}

fn e_element_lista(l: &str) -> bool {
    let t = l.trim_start();
    if t.starts_with("- ") || t.starts_with("* ") || t.starts_with("+ ") { return true; }
    let n = t.chars().take_while(|c| c.is_ascii_digit()).count();
    n > 0 && n < 4 && (t[n..].starts_with(". ") || t[n..].starts_with(") "))
}

fn e_definitie_legatura(l: &str) -> bool {
    let t = l.trim_start();
    if !t.starts_with('[') { return false; }
    match t.find("]:") { Some(p) => !t[1..p].contains(']'), None => false }
}

/// Citește o pagină Markdown (D0, D1, D4, D5, D8).
pub fn din_md(intrare: &str) -> Doc { din_md_cu(intrare, &|_| None) }

/// D1b: desface `{{#include cale[:început[:sfârșit]]}}`, `{{#include cale:ancoră}}` și `{{#rustdoc_include …}}` (felul
/// în care cărțile Rust își iau exemplele din fișiere alăturate, după regulile publice ale uneltei lor de cărți):
/// `:N` = doar rândul N; `:A:B` = rândurile A–B (oricare poate lipsi); `:nume` = rândurile dintre `ANCHOR: nume` și
/// `ANCHOR_END: nume`; rândurile `ANCHOR` / `ANCHOR_END` ies mereu. La `rustdoc_include` se ia doar partea arătată
/// cititorului. `citeste` primește calea scrisă în pagină; ce nu se poate citi rămâne și iese apoi la D1 („loc scos”).
pub fn desfa_incluziuni(s: &str, citeste: &dyn Fn(&str) -> Option<String>, n: &mut Numar) -> String {
    let mut o = String::with_capacity(s.len());
    let mut rest = s;
    loop {
        let p1 = rest.find("{{#include ");
        let p2 = rest.find("{{#rustdoc_include ");
        let p = match (p1, p2) { (Some(a), Some(b)) => a.min(b), (Some(a), None) => a, (None, Some(b)) => b, (None, None) => break };
        let Some(z) = rest[p..].find("}}") else { break };
        let act = &rest[p + 3..p + z];
        let arg = act.split_once(' ').map(|x| x.1).unwrap_or("").trim();
        let (cale, sel) = match arg.split_once(':') { Some((a, b)) => (a, Some(b)), None => (arg, None) };
        match citeste(cale) {
            Some(f) => {
                o.push_str(&rest[..p]);
                let linii: Vec<&str> = f.lines().collect();
                let ales: Vec<&str> = match sel {
                    None => linii.clone(),
                    Some(x) if x.chars().next().map(|c| c.is_ascii_digit() || c == ':').unwrap_or(false) => {
                        let (a, b) = match x.split_once(':') { Some((a, b)) => (a, Some(b)), None => (x, None) };
                        let a: usize = a.parse().unwrap_or(1).max(1);
                        let b: usize = match b { None => a, Some("") => linii.len(), Some(b) => b.parse().unwrap_or(linii.len()) };
                        linii.iter().enumerate().filter(|(i, _)| i + 1 >= a && i + 1 <= b).map(|(_, l)| *l).collect()
                    }
                    Some(nume) => {
                        let mut in_a = false; let mut v = Vec::new();
                        for l in &linii {
                            let t = l.trim();
                            let nume_dupa = |sem: &str| t.split_once(sem).map(|x| x.1.trim().trim_end_matches("*/").trim() == nume).unwrap_or(false);
                            if nume_dupa("ANCHOR_END:") { in_a = false; continue; }
                            if nume_dupa("ANCHOR:") { in_a = true; continue; }
                            if in_a { v.push(*l); }
                        }
                        v
                    }
                };
                let mut prim = true;
                for l in ales {
                    if l.contains("ANCHOR:") || l.contains("ANCHOR_END:") { continue; }
                    if !prim { o.push('\n'); }
                    o.push_str(l); prim = false;
                }
                n.incluziuni_desfacute_d1 += 1;
            }
            None => { o.push_str(&rest[..p + z + 2]); }
        }
        rest = &rest[p + z + 2..];
    }
    o.push_str(rest);
    o
}

/// D8: comentariile HTML (`<!-- … -->`, și pe mai multe rânduri) ies, în afara blocurilor de cod cu gard.
fn scoate_comentarii_md(s: &str) -> String {
    let mut o = String::with_capacity(s.len());
    let mut in_gard = false;
    let mut in_com = false;
    for l in s.split_inclusive('\n') {
        let t = l.trim_start();
        if !in_com && (t.starts_with("```") || t.starts_with("~~~")) { in_gard = !in_gard; o.push_str(l); continue; }
        if in_gard { o.push_str(l); continue; }
        let mut rest = l;
        let mut iesit = String::new();
        loop {
            if in_com {
                match rest.find("-->") { Some(p) => { rest = &rest[p + 3..]; in_com = false; } None => break }
            } else {
                match rest.find("<!--") { Some(p) => { iesit.push_str(&rest[..p]); rest = &rest[p + 4..]; in_com = true; } None => { iesit.push_str(rest); break; } }
            }
        }
        // un rând care avea doar un comentariu dispare cu totul (nu lasă un rând gol în plus)
        if iesit.trim().is_empty() && !l.trim().is_empty() { continue; }
        if in_com && !iesit.ends_with('\n') { iesit.push('\n'); }
        o.push_str(&iesit);
    }
    o
}

/// Ca [`din_md`], cu incluziunile desfăcute prin `citeste` (D1b).
pub fn din_md_cu(intrare: &str, citeste: &dyn Fn(&str) -> Option<String>) -> Doc {
    let mut c = Constructor::default();
    let mut s = intrare.trim_start_matches('\u{feff}');
    let mut titlu = String::new();
    let mut autori = Vec::new();
    if s.starts_with("---\n") || s.starts_with("---\r\n") {
        let corp = &s[4..];
        if let Some(f) = corp.find("\n---") {
            let antet = &corp[..f];
            let mut in_by = false;
            for r in antet.lines() {
                if let Some(t) = r.strip_prefix("title:") { titlu = t.trim().trim_matches('"').to_string(); in_by = false; continue; }
                if r.starts_with("by:") {
                    in_by = true;
                    let v = r[3..].trim(); if !v.is_empty() { autori.push(v.trim_matches('"').to_string()); }
                    continue;
                }
                if in_by { if let Some(v) = r.trim_start().strip_prefix("- ") { autori.push(v.trim().trim_matches('"').to_string()); continue; } }
                if !r.starts_with(' ') && !r.starts_with('-') { in_by = false; }
            }
            c.numar.antet_d0 += 1;
            let dupa = &corp[f + 4..];
            s = dupa.find('\n').map(|k| &dupa[k + 1..]).unwrap_or("");
        }
    }
    let desfacut = desfa_incluziuni(s, citeste, &mut c.numar);
    let desfacut = scoate_comentarii_md(&desfacut);
    let sursa = scoate_sablon(&desfacut, &alloc::format!("\n{}\n", SANTINELA_MD), &mut c.numar);
    if !titlu.is_empty() { c.cur.push_str(&titlu); c.titlu = true; c.rupe(); }
    let linii: Vec<&str> = sursa.lines().collect();
    let mut k = 0;
    let mut para: Vec<String> = Vec::new();
    let goleste = |para: &mut Vec<String>, c: &mut Constructor| {
        if para.is_empty() { return; }
        let t = para.join(" ");
        para.clear();
        let t = md_rand(&t, c);
        c.cur.push_str(&t);
        c.rupe();
    };
    // în interiorul unei liste, rândurile indentate continuă elementul (nu sunt cod)
    let mut lista = false;
    while k < linii.len() {
        let l = linii[k].trim_end_matches('\r');
        let t = l.trim_start();
        let indentat = l.starts_with('\t') || l.starts_with("    ");
        if !l.trim().is_empty() && !indentat && !e_element_lista(l) && !t.starts_with("```") && !t.starts_with("~~~") { lista = false; }
        if t.starts_with("```") || t.starts_with("~~~") {
            goleste(&mut para, &mut c);
            let gard = &t[..3];
            let w = l.len() - t.len();
            // D4b: în blocurile `rust`, rândurile ascunse la afișare (`# …`) ies, ca textul să fie cel pe care îl vede cititorul
            let rust = t[3..].trim_start().starts_with("rust");
            k += 1;
            let mut cod = String::new();
            while k < linii.len() && !linii[k].trim_start().starts_with(gard) {
                let x = linii[k].trim_end_matches('\r');
                if rust { let z = x.trim_start(); if z == "#" || z.starts_with("# ") { c.numar.linii_ascunse_d4 += 1; k += 1; continue; } }
                // conținutul pierde indentarea gardului (blocul e într-un element de listă)
                let mut taiat = 0;
                let mut y = x;
                while taiat < w { if let Some(r) = y.strip_prefix(' ') { y = r; taiat += 1; } else if let Some(r) = y.strip_prefix('\t') { y = r; taiat += 4; } else { break; } }
                cod.push_str(y); cod.push('\n'); k += 1;
            }
            k += 1;
            c.cur.push_str(&cod); c.cod = true; c.rupe();
            continue;
        }
        if l.trim().is_empty() || t == ">" { goleste(&mut para, &mut c); k += 1; continue; }
        if t == SANTINELA_MD { goleste(&mut para, &mut c); c.imagine = true; c.rupe(); k += 1; continue; }
        if lista && indentat {
            if para.is_empty() || e_element_lista(t) { goleste(&mut para, &mut c); }
            para.push(t.to_string()); k += 1; continue;
        }
        if para.is_empty() && indentat {
            let mut cod = String::new();
            while k < linii.len() {
                let x = linii[k].trim_end_matches('\r');
                if x.starts_with('\t') { cod.push_str(&x[1..]); }
                else if let Some(y) = x.strip_prefix("    ") { cod.push_str(y); }
                else if x.trim().is_empty() {
                    let urm = linii[k + 1..].iter().find(|y| !y.trim().is_empty());
                    if urm.map(|y| y.starts_with('\t') || y.starts_with("    ")).unwrap_or(false) { cod.push('\n'); k += 1; continue; }
                    break;
                } else { break; }
                cod.push('\n'); k += 1;
            }
            c.cur.push_str(&cod); c.cod = true; c.rupe();
            continue;
        }
        if t.starts_with('#') {
            goleste(&mut para, &mut c);
            let mut h = t.trim_start_matches('#').trim().trim_end_matches('#').trim();
            // D8: ancora de la capătul titlului (`{#nume}`) iese
            if h.ends_with('}') { if let Some(p) = h.rfind("{#") { h = h[..p].trim_end(); } }
            let h = md_rand(h, &mut c);
            c.cur.push_str(&h); c.titlu = true; c.rupe();
            k += 1; continue;
        }
        if e_definitie_legatura(l) { k += 1; continue; }
        if e_element_lista(l) { goleste(&mut para, &mut c); para.push(t.to_string()); lista = true; k += 1; continue; }
        if t.starts_with('<') && para.is_empty() {
            // un bloc de HTML: doar textul lui
            let r = md_rand(t, &mut c);
            if r.trim().is_empty() { if c.imagine { c.rupe(); } k += 1; continue; }
            para.push(t.to_string()); k += 1; continue;
        }
        // citatul (`>`) pierde semnul; `\` la capăt de rând e doar o rupere de rând
        let r = t.strip_prefix("> ").or_else(|| t.strip_prefix('>')).unwrap_or(t);
        para.push(r.trim_end_matches('\\').trim_end().to_string());
        k += 1;
    }
    goleste(&mut para, &mut c);
    let (blocuri, numar) = c.termina();
    Doc { titlu, autori, blocuri, numar }
}

/// Un șir JSON (RFC 8259): ghilimele, bara inversă și caracterele de control scăpate.
pub fn json_sir(s: &str) -> String {
    let mut o = String::with_capacity(s.len() + 2);
    o.push('"');
    for ch in s.chars() {
        match ch {
            '"' => o.push_str("\\\""), '\\' => o.push_str("\\\\"), '\n' => o.push_str("\\n"), '\r' => o.push_str("\\r"),
            '\t' => o.push_str("\\t"),
            c if (c as u32) < 0x20 => { o.push_str(&alloc::format!("\\u{:04x}", c as u32)); }
            c => o.push(c),
        }
    }
    o.push('"');
    o
}
