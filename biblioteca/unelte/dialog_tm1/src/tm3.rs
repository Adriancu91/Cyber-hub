//! Taskmaster-3 (TicketTalk, `TM-3-2020/data/data_*.json`; rețeta `biblioteca/retete/dialog-en/RETETA-TM3.md`, sursa
//! W3), după regulile M1–M10 din `biblioteca/rafturi/discutii.md` §8e, scrise înainte de program (Î41 varianta (1), mers
//! pe recomandare; regulile despre oameni ca la Taskmaster-1, Î40 „strict”). Urmează pas cu pas martorul Python
//! (`retete/dialog-en/martor/tm3_martor.py`) și trebuie să scoată exact ce scoate el, la octet. Nu schimbă nimic din
//! cuvintele oamenilor: doar resturile de marcaj și spațiile albe (M1) și alegerea dialogurilor.
//!
//! * M1 — `\r`, `\n`, `\t` rămase ca text (bara inversă și litera) → un spațiu; spațiile albe → unul; rostirile goale
//!   și rostirile care sunt doar `TRUE` (rest al formularului de strângere, mereu ultima) cad, numărate.
//! * M2 — sub două rostiri sau un singur vorbitor → afară.
//! * M3 — scenariul are în nume [`SCENARIU_DAT`] (omul a primit replicile gata scrise sau completate de program) → afară.
//! * M4 — o rostire de cel puțin 4 cuvinte se află întocmai în instrucțiuni (copiată, nu scrisă) → afară.
//! * M5 — **nume spus** (frazele [`crate::FRAZE_NUME`]); M5b — **vârsta unui om** în ani („years old”, „5-year-old”).
//! * M6 / M7 — card (13+ cifre) / telefon (7+); M8 — e-mail; M9 — adresă de stradă (ca TM4–TM7 la Taskmaster-1).
//! * M10 — dialog identic (după M1, cu vorbitorii) cu unul păstrat înainte, în ordinea id-urilor → afară.
use crate::json::{self, Val};
use crate::{bucati, cifre_lungi, cuvinte, email, mic, norm, strada, FRAZE_NUME};
use alloc::collections::BTreeSet;
use alloc::string::String;
use alloc::vec::Vec;

/// M3: cuvintele din numele scenariilor date gata (scrise mic).
pub const SCENARIU_DAT: &[&str] = &["template", "predefined", "fake kb", "static variable"];

/// M1: `re.sub(r"\\[rnt]", " ", s)` apoi `norm`.
pub fn curata(s: &str) -> String {
    let v: Vec<char> = s.chars().collect();
    let mut o = String::with_capacity(s.len());
    let mut i = 0;
    while i < v.len() {
        if v[i] == '\\' && i + 1 < v.len() && matches!(v[i + 1], 'r' | 'n' | 't') {
            o.push(' ');
            i += 2;
        } else {
            o.push(v[i]);
            i += 1;
        }
    }
    norm(&o)
}

/// `\w` din `re` (Python, șiruri): literă sau cifră Unicode, ori `_`.
fn cuv(c: char) -> bool {
    c.is_alphanumeric() || c == '_'
}

/// Litera `a` (ASCII mică) potrivită fără mărime, ca `re.I` (și `ſ` pentru `s`).
fn li(c: char, a: char) -> bool {
    c.to_ascii_lowercase() == a || (a == 's' && c == '\u{17f}')
}

/// Potrivește `w` (ASCII mic) la poziția `i`; dă poziția de după.
fn lit(v: &[char], i: usize, w: &str) -> Option<usize> {
    let mut j = i;
    for a in w.chars() {
        if j >= v.len() || !li(v[j], a) {
            return None;
        }
        j += 1;
    }
    Some(j)
}

fn sep(v: &[char], i: usize) -> Option<usize> {
    if i < v.len() && (v[i] == ' ' || v[i] == '-') {
        Some(i + 1)
    } else {
        None
    }
}

/// `\b` la poziția `i`.
fn granita(v: &[char], i: usize) -> bool {
    let a = i > 0 && cuv(v[i - 1]);
    let b = i < v.len() && cuv(v[i]);
    a != b
}

/// M5b: `re.search(r"\b(years?|yrs?)[ -]old\b|\b[0-9]{1,2}[ -]year[ -]old", t, re.I)`.
pub fn varsta(t: &str) -> bool {
    let v: Vec<char> = t.chars().collect();
    for i in 0..=v.len() {
        if !granita(&v, i) {
            continue;
        }
        // ramura 1: (years?|yrs?)[ -]old\b — încercările lui `re`, în ordine (cu și fără „s”)
        for w in ["years", "year", "yrs", "yr"] {
            if let Some(j) = lit(&v, i, w).and_then(|j| sep(&v, j)).and_then(|j| lit(&v, j, "old")) {
                if granita(&v, j) {
                    return true;
                }
            }
        }
        // ramura 2: [0-9]{1,2}[ -]year[ -]old
        let mut k = i;
        while k < v.len() && k < i + 2 && v[k].is_ascii_digit() {
            k += 1;
            if sep(&v, k).and_then(|j| lit(&v, j, "year")).and_then(|j| sep(&v, j)).and_then(|j| lit(&v, j, "old")).is_some() {
                return true;
            }
        }
    }
    false
}

#[derive(Default, Debug, PartialEq, Eq)]
pub struct Numaratori {
    pub total: usize,
    pub m: [usize; 10], // M2, M3, M4, M5, M5b, M6, M7, M8, M9, M10
    pub ramase: usize,
    pub rostiri: usize,
    pub rostiri_goale: usize,
    pub rostiri_true: usize,
    pub cuvinte: usize,
}

