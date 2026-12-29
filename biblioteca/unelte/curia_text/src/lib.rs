//! `curia_text` — regulile CC0–CC9 ale rețetei `biblioteca/retete/curia-ro/RETETA.md` §5: textul hotărârilor și al
//! concluziilor Curții de Justiție a UE, din fișierele (X)HTML românești luate de la Oficiul pentru Publicații. Scris de
//! sesiunea `biblioteca`, 29 dec 2026, după forma fișierelor văzute în proba de 40 (sămânța 2026122908). `no_std + alloc`,
//! fără expresii regulate; martorul: `retete/curia-ro/martor/curata_curia.py` (aceeași ieșire, la octet).
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

/// CC7: textele cu mai puțin de atâtea cuvinte ies.
pub const PRAG_CUVINTE: u64 = 200;

/// Cele cinci forme văzute (CC0).
#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Forma {
    /// fmx2xhtml: hotărâri și concluzii întregi, cu puncte numerotate în tabele.
    F1,
    /// „listNotice” cu secțiunea „Motivele” (hotărâre întreagă).
    F2,
    /// „listNotice” cu secțiunea concluziilor.
    F4,
    /// doar obiectul și dispozitivul, sau rezumatul cu cuvinte-cheie: nu e textul întreg.
    Sumar,
    Necunoscut,
}

impl Forma {
    pub fn nume(self) -> &'static str {
        match self {
            Forma::F1 => "F1",
            Forma::F2 => "F2",
            Forma::F4 => "F4",
            Forma::Sumar => "SUMAR",
            Forma::Necunoscut => "NECUNOSCUT",
        }
    }
}

pub const ANCORA_MO: &str = "<a name=\"MO\"/>";
pub const ANCORA_OP: &str = "<a name=\"OP\"/>";
pub const PUNCT1: &str = "<p class=\"count\" id=\"point1\"";

/// CC0: forma fișierului.
pub fn forma(t: &str) -> Forma {
    if t.contains("class=\"listNotice\"") {
        if t.contains(ANCORA_MO) {
            return Forma::F2;
        }
        if t.contains(ANCORA_OP) {
            return Forma::F4;
        }
        return Forma::Sumar;
    }
    if t.contains("fmx2xhtml") && t.contains("class=\"count\"") {
        return Forma::F1;
    }
    if t.contains("C01Introduction") || t.contains("C02MotClenumerote") {
        return Forma::Sumar;
    }
    Forma::Necunoscut
}

/// Citirea ca în Python (`open(..., encoding='utf-8').read()`): CR LF și CR singur devin LF.
pub fn linii_unix(s: &str) -> String {
    let mut o = String::with_capacity(s.len());
    let mut it = s.chars().peekable();
    while let Some(c) = it.next() {
        if c == '\r' {
            if it.peek() == Some(&'\n') {
                it.next();
            }
            o.push('\n');
        } else {
            o.push(c);
        }
    }
    o
}

fn e_alb(c: char) -> bool {
    matches!(c, ' ' | '\t' | '\r' | '\n' | '\u{a0}' | '\u{2009}' | '\u{202f}')
}

/// Albul din regula `\s` a lui Python, cât trebuie pentru `<p\s…>` și `<br\s*/?>`.
fn ws(c: char) -> bool {
    c.is_whitespace() || matches!(c, '\u{1c}'..='\u{1f}')
}

/// Paragrafele `<p …>…</p>` în ordine: (atributele, conținutul). Ca `<p(\s[^>]*)?>(.*?)</p>`, cu punct-pe-tot.
pub fn paragrafe_html(t: &str) -> Vec<(&str, &str)> {
    let mut out = Vec::new();
    let mut i = 0;
    while let Some(k) = t[i..].find("<p") {
        let a = i + k;
        let dupa = a + 2;
        let rest = &t[dupa..];
        let c = rest.chars().next();
        let (atr, cont_start) = match c {
            Some('>') => ("", dupa + 1),
            Some(ch) if ws(ch) => match rest.find('>') {
                Some(g) => (&t[dupa..dupa + g], dupa + g + 1),
                None => break,
            },
            _ => {
                i = dupa;
                continue;
            }
        };
        match t[cont_start..].find("</p>") {
            Some(e) => {
                out.push((atr, &t[cont_start..cont_start + e]));
                i = cont_start + e + 4;
            }
            None => break,
        }
    }
    out
}