/// Numele regulilor, în ordinea din [`Numaratori::m`].
pub const REGULI: [&str; 10] = ["M2", "M3", "M4", "M5", "M5b", "M6", "M7", "M8", "M9", "M10"];

impl Numaratori {
    /// Rândul tipărit de martor (`json.dumps(c, separators=(",", ":"))`).
    pub fn json(&self) -> String {
        let mut o = alloc::format!("{{\"total\":{}", self.total);
        for (n, k) in REGULI.iter().zip(self.m.iter()) {
            o.push_str(&alloc::format!(",\"{}\":{}", n, k));
        }
        o.push_str(&alloc::format!(
            ",\"ramase\":{},\"rostiri\":{},\"rostiri_goale\":{},\"rostiri_true\":{},\"cuvinte\":{}}}",
            self.ramase, self.rostiri, self.rostiri_goale, self.rostiri_true, self.cuvinte
        ));
        o
    }
}

fn sir<'a>(v: &'a Val, k: &str) -> &'a str {
    v.camp(k).and_then(|x| x.sir()).unwrap_or("")
}

/// Regula care oprește dialogul (indicele din [`REGULI`]), fără M10.
fn regula(ro: &[(String, String)], instr: &str, scen: &str) -> Option<usize> {
    let vorbitori: BTreeSet<&str> = ro.iter().map(|x| x.0.as_str()).collect();
    if ro.len() < 2 || vorbitori.len() < 2 {
        return Some(0);
    }
    let sm = mic(scen);
    if SCENARIU_DAT.iter().any(|w| sm.contains(w)) {
        return Some(1);
    }
    if ro.iter().any(|(_, t)| bucati(t).len() >= 4 && instr.contains(t.as_str())) {
        return Some(2);
    }
    if ro.iter().any(|(_, t)| {
        let m = mic(t);
        FRAZE_NUME.iter().any(|f| m.contains(f))
    }) {
        return Some(3);
    }
    if ro.iter().any(|(_, t)| varsta(t)) {
        return Some(4);
    }
    let mx = ro.iter().map(|(_, t)| cifre_lungi(t)).max().unwrap_or(0);
    if mx >= 13 {
        Some(5)
    } else if mx >= 7 {
        Some(6)
    } else if ro.iter().any(|(_, t)| email(t)) {
        Some(7)
    } else if ro.iter().any(|(_, t)| strada(t)) {
        Some(8)
    } else {
        None
    }
}

/// Trece prin toate fișierele `data_*.json` (fiecare o listă de dialoguri), în ordinea dată, apoi în ordinea
/// id-urilor. `scrie` primește fiecare rând de ieșire (JSON, fără `\n`); `oprite` primește (id, regula).
pub fn proceseaza(
    fisiere: &[&str],
    mut scrie: impl FnMut(&str),
    oprite: &mut Vec<(String, &'static str)>,
) -> Result<Numaratori, &'static str> {
    let mut ii: Vec<(String, usize, usize, usize)> = Vec::new();
    for (n, data) in fisiere.iter().enumerate() {
        for (s, f) in json::elemente(data)? {
            let v = json::citeste(&data[s..f])?;
            ii.push((String::from(sir(&v, "conversation_id")), n, s, f));
        }
    }
    ii.sort_by(|a, b| a.0.cmp(&b.0)); // stabil, ca `sorted` din Python
    let mut c = Numaratori::default();
    let mut vazut: BTreeSet<String> = BTreeSet::new();
    for (k, n, s, f) in ii {
        c.total += 1;
        let data = fisiere[n];
        let v = json::citeste(&data[s..f])?;
        let mut ro: Vec<(String, String)> = Vec::new();
        if let Some(Val::Lista(l)) = v.camp("utterances") {
            for u in l {
                let t = curata(sir(u, "text"));
                if t.is_empty() {
                    c.rostiri_goale += 1;
                    continue;
                }
                if t == "TRUE" {
                    c.rostiri_true += 1;
                    continue;
                }
                ro.push((String::from(sir(u, "speaker")), t));
            }
        }
        let instr = norm(sir(&v, "instructions"));
        let scen = sir(&v, "scenario");
        let mut r = regula(&ro, &instr, scen);
        if r.is_none() {
            let mut cheie = String::new();
            for (i, (sp, t)) in ro.iter().enumerate() {
                if i > 0 {
                    cheie.push('\n');
                }
                cheie.push_str(sp);
                cheie.push('\t');
                cheie.push_str(t);
            }
            if vazut.contains(&cheie) {
                r = Some(9);
            } else {
                vazut.insert(cheie);
            }
        }
        if let Some(r) = r {
            c.m[r] += 1;
            oprite.push((k, REGULI[r]));
            continue;
        }
        c.ramase += 1;
        c.rostiri += ro.len();
        c.cuvinte += ro.iter().map(|(_, t)| cuvinte(t)).sum::<usize>();
        let mut o = alloc::format!(
            "{{\"id\":{},\"sursa\":\"Taskmaster-3 (TicketTalk)\",\"licenta\":\"CC BY 4.0\",\"scenariu\":{},\"rostiri\":[",
            json::sir_json(&k),
            json::sir_json(scen)
        );
        for (i, (sp, t)) in ro.iter().enumerate() {
            if i > 0 {
                o.push(',');
            }
            o.push_str(if sp == "user" { "{\"cine\":\"U\",\"text\":" } else { "{\"cine\":\"S\",\"text\":" });
            o.push_str(&json::sir_json(t));
            o.push('}');
        }
        o.push_str("]}");
        scrie(&o);
    }
    Ok(c)
}