/// CC1: `<br>` → spațiu, apoi orice `<…>` scos.
fn fara_etichete(h: &str) -> String {
    // trecerea 1: <br\s*/?>
    let mut a = String::with_capacity(h.len());
    let mut i = 0;
    while i < h.len() {
        let r = &h[i..];
        if r.starts_with("<br") {
            let mut j = i + 3;
            for ch in h[j..].chars() {
                if ws(ch) {
                    j += ch.len_utf8();
                } else {
                    break;
                }
            }
            if h[j..].starts_with('/') {
                j += 1;
            }
            if h[j..].starts_with('>') {
                a.push(' ');
                i = j + 1;
                continue;
            }
        }
        let ch = r.chars().next().unwrap();
        a.push(ch);
        i += ch.len_utf8();
    }
    // trecerea 2: <[^>]*>
    let mut b = String::with_capacity(a.len());
    let mut i = 0;
    while i < a.len() {
        let r = &a[i..];
        if r.starts_with('<') {
            if let Some(g) = r.find('>') {
                i += g + 1;
                continue;
            }
        }
        let ch = r.chars().next().unwrap();
        b.push(ch);
        i += ch.len_utf8();
    }
    b
}

/// CC1: entitățile numerice (`&#123;`, `&#x1F;`), apoi `&lt; &gt; &quot; &apos; &nbsp; &amp;`, în ordinea asta.
pub fn entitati(s: &str) -> String {
    let mut o = String::with_capacity(s.len());
    let mut i = 0;
    while i < s.len() {
        let r = &s[i..];
        if r.starts_with("&#") {
            let b = r.as_bytes();
            let hex = b.len() > 2 && (b[2] == b'x' || b[2] == b'X');
            let st = if hex { 3 } else { 2 };
            let mut j = st;
            while j < b.len() && (if hex { b[j].is_ascii_hexdigit() } else { b[j].is_ascii_digit() }) {
                j += 1;
            }
            let mut gata = false;
            if j > st && j < b.len() && b[j] == b';' {
                let cif = &r[st..j];
                let v = if hex { u32::from_str_radix(cif, 16).ok() } else { cif.parse::<u32>().ok() };
                if let Some(c) = v.and_then(char::from_u32) {
                    o.push(c);
                    i += j + 1;
                    gata = true;
                } else {
                    o.push_str(&r[..j + 1]);
                    i += j + 1;
                    gata = true;
                }
            }
            if gata {
                continue;
            }
        }
        let ch = r.chars().next().unwrap();
        o.push(ch);
        i += ch.len_utf8();
    }
    let o = o.replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", "\"").replace("&apos;", "'");
    o.replace("&nbsp;", "\u{a0}").replace("&amp;", "&")
}

/// CC1 + CC5: textul unui paragraf, cu albul strâns într-un spațiu și capetele tăiate.
pub fn curat_par(h: &str) -> String {
    let t = entitati(&fara_etichete(h));
    let mut o = String::with_capacity(t.len());
    let mut sp = false;
    for c in t.chars() {
        if e_alb(c) {
            sp = true;
        } else {
            if sp && !o.is_empty() {
                o.push(' ');
            }
            sp = false;
            o.push(c);
        }
    }
    o
}

/// CC6: sedila → virgula.
pub fn virgula(s: &str) -> String {
    s.chars()
        .map(|c| match c {
            'ş' => 'ș',
            'ţ' => 'ț',
            'Ş' => 'Ș',
            'Ţ' => 'Ț',
            c => c,
        })
        .collect()
}

/// CC2 + CC3 + CC4 pentru F1: de la punctul 1 până la semnături / note / `</body>`; trimiterile la note scoase;
/// paragraful `count` (numărul punctului sau liniuța) lipit cu un spațiu de paragraful de după.
pub fn paragrafe_f1(t: &str) -> Vec<String> {
    let a = t.find(PUNCT1);
    let mut b: Option<usize> = None;
    for k in [t.find("<div class=\"signaturecase\""), t.find("<hr class=\"note\""), t.find("</body>")] {
        if let Some(k) = k {
            b = Some(match b {
                Some(x) if x < k => x,
                _ => k,
            });
        }
    }
    let b = b.unwrap_or(t.len());
    let a = match a {
        Some(a) if a < b => a,
        _ => return Vec::new(),
    };
    let corp = scoate_note_f1(&scoate_note_paranteze(&t[a..b]));
    let mut out: Vec<String> = Vec::new();
    let mut pref: Option<String> = None;
    for (atr, h) in paragrafe_html(&corp) {
        let x = curat_par(h);
        if atr.contains("class=\"count") {
            pref = Some(match pref {
                None => x,
                Some(p) => {
                    let mut p = p;
                    p.push(' ');
                    p.push_str(&x);
                    p
                }
            });
            continue;
        }
        if x.is_empty() {
            continue;
        }
        match pref.take() {
            Some(p) if !p.is_empty() => {
                let mut p = p;
                p.push(' ');
                p.push_str(&x);
                out.push(p);
            }
            _ => out.push(x),
        }
    }
    if let Some(p) = pref {
        if !p.is_empty() {
            out.push(p);
        }
    }
    out
}

fn alb4(c: char) -> bool {
    matches!(c, ' ' | '\t' | '\r' | '\n' | '\u{a0}')
}

/// Câți octeți de alb4 sunt la începutul lui `r`.
fn sari_alb(r: &str) -> usize {
    r.chars().take_while(|&c| alb4(c)).map(char::len_utf8).sum()
}

/// CC4b: `[ \t\r\n]*\([ \t\r\n]*<span class="note">…</span>[ \t\r\n]*\)` scos (fără să treacă peste alt `</span>`).
fn scoate_note_paranteze(c: &str) -> String {
    const S: &str = "<span class=\"note\">";
    let mut o = String::with_capacity(c.len());
    let mut i = 0;
    while i < c.len() {
        let r = &c[i..];
        if r.starts_with('(') {
            let j = 1 + sari_alb(&r[1..]);
            if r[j..].starts_with(S) {
                if let Some(e) = r[j + S.len()..].find("</span>") {
                    let mut k = j + S.len() + e + 7;
                    k += sari_alb(&r[k..]);
                    if r[k..].starts_with(')') {
                        while o.ends_with(alb4) {
                            o.pop();
                        }
                        i += k + 1;
                        continue;
                    }
                }
            }
        }
        let ch = r.chars().next().unwrap();
        o.push(ch);
        i += ch.len_utf8();
    }
    o
}

/// `<span class="note">.*?</span>` scos (cu punct-pe-tot).
fn scoate_note_f1(c: &str) -> String {
    const S: &str = "<span class=\"note\">";
    let mut o = String::with_capacity(c.len());
    let mut i = 0;
    while let Some(k) = c[i..].find(S) {
        let a = i + k;
        match c[a + S.len()..].find("</span>") {
            Some(e) => {
                o.push_str(&c[i..a]);
                i = a + S.len() + e + 7;
            }
            None => break,
        }
    }
    o.push_str(&c[i..]);
    o
}

/// Dacă paragraful e o notă de la sfârșit, „(n) – …” sau „(n) .”: numărul ei.
pub fn nota(p: &str) -> Option<u32> {
    let b = p.as_bytes();
    if b.first() != Some(&b'(') {
        return None;
    }
    let mut j = 1;
    while j < b.len() && j <= 3 && b[j].is_ascii_digit() {
        j += 1;
    }
    if j == 1 || j >= b.len() || b[j] != b')' {
        return None;
    }
    let n: u32 = p[1..j].parse().ok()?;
    let r = &p[j + 1..];
    let r1 = r.strip_prefix(' ').unwrap_or(r);
    if r1.starts_with('–') || r1.starts_with('-') {
        return Some(n);
    }
    // ` ?\.?\Z`
    if r.is_empty() || r == " " || r == "." || r == " ." {
        return Some(n);
    }
    None
}

/// CC4 (F2, F4): semnele de notă `(n)` lipite de cuvântul dinainte, scoase doar dacă nota n e la sfârșit.
fn scoate_semne(p: &str, bune: &[String]) -> String {
    let mut o = String::with_capacity(p.len());
    let mut prev: Option<char> = None;
    let mut i = 0;
    while i < p.len() {
        let r = &p[i..];
        if r.starts_with('(') {
            if let Some(pc) = prev {
                if pc != ' ' && pc != '(' {
                    let b = r.as_bytes();
                    let mut j = 1;
                    while j < b.len() && j <= 3 && b[j].is_ascii_digit() {
                        j += 1;
                    }
                    if j > 1 && j < b.len() && b[j] == b')' {
                        // `(?: (?=[.,;:)]))?`: un spațiu urmat de semn de punctuație face parte din potrivire
                        let mut m = j + 1;
                        if m + 1 < b.len() && b[m] == b' ' && matches!(b[m + 1], b'.' | b',' | b';' | b':' | b')') {
                            m += 1;
                        }
                        let ultim = b[m - 1] as char;
                        if !bune.iter().any(|x| x.as_str() == &r[1..j]) {
                            o.push_str(&r[..m]);
                        }
                        prev = Some(ultim);
                        i += m;
                        continue;
                    }
                }
            }
        }
        let ch = r.chars().next().unwrap();
        o.push(ch);
        prev = Some(ch);
        i += ch.len_utf8();
    }
    o
}

/// CC2 + CC2b + CC4 pentru F2 și F4: paragrafele de după ancoră, fără cuprinsul de la început și fără notele de la sfârșit.
pub fn paragrafe_f24(t: &str, ancora: &str) -> Vec<String> {
    let a = t.find(ancora).map(|a| a + ancora.len()).unwrap_or(t.len());
    let mut pars: Vec<String> = paragrafe_html(&t[a..]).into_iter().map(|(_, h)| curat_par(h)).filter(|x| !x.is_empty()).collect();
    if pars.len() > 1 && pars[0] == "Cuprins" {
        let j = (2..pars.len()).find(|&j| pars[j] == pars[1]);
        pars = match j {
            Some(j) => pars.split_off(j),
            None => pars.split_off(1),
        };
    }
    let mut k = pars.len();
    while k > 0 && nota(&pars[k - 1]).is_some() {
        k -= 1;
    }
    if k < pars.len() {
        let nums: Vec<u32> = pars[k..].iter().map(|p| nota(p).unwrap()).collect();
        let la_rand = nums.iter().enumerate().all(|(i, &n)| n == nums[0] + i as u32);
        if la_rand {
            pars.truncate(k);
            let bune: Vec<String> = nums.iter().map(|n| alloc::format!("{}", n)).collect();
            pars = pars.iter().map(|p| scoate_semne(p, &bune)).collect();
        }
    }
    pars
}

/// Cuvintele: bucăți despărțite de spațiu, tab, CR, LF.
pub fn cuvinte(t: &str) -> u64 {
    bucati(t).count() as u64
}

fn bucati(t: &str) -> impl Iterator<Item = &str> {
    t.split(|c| matches!(c, ' ' | '\t' | '\r' | '\n')).filter(|x| !x.is_empty())
}

const ONOR: [&str; 17] = [
    "domnul", "domnului", "domnii", "domnilor", "doamna", "doamnei", "doamnele", "doamnelor", "dl", "dna", "domnișoara",
    "domnișoarei", "herr", "frau", "mr", "mrs", "ms",
];

fn taie(x: &str) -> &str {
    x.trim_matches(|c| matches!(c, ',' | ';' | ':' | '(' | ')' | '„' | '”' | '«' | '»' | '"'))
}

/// CC9: (nume întregi, doar inițiale) după un cuvânt de politețe.
pub fn nume_om(text: &str) -> (u64, u64) {
    let w: Vec<&str> = bucati(text).map(taie).collect();
    let (mut plin, mut initiale) = (0u64, 0u64);
    for i in 0..w.len() {
        let mic: String = w[i].to_lowercase();
        let mic = mic.trim_end_matches('.');
        if !ONOR.contains(&mic) {
            continue;
        }
        let mut j = i + 1;
        let mut ini = false;
        while j < w.len() {
            let c: Vec<char> = w[j].chars().collect();
            if c.len() == 2 && c[0].is_uppercase() && c[1] == '.' {
                j += 1;
                ini = true;
            } else {
                break;
            }
        }
        if j < w.len() {
            let c: Vec<char> = w[j].chars().collect();
            if c.len() >= 2 && c[0].is_uppercase() && c[1].is_alphabetic() && c[1].is_lowercase() {
                plin += 1;
                continue;
            }
            if c.len() == 1 && c[0].is_uppercase() {
                ini = true;
            }
        }
        if ini {
            initiale += 1;
        }
    }
    (plin, initiale)
}

/// Un șir scris ca JSON (RFC 8259 §7), luat din `unelte/dgt_tm/src/json.rs` (al nostru).
pub fn scrie_sir(o: &mut String, t: &str) {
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
                let v = c as u32;
                o.push_str("\\u00");
                o.push(H[(v >> 4) as usize] as char);
                o.push(H[(v & 15) as usize] as char);
            }
            c => o.push(c),
        }
    }
    o.push('"');
}

/// Rezultatul unui document: `Ok((forma, text, cuvinte, initiale))` sau `Err(motiv)`.
pub fn document(t: &str) -> Result<(Forma, String, u64, bool), &'static str> {
    let f = forma(t);
    let pars = match f {
        Forma::F1 => {
            if !t.contains(PUNCT1) {
                return Err("FARA_PUNCT1");
            }
            paragrafe_f1(t)
        }
        Forma::F2 => paragrafe_f24(t, ANCORA_MO),
        Forma::F4 => paragrafe_f24(t, ANCORA_OP),
        Forma::Sumar => return Err("SUMAR"),
        Forma::Necunoscut => return Err("NECUNOSCUT"),
    };
    let text = virgula(&pars.join("\n"));
    let n = cuvinte(&text);
    if n < PRAG_CUVINTE {
        return Err("SCURT");
    }
    let (plin, ini) = nume_om(&text);
    if plin > 0 {
        return Err("NUME_OM");
    }
    Ok((f, text, n, ini > 0))
}

/// Rândul de ieșire, ca `json.dumps(..., ensure_ascii=False)` din martor.
pub fn rand_iesire(id: &str, fel: &str, an: &str, f: Forma, n: u64, text: &str) -> String {
    let mut o = String::from("{\"id\": ");
    scrie_sir(&mut o, id);
    o.push_str(", \"fel\": ");
    scrie_sir(&mut o, fel);
    o.push_str(", \"an\": ");
    o.push_str(an);
    o.push_str(", \"forma\": ");
    scrie_sir(&mut o, f.nume());
    o.push_str(", \"cuvinte\": ");
    o.push_str(&alloc::format!("{}", n));
    o.push_str(", \"text\": ");
    scrie_sir(&mut o, text);
    o.push('}');
    o
}
