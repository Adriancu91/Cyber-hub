//! `latex_text`: cititorul LaTeX → text al bibliotecii (pasul B6, 24 dec 2026).
//!
//! Scoate textul scris de autor din fișierele LaTeX ale manualelor libere (de ex. ModEL și „Lessons In Industrial
//! Instrumentation”, Tony Kuphaldt, CC BY 4.0; „Light and Matter”, Benjamin Crowell, CC BY-SA), după regulile scrise
//! în `biblioteca/rafturi/manuale.md` §4, aceleași la fiecare rulare:
//! - **R0** `\input` / `\include` nu se desfac (fișierele comune: licența, filozofia predării, uneltele) — se numără;
//! - **R1** capitolele din [`CAPITOLE_AFARA`] ies întregi (citate din lucrările altora, istoricul versiunilor, liste);
//! - **R2** un paragraf care apare întocmai în `prag` sau mai multe module iese (șabloane) — [`aplica_r2`];
//! - **R3** un paragraf cu `???` (loc neterminat) iese; un modul cu prea puține cuvinte iese întreg (în program);
//! - **R4** formulele (`$…$`, `$$…$$`) rămân în LaTeX, neschimbate; tabelele, desenele, figurile, codul și pagina de titlu
//!   ies, cu numărătoarea.
//! - **R1b** secțiunile din [`sectiune_afara`] ies întregi; **R6** listele de locuri goale ([`lista_goala`]) ies;
//! - **R5** un paragraf terminat în `:` urmat direct de un desen scos iese (trimite la ceva ce nu mai e);
//! - **R4c** (opțional) mediile de formulă date (`displaymath` …) rămân întregi, în LaTeX;
//! - **R9** (opțional) după o listă, textul care urmează începe paragraf nou;
//! - **R8** (opțional) macrourile proprii ale cărții, după un tabel ([`macrouri`]); mediile ei în plus ies ca la R4;
//! - **R4b** codul din `\texttt` / `\verb` rămâne literă cu literă; **R7** paragraful-șablon „Important concepts related to …” iese;
//! - **R10** (opțional, `--gutenberg`, 25 dec 2026): cărțile vechi transcrise de voluntari în LaTeX — doar textul dintre
//!   rândurile `*** START OF …` și `*** END OF …` (după scoaterea comentariilor; antetul, licența site-ului și jurnalul
//!   compilării ies), rândurile de pagină ale corectorilor (`---File: 005.png---`) ies, iar un paragraf cu
//!   transliterare grecească (`\textgreek{…}`) iese întreg, ca G7e la `gutenberg_text` — [`taie_gutenberg`]; formula
//!   mare `\[ … \]` devine `$$ … $$` ([`formula_mare_dolari`]), ca s-o păstreze R4; paragraful-notă al voluntarilor iese
//!   ([`nota_voluntari`]). Tot din 25 dec: `\chapter[scurt]{lung}` își ia titlul bun, iar cuprinsul și indicele ies (R1).
//! Nimic nu se rescrie: textul autorului trece doar prin scoaterea marcajului (comenzi, acolade, spații).
//! Scris de noi, după regulile publice ale limbajului TeX (comentariile cu `%`, grupurile cu acolade, mediile
//! `\begin…\end`); fără cod luat de altundeva.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

pub mod macrouri;

/// R1: capitolele care ies întregi (comparate fără majuscule).
pub const CAPITOLE_AFARA: &[&str] = &[
    "historical references", "version history", "references", "tools used", "animations",
    "creative commons license", "instructional philosophy", "problem-solving strategies",
    // 25 dec 2026 (cărțile vechi): cuprinsul și indicele
    "contents", "contents.", "table of contents", "index", "index.", "advertisements",
];

/// R1: secțiunile care ies întregi (până la secțiunea sau capitolul următor): sfaturile pentru profesori (liste de
/// obiective, aceleași în toate modulele) și secțiunile-șablon nescrise încă (titlu cu `???` sau „(first …)”).
pub fn sectiune_afara(titlu: &str) -> bool {
    let m = titlu.to_lowercase();
    let m = m.trim();
    m == "recommendations for instructors" || m.contains("???") || m.contains("(first ") || m.ends_with(':')
}

/// R6: o listă de locuri goale de completat (cel puțin jumătate din rânduri se termină în `=` sau `:`, toate sunt
/// elemente de listă) — fără răspunsuri nu e text.
pub fn lista_goala(p: &str) -> bool {
    let r: alloc::vec::Vec<&str> = p.lines().collect();
    if r.is_empty() || !r.iter().all(|l| l.starts_with("- ")) { return false; }
    let goale = r.iter().filter(|l| { let l = l.trim_end(); l.ends_with('=') || l.ends_with(':') }).count();
    goale * 2 >= r.len()
}

/// R4: mediile care ies întregi (și R1c: citatele `quote` / `quotation` — sunt vorbele altor autori, nu sub licența cărții).
pub const MEDII_AFARA: &[&str] = &[
    "titlepage", "figure", "figure*", "table", "table*", "tabular", "tabular*", "verbatim", "lstlisting",
    "picture", "tikzpicture", "thebibliography", "code", "quote", "quotation",
];

/// Comenzile al căror argument (între acolade) iese împreună cu ele.
const ARG_AFARA: &[&str] = &[
    "label", "ref", "pageref", "cite", "includegraphics", "input", "include", "index", "vspace", "hspace",
    "pagenumbering", "setcounter", "addtocounter", "bibliography", "bibliographystyle", "documentclass",
    "usepackage", "hyperref", "newcommand", "renewcommand", "pagestyle", "thispagestyle",
];

/// Comenzile urmate de o lungime (`\vskip 10pt`), care ies cu lungime cu tot.
const CU_LUNGIME: &[&str] = &["vskip", "hskip", "kern", "parskip", "parindent"];

#[derive(Default, Clone, Debug, PartialEq)]
pub struct Numaratori {
    /// R0: câte `\input` / `\include` n-au fost desfăcute.
    pub intrari_r0: u32,
    /// R1: câte capitole au ieșit.
    pub capitole_r1: u32,
    /// R3: câte paragrafe cu `???` au ieșit.
    pub paragrafe_r3: u32,
    /// R4: câte medii (tabele, figuri, cod, pagina de titlu) și câte desene în `$$…$$` au ieșit.
    pub medii_r4: u32,
    /// R4: câte formule au rămas.
    pub formule: u32,
    /// R1: câte secțiuni au ieșit.
    pub sectiuni_r1: u32,
    /// R6: câte liste de locuri goale au ieșit.
    pub paragrafe_r6: u32,
    /// R5: câte paragrafe care trimiteau la un desen scos (terminate în `:`) au ieșit.
    pub paragrafe_r5: u32,
    /// R7: câte paragrafe-șablon „Important concepts related to …” au ieșit.
    pub paragrafe_r7: u32,
    /// R8: câte macrouri ale cărții au fost desfăcute, câte exemple numerotate, câte trimiteri la ele rezolvate.
    pub macrouri_r8: u32,
    pub exemple_r8: u32,
    pub trimiteri_r8: u32,
    /// R10: câți octeți au ieșit la tăierea dintre semne, câte rânduri de pagină, câte paragrafe cu greacă.
    pub octeti_r10: u32,
    pub pagini_r10: u32,
    pub greaca_r10: u32,
    pub voluntari_r10: u32,
    pub conditii_r10: u32,
    /// R4d: câte desene plutitoare din mijlocul unui paragraf au ieșit fără să-l rupă.
    pub plutitoare_r4d: u32,
    /// R4e: câte tabele de text din formule mari au ieșit.
    pub tabele_r4e: u32,
    /// R10: câte paragrafe care trimiteau la un desen au ieșit.
    pub desen_r10: u32,
}

/// Ce se schimbă pentru o carte anume: macrourile ei (R8) și mediile ei care ies întregi, ca desenele (R4).
#[derive(Default, Clone, Debug)]
pub struct Optiuni {
    pub macrouri: Vec<macrouri::Macro>,
    pub medii_afara: Vec<String>,
    /// **R4c** (opțional): mediile de formulă (`displaymath`, `equation` …) rămân întregi, în LaTeX, ca `$$…$$`
    pub medii_formula: Vec<String>,
    /// mediile-listă ale cărții, în plus față de [`LISTE`] (pentru R9)
    pub liste: Vec<String>,
    /// **R9** (opțional): după sfârșitul unei liste, textul care urmează începe un paragraf nou (altfel s-ar lipi de
    /// ultimul element al listei).
    pub paragraf_dupa_lista: bool,
    /// **R10** (opțional): cartea e o transcriere a voluntarilor (semnele `*** START OF` / `*** END OF`).
    pub gutenberg: bool,
}

/// Mediile-listă (pentru R9); cele ale unei cărți anume se dau în plus, prin `liste`.
pub const LISTE: &[&str] = &["itemize", "enumerate", "description"];

#[derive(Clone, Debug, PartialEq)]
pub struct Capitol {
    pub titlu: String,
    pub paragrafe: Vec<String>,
}

#[derive(Clone, Debug, PartialEq)]
pub struct Modul {
    pub capitole: Vec<Capitol>,
    pub numar: Numaratori,
}

impl Modul {
    pub fn cuvinte(&self) -> usize {
        self.capitole.iter().flat_map(|c| c.paragrafe.iter()).map(|p| numara_cuvinte(p)).sum()
    }
    /// Textul modulului: capitolele în ordine, titlul pe rândul lui, paragrafele despărțite de un rând gol.
    pub fn text(&self) -> String {
        let mut s = String::new();
        for c in &self.capitole {
            if c.paragrafe.is_empty() { continue; }
            if !s.is_empty() { s.push_str("\n\n"); }
            s.push_str(&c.titlu);
            for p in &c.paragrafe { s.push_str("\n\n"); s.push_str(p); }
        }
        s
    }
}

/// Un cuvânt = o bucată fără spații care are măcar o literă.
pub fn numara_cuvinte(s: &str) -> usize {
    s.split_whitespace().filter(|w| w.chars().any(|c| c.is_alphabetic())).count()
}

/// Comentariile TeX: de la `%` neescapat până la capăt de rând, cu tot cu sfârșitul de rând și spațiile de la începutul
/// rândului următor (așa le citește TeX: un rând doar cu comentariu nu face paragraf nou).
pub fn fara_comentarii(s: &str) -> String {
    let b: Vec<char> = s.chars().collect();
    let mut o = String::new();
    let mut i = 0;
    while i < b.len() {
        let c = b[i];
        if c == '%' {
            let mut k = 0; let mut j = i;
            while j > 0 && b[j - 1] == '\\' { k += 1; j -= 1; }
            if k % 2 == 0 {
                while i < b.len() && b[i] != '\n' { i += 1; }
                i += 1;
                while i < b.len() && (b[i] == ' ' || b[i] == '\t') { i += 1; }
                continue;
            }
        }
        o.push(c);
        i += 1;
    }
    o
}

fn e_litera(c: char) -> bool { c.is_ascii_alphabetic() }

struct Cititor { b: Vec<char>, i: usize }

impl Cititor {
    fn nume_comanda(&mut self) -> String {
        // self.b[self.i] == '\\'
        self.i += 1;
        let mut n = String::new();
        if self.i < self.b.len() && e_litera(self.b[self.i]) {
            while self.i < self.b.len() && e_litera(self.b[self.i]) { n.push(self.b[self.i]); self.i += 1; }
            if self.i < self.b.len() && self.b[self.i] == '*' { n.push('*'); self.i += 1; }
        } else if self.i < self.b.len() {
            n.push(self.b[self.i]); self.i += 1;
        }
        n
    }
    /// După `\begin{…}` / `\end{…}` păstrate: spațiile și un capăt de rând ies, ca rândul comenzii să nu lase în urmă
    /// un rând gol (care ar rupe paragraful, deși în TeX nu-l rupe).
    fn sari_rand_gol(&mut self) {
        self.sari_spatii();
        if self.i < self.b.len() && self.b[self.i] == '\n' { self.i += 1; }
    }
    fn sari_spatii(&mut self) { while self.i < self.b.len() && (self.b[self.i] == ' ' || self.b[self.i] == '\t') { self.i += 1; } }
    /// Un grup `{…}` (cu acoladele lui în interior); întoarce conținutul fără acoladele de margine.
    fn grup(&mut self) -> Option<String> {
        let mut j = self.i;
        while j < self.b.len() && (self.b[j] == ' ' || self.b[j] == '\t' || self.b[j] == '\n') { j += 1; }
        if j >= self.b.len() || self.b[j] != '{' { return None; }
        let mut adanc = 0usize; let mut k = j; let mut s = String::new();
        while k < self.b.len() {
            let c = self.b[k];
            if c == '\\' && k + 1 < self.b.len() { if adanc > 0 { s.push(c); s.push(self.b[k + 1]); } k += 2; continue; }
            if c == '{' { adanc += 1; if adanc > 1 { s.push(c); } }
            else if c == '}' { adanc -= 1; if adanc == 0 { self.i = k + 1; return Some(s); } s.push(c); }
            else { s.push(c); }
            k += 1;
        }
        None
    }
    fn optional(&mut self) -> Option<String> {
        if self.i < self.b.len() && self.b[self.i] == '[' {
            let mut k = self.i + 1; let mut s = String::new();
            while k < self.b.len() && self.b[k] != ']' { s.push(self.b[k]); k += 1; }
            if k < self.b.len() { self.i = k + 1; return Some(s); }
        }
        None
    }
    fn sari_lungime(&mut self) {
        self.sari_spatii();
        let st = self.i;
        while self.i < self.b.len() && (self.b[self.i].is_ascii_digit() || self.b[self.i] == '.' || self.b[self.i] == '-') { self.i += 1; }
        if self.i > st {
            for u in ["pt", "in", "cm", "mm", "em", "ex", "bp", "pc"] {
                let uc: Vec<char> = u.chars().collect();
                if self.i + 1 < self.b.len() && self.b[self.i] == uc[0] && self.b[self.i + 1] == uc[1] { self.i += 2; break; }
            }
        }
    }
    /// Sare peste mediul `nume` până la `\end{nume}` care îl închide (cu medii de același nume înăuntru).
    fn sari_mediu(&mut self, nume: &str) {
        let inceput: Vec<char> = alloc::format!("\\begin{{{}}}", nume).chars().collect();
        let sfarsit: Vec<char> = alloc::format!("\\end{{{}}}", nume).chars().collect();
        let mut adanc = 1usize;
        while self.i < self.b.len() {
            if self.b[self.i..].starts_with(&inceput) { adanc += 1; self.i += inceput.len(); continue; }
            if self.b[self.i..].starts_with(&sfarsit) { adanc -= 1; self.i += sfarsit.len(); if adanc == 0 { return; } continue; }
            self.i += 1;
        }
    }
}

/// R4d: mediile „plutitoare” (TeX le așază unde are loc, nu unde sunt scrise).
const PLUTITOARE: &[&str] = &["figure", "figure*", "table", "table*", "wrapfigure"];

/// R4d: mediul plutitor `m` (al cărui `\begin{m}` tocmai a fost citit) e în mijlocul unui paragraf: textul de dinainte nu
/// se termină cu rând gol, iar după `\end{m}` nu urmează rând gol.
fn plutitoare_in_paragraf(o: &str, r: &Cititor, m: &str) -> bool {
    let inainte = o.trim_end_matches(|c| c == ' ' || c == '\t');
    if inainte.is_empty() || inainte.ends_with("\n\n") { return false; }
    let mut c = Cititor { b: r.b.clone(), i: r.i };
    c.sari_mediu(m);
    let dupa: String = c.b[c.i..c.b.len().min(c.i + 200)].iter().collect();
    let dupa = dupa.trim_start_matches(|c| c == ' ' || c == '\t');
    let dupa = dupa.strip_prefix('\n').unwrap_or(dupa);
    let dupa = dupa.trim_start_matches(|c| c == ' ' || c == '\t');
    !(dupa.is_empty() || dupa.starts_with('\n'))
}

const MARCA_CAPITOL: char = '\u{1}';
const MARCA_SFARSIT: char = '\u{2}';
const MARCA_DESEN: char = '\u{3}';
const MARCA_SECT: char = '\u{6}';
const MARCA_NOTA: char = '\u{4}';
const MARCA_NOTA_SF: char = '\u{5}';
const MARCA_GREACA: char = '\u{7}';

/// R10: din textul fără comentarii rămâne doar ce e între rândul cu `*** START OF` și rândul cu `*** END OF` (fără ele);
/// dacă un semn lipsește, tăierea nu se face la capătul acela. Rândurile cu `---File: ` (semnul de pagină al
/// corectorilor, de ex. `\PGx---File: 001.png---`) ies întregi.
pub fn taie_gutenberg(t: &str, n: &mut Numaratori) -> String {
    let mut a = 0;
    if let Some(k) = t.find("*** START OF") { a = t[k..].find('\n').map(|e| k + e + 1).unwrap_or(t.len()); }
    let mut b = t.len();
    if let Some(k) = t[a..].find("*** END OF") { b = t[..a + k].rfind('\n').map(|e| e + 1).unwrap_or(a).max(a); }
    n.octeti_r10 += (t.len() - (b - a)) as u32;
    let mut o = String::new();
    for r in t[a..b].split_inclusive('\n') {
        if r.contains("---File: ") { n.pagini_r10 += 1; continue; }
        o.push_str(r);
    }
    let o = conditii(&o, &valori_newif(&t[..a]), n);
    formula_mare_dolari(&o)
}

/// R10: valorile condițiilor proprii ale cărții, din antet: `\newif\ifPaper` urmat de `\Papertrue` / `\Paperfalse`
/// (ultima scrisă câștigă, ca în TeX).
pub fn valori_newif(antet: &str) -> Vec<(String, bool)> {
    let mut v: Vec<(String, bool)> = Vec::new();
    let mut rest = antet;
    while let Some(k) = rest.find("\\newif\\if") {
        let dupa = &rest[k + 9..];
        let nume: String = dupa.chars().take_while(|c| c.is_ascii_alphabetic() || *c == '@').collect();
        if !nume.is_empty() && !v.iter().any(|x| x.0 == nume) { v.push((nume, false)); }
        rest = dupa;
    }
    for (nume, val) in v.iter_mut() {
        for (sem, b) in [("true", true), ("false", false)] {
            let cauta = alloc::format!("\\{}{}", nume, sem);
            let mut r = antet;
            while let Some(k) = r.find(&cauta) {
                let dupa = &r[k + cauta.len()..];
                if !dupa.starts_with(|c: char| c.is_ascii_alphabetic()) { *val = b; }
                r = dupa;
            }
        }
    }
    v
}

/// Comenzile care încep cu `\if` dar nu se închid cu `\fi` (din pachetele LaTeX).
const IF_FARA_FI: &[&str] = &["ifthenelse", "iftoggle", "ifbool", "ifdefstring", "ifstrequal", "ifcsdef", "ifdef", "ifundef"];

/// R10: `\ifPaper A\else B\fi` al unei condiții din [`valori_newif`] → ramura bună (A dacă e adevărată, altfel B);
/// celelalte `\if…` (ale lui TeX) rămân cum sunt, dar se numără ca să se găsească `\fi`-ul potrivit.
pub fn conditii(t: &str, val: &[(String, bool)], n: &mut Numaratori) -> String {
    if val.is_empty() { return String::from(t); }
    let b: Vec<char> = t.chars().collect();
    let mut o = String::with_capacity(t.len());
    // stiva: Some((ramura activă acum)) pentru condițiile cunoscute, None pentru celelalte
    let mut stiva: Vec<Option<bool>> = Vec::new();
    let activ = |s: &Vec<Option<bool>>| s.iter().all(|x| x.unwrap_or(true));
    let mut i = 0;
    while i < b.len() {
        if b[i] == '\\' && i + 1 < b.len() && (b[i + 1].is_ascii_alphabetic() || b[i + 1] == '@') {
            let mut j = i + 1;
            while j < b.len() && (b[j].is_ascii_alphabetic() || b[j] == '@') { j += 1; }
            let nume: String = b[i + 1..j].iter().collect();
            let cunoscut = nume.strip_prefix("if").and_then(|x| val.iter().find(|v| v.0 == x)).map(|v| v.1);
            if let Some(v) = cunoscut {
                stiva.push(Some(v)); n.conditii_r10 += 1;
                i = j; while i < b.len() && (b[i] == ' ' || b[i] == '\t') { i += 1; }
                continue;
            }
            if nume.starts_with("if") && !IF_FARA_FI.contains(&nume.as_str()) { stiva.push(None); }
            else if nume == "else" {
                if let Some(Some(v)) = stiva.last().copied() {
                    *stiva.last_mut().unwrap() = Some(!v);
                    i = j; while i < b.len() && (b[i] == ' ' || b[i] == '\t') { i += 1; }
                    continue;
                }
            } else if nume == "fi" {
                if let Some(Some(_)) = stiva.last().copied() { stiva.pop(); i = j; continue; }
                stiva.pop();
            }
            if activ(&stiva) { o.extend(b[i..j].iter()); }
            i = j;
            continue;
        }
        if activ(&stiva) { o.push(b[i]); }
        i += 1;
    }
    o
}

/// R10: o notă scrisă de voluntarii care au transcris cartea (nu de autor) iese: o pomenesc pe ei sau transcrierea.
pub fn nota_voluntari(p: &str) -> bool {
    let m = p.to_lowercase();
    m.contains("distributed proofreaders") || m.contains("transcriber") || m.contains("project gutenberg")
}

/// R10: text grecesc scris cu literele grecești ale formulelor (`\acute{\omega}\varsigma …`): sigma de la sfârșit de
/// cuvânt (`\varsigma`) sau accentele puse pe litere grecești nu apar în formulele cărților noastre, doar în citatele grecești.
pub fn greaca_in_formula(p: &str) -> bool {
    p.contains("\\varsigma") || p.contains("\\acute{\\") || p.contains("\\grave{\\") || p.contains("\\tilde{\\")
}

/// R10: paragraful care trimite la un desen scos (`the diagram`, `in the annexed diagram`, „Diagram” cu literă mare)
/// iese — regula G13 / G13b de la `gutenberg_text`, dar **doar cu „diagram(s)”**: la Boole „in illustration of” și „the
/// drawing of balls” (tragerea bilelor din urnă) nu sunt desene, iar cuvintele acelea ar fi scos 10 paragrafe bune.
pub fn trimite_la_desen(p: &str) -> bool {
    const DESEN: &[&str] = &["diagram", "diagrams"];
    const ARATA: &[&str] = &["the", "this", "these", "our", "accompanying", "annexed", "above", "below", "following", "former", "preceding", "next", "in", "see"];
    let w: Vec<String> = p.split(|c: char| !c.is_alphabetic()).filter(|x| !x.is_empty()).map(|x| x.to_lowercase()).collect();
    for i in 1..w.len() {
        if DESEN.contains(&w[i].as_str()) && ARATA.contains(&w[i - 1].as_str()) { return true; }
    }
    p.split(|c: char| !c.is_alphabetic()).any(|x| x == "Diagram" || x == "Diagrams")
}

/// R10: formula mare `\[ … \]` se scrie `$$ … $$` (același înțeles în LaTeX), ca s-o păstreze regula R4; `\\[2pt]`
/// (rând nou cu spațiu) rămâne cum e.
pub fn formula_mare_dolari(t: &str) -> String {
    let b: Vec<char> = t.chars().collect();
    let mut o = String::with_capacity(t.len());
    let mut i = 0;
    while i < b.len() {
        if b[i] == '\\' && i + 1 < b.len() {
            if b[i + 1] == '\\' { o.push('\\'); o.push('\\'); i += 2; continue; }
            if b[i + 1] == '[' || b[i + 1] == ']' { o.push_str("$$"); i += 2; continue; }
        }
        o.push(b[i]);
        i += 1;
    }
    o
}

/// Trece textul (fără comentarii) prin regulile R0, R4 și scoaterea marcajului; capitolele rămân ca mărci.
fn desface(s: &str, n: &mut Numaratori, extra: &[String], liste: Option<&[String]>, formula: &[String], g: bool) -> String {
    let mut r = Cititor { b: s.chars().collect(), i: 0 };
    let mut o = String::new();
    while r.i < r.b.len() {
        let c = r.b[r.i];
        match c {
            '\\' => {
                let nume = r.nume_comanda();
                match nume.as_str() {
                    "begin" => {
                        let m = r.grup().unwrap_or_default();
                        if formula.iter().any(|x| x == &m) {
                            // R4c: mediul de formulă rămâne întreg, cum l-a scris autorul
                            let st = r.i;
                            r.sari_mediu(&m);
                            let corp: String = r.b[st..r.i].iter().collect();
                            o.push_str("\\begin{"); o.push_str(&m); o.push('}'); o.push_str(&corp);
                            n.formule += 1;
                        } else if g && PLUTITOARE.contains(&m.as_str()) && plutitoare_in_paragraf(&o, &r, &m) {
                            // R4d (doar cu R10; 25 dec 2026): un desen „plutitor” pus în mijlocul unui paragraf (fără rând gol nici înainte,
                            // nici după) iese fără să rupă paragraful — în TeX nici nu-l rupe
                            r.sari_mediu(&m); n.medii_r4 += 1; n.plutitoare_r4d += 1; o.push(' ');
                        } else if MEDII_AFARA.contains(&m.as_str()) || extra.iter().any(|x| x == &m) { r.sari_mediu(&m); n.medii_r4 += 1; o.push_str("\n\n"); o.push(MARCA_DESEN); o.push_str("\n\n"); }
                        else { r.sari_rand_gol(); }
                    }
                    "end" => {
                        let m = r.grup().unwrap_or_default();
                        r.sari_rand_gol();
                        if let Some(l) = liste {
                            if LISTE.contains(&m.as_str()) || l.iter().any(|x| x == &m) { o.push_str("\n\n"); }
                        }
                    }
                    "chapter" | "chapter*" => {
                        // `\chapter[scurt]{lung}`: titlul e cel lung; dacă e gol, cel scurt (25 dec 2026)
                        let scurt = { r.sari_spatii(); r.optional() };
                        let t = r.grup().unwrap_or_default();
                        let t = if simplu(&t).is_empty() { scurt.unwrap_or_default() } else { t };
                        o.push(MARCA_CAPITOL); o.push_str(&simplu(&t)); o.push(MARCA_SFARSIT);
                    }
                    "section" | "section*" | "subsection" | "subsection*" | "subsubsection" | "subsubsection*" | "paragraph" => {
                        // `\section[cuprins][antet]{titlu}`: argumentele opționale ies (25 dec 2026)
                        let scurt = { r.sari_spatii(); r.optional() };
                        if scurt.is_some() { r.sari_spatii(); let _ = r.optional(); }
                        let t = r.grup().unwrap_or_default();
                        let t = if simplu(&t).is_empty() { scurt.unwrap_or_default() } else { t };
                        o.push_str("\n\n"); o.push(MARCA_SECT); o.push_str(&simplu(&t)); o.push_str("\n\n");
                    }
                    "footnote" => {
                        // 25 dec 2026: nota trece prin aceleași reguli ca textul (formulele mari păstrate, mediile scoase)
                        let t = r.grup().unwrap_or_default();
                        let d = desface(&t, n, extra, None, formula, g);
                        let d: String = d.chars().filter(|&c| c != MARCA_DESEN).collect();
                        let v: Vec<&str> = d.split_whitespace().collect();
                        o.push(MARCA_NOTA); o.push_str(&v.join(" ")); o.push(MARCA_NOTA_SF);
                    }
                    "input" | "include" => { let _ = r.grup(); n.intrari_r0 += 1; }
                    // R10: transliterarea grecească — paragraful ei iese întreg (în `filtreaza_r3`)
                    "textgreek" => { let _ = r.grup(); o.push(MARCA_GREACA); }
                    // R4b: codul din `\texttt{…}` / `\verb|…|` rămâne cum l-a scris autorul (fără `--` → `–`, fără ghilimele TeX).
                    "texttt" => { if let Some(t) = r.grup() { o.push_str(&cod_literal(&t)); } }
                    "verb" => {
                        if r.i < r.b.len() {
                            let d = r.b[r.i]; r.i += 1;
                            while r.i < r.b.len() && r.b[r.i] != d { o.push(r.b[r.i]); r.i += 1; }
                            r.i += 1;
                        }
                    }
                    "item" => {
                        while o.ends_with(|c: char| c == ' ' || c == '\t') { o.pop(); }
                        if o.ends_with('\n') && !o.ends_with("\n\n") { o.pop(); }
                        o.push_str("\n- "); if let Some(t) = r.optional() { o.push_str(&simplu(&t)); o.push(' '); } }
                    // `\\[2pt]`: rândul nou, iar spațiul cerut în plus iese (25 dec 2026)
                    "\\" => { o.push('\n'); let _ = r.optional(); }
                    "&" | "%" | "$" | "#" | "_" | "{" | "}" => o.push_str(&nume),
                    "ldots" | "dots" => o.push('…'),
                    // literele legate și accentele scrise cu comenzi (25 dec 2026; până atunci litera se pierdea)
                    "ae" | "AE" | "oe" | "OE" | "ss" => {
                        o.push(match nume.as_str() { "ae" => 'æ', "AE" => 'Æ', "oe" => 'œ', "OE" => 'Œ', _ => 'ß' });
                        r.sari_spatii();
                    }
                    "`" | "'" | "^" | "\"" | "~" => {
                        let l = if r.i < r.b.len() && r.b[r.i] == '{' { r.grup().unwrap_or_default() }
                            else if r.i < r.b.len() { let c = r.b[r.i]; r.i += 1; String::from(c) } else { String::new() };
                        o.push_str(&accent(nume.chars().next().unwrap_or(' '), &l));
                    }
                    "copyright" => o.push('©'),
                    " " => o.push(' '),
                    "par" => o.push_str("\n\n"),
                    x if CU_LUNGIME.contains(&x) => r.sari_lungime(),
                    x if ARG_AFARA.contains(&x) => {
                        let _ = r.optional(); let _ = r.grup();
                        // `\setcounter{equation}{0}`: două argumente (25 dec 2026)
                        if x == "setcounter" || x == "addtocounter" { let _ = r.grup(); }
                    }
                    _ => { r.sari_spatii(); let _ = r.optional(); }
                }
            }
            '$' => {
                let dublu = r.i + 1 < r.b.len() && r.b[r.i + 1] == '$';
                let st = r.i;
                r.i += if dublu { 2 } else { 1 };
                loop {
                    if r.i >= r.b.len() { break; }
                    if r.b[r.i] == '\\' { r.i += 2; continue; }
                    if r.b[r.i] == '$' {
                        if dublu { if r.i + 1 < r.b.len() && r.b[r.i + 1] == '$' { r.i += 2; break; } }
                        else { r.i += 1; break; }
                    }
                    r.i += 1;
                }
                let f: String = r.b[st..r.i.min(r.b.len())].iter().collect();
                if f.contains("\\includegraphics") { n.medii_r4 += 1; o.push_str("\n\n"); o.push(MARCA_DESEN); o.push_str("\n\n"); }
                // R4e (doar cu R10; 25 dec 2026): un tabel de text așezat într-o formulă mare (`$$\vbox{\begin{tabular}…}$$`,
                // sau cu `\def` înăuntru, ca să-și schimbe așezarea) e tabel, nu formulă: iese ca la R4
                else if g && dublu && (f.contains("\\begin{tabular}") || f.contains("\\def")) { n.medii_r4 += 1; n.tabele_r4e += 1; o.push_str("\n\n"); o.push(MARCA_DESEN); o.push_str("\n\n"); }
                else { n.formule += 1; o.push_str(&f); }
            }
            '{' | '}' => { r.i += 1; }
            '~' => { o.push(' '); r.i += 1; }
            '`' if r.i + 1 < r.b.len() && r.b[r.i + 1] == '`' => { o.push('“'); r.i += 2; }
            '\'' if r.i + 1 < r.b.len() && r.b[r.i + 1] == '\'' => { o.push('”'); r.i += 2; }
            '-' if r.b[r.i..].starts_with(&['-', '-', '-']) => { o.push('—'); r.i += 3; }
            '-' if r.b[r.i..].starts_with(&['-', '-']) => { o.push('–'); r.i += 2; }
            _ => { o.push(c); r.i += 1; }
        }
    }
    o
}

/// Litera cu accentul scris cu o comandă TeX (`\`{a}` → „à”): formele gata făcute pentru literele obișnuite, altfel
/// litera urmată de semnul de accent (Unicode, „combining”).
pub fn accent(a: char, l: &str) -> String {
    const T: &[(char, &str, &str)] = &[
        ('`', "aeiouAEIOU", "àèìòùÀÈÌÒÙ"), ('\'', "aeiouyAEIOUY", "áéíóúýÁÉÍÓÚÝ"), ('^', "aeiouAEIOU", "âêîôûÂÊÎÔÛ"),
        ('"', "aeiouyAEIOU", "äëïöüÿÄËÏÖÜ"), ('~', "anoANO", "ãñõÃÑÕ"),
    ];
    let l = l.trim();
    let l = if l == "\\i" { "i" } else { l };
    let mut c = l.chars();
    let (Some(x), None) = (c.next(), c.next()) else { return String::from(l) };
    let x = if x == 'ı' { 'i' } else { x };
    for (s, din, in_) in T {
        if *s == a {
            if let Some(k) = din.chars().position(|y| y == x) { return in_.chars().nth(k).map(String::from).unwrap_or_default(); }
        }
    }
    let semn = match a { '`' => '\u{300}', '\'' => '\u{301}', '^' => '\u{302}', '~' => '\u{303}', _ => '\u{308}' };
    let mut o = String::from(x); o.push(semn); o
}

/// R4b: textul unui `\texttt{…}`: doar caracterele scăpate (`\_`, `\%`, `\&`, `\#`, `\$`, `\{`, `\}`) se desfac;
/// cratimele și restul rămân literă cu literă.
fn cod_literal(t: &str) -> String {
    let mut o = String::new();
    let mut it = t.chars().peekable();
    while let Some(c) = it.next() {
        if c == '\\' {
            match it.peek() {
                Some(&x) if "_%&#${}".contains(x) => { o.push(x); it.next(); }
                _ => o.push(c),
            }
        } else { o.push(c); }
    }
    o
}

/// Un titlu sau un argument scurt: marcajul scos, spațiile strânse, fără rânduri noi.
fn simplu(t: &str) -> String {
    let mut n = Numaratori::default();
    let d = desface(t, &mut n, &[], None, &[], false);
    let v: Vec<&str> = d.split_whitespace().collect();
    v.join(" ")
}

/// Paragrafele unui capitol: despărțite de rânduri goale; rândurile unui paragraf se lipesc cu un spațiu, afară de
/// elementele de listă (`- `), care rămân pe rândul lor.
fn paragrafe(t: &str) -> Vec<String> {
    let mut v = Vec::new();
    for bloc in t.split("\n\n") {
        let mut p = String::new();
        for rand in bloc.lines() {
            let r: Vec<&str> = rand.split_whitespace().collect();
            if r.is_empty() { continue; }
            let r = r.join(" ");
            if !p.is_empty() { p.push(if r.starts_with("- ") { '\n' } else { ' ' }); }
            p.push_str(&r);
        }
        if p.trim() == "\u{3}" { v.push(String::from("\u{3}")); continue; }
        // notele de subsol: scoase din frază și puse, fiecare, ca paragraf după paragraful lor
        let mut note = Vec::new();
        let mut fara = String::new();
        let mut rest = p.as_str();
        while let Some(a) = rest.find(MARCA_NOTA) {
            fara.push_str(&rest[..a]);
            let dupa = &rest[a + MARCA_NOTA.len_utf8()..];
            let b = dupa.find(MARCA_NOTA_SF).unwrap_or(dupa.len());
            note.push(String::from(dupa[..b].trim()));
            rest = if b < dupa.len() { &dupa[b + MARCA_NOTA_SF.len_utf8()..] } else { "" };
        }
        fara.push_str(rest);
        let linii: Vec<String> = fara.lines().map(|l| { let w: Vec<&str> = l.split_whitespace().collect(); w.join(" ") })
            .filter(|l| !l.is_empty()).collect();
        let mut fara = linii.join("\n");
        if !note.is_empty() { for sem in [" .", " ,", " ;", " :"] { while let Some(k) = fara.find(sem) { fara.replace_range(k..k + 1, ""); } } }
        if numara_cuvinte(&fara) > 0 || fara.starts_with(MARCA_SECT) { v.push(fara); }
        for nt in note { if numara_cuvinte(&nt) > 0 { v.push(nt); } }
    }
    v
}

/// Citește un fișier LaTeX întreg. Textul dinaintea primului `\chapter` (antetul, cuprinsul) iese.
/// Dacă fișierul n-are niciun `\chapter`, tot textul e un singur capitol fără titlu.
pub fn scoate(latex: &str) -> Modul {
    scoate_cu(latex, &Optiuni::default())
}

/// Ca [`scoate`], cu macrourile cărții (R8) desfăcute întâi și cu mediile ei în plus scoase (R4).
pub fn scoate_cu(latex: &str, opt: &Optiuni) -> Modul {
    let mut n = Numaratori::default();
    // capetele de rând CR LF (fișierele făcute pe Windows) devin LF, ca rândul gol să despartă paragrafele (25 dec 2026)
    let latex = latex.replace("\r\n", "\n");
    let mut t = fara_comentarii(&latex);
    if opt.gutenberg { t = taie_gutenberg(&t, &mut n); }
    if !opt.macrouri.is_empty() {
        let mut nm = macrouri::NumarMacro::default();
        t = macrouri::desfa(&t, &opt.macrouri, &mut nm);
        n.macrouri_r8 = nm.desfacute;
        n.exemple_r8 = nm.exemple;
        n.trimiteri_r8 = nm.trimiteri_rezolvate;
    }
    let d = desface(&t, &mut n, &opt.medii_afara, if opt.paragraf_dupa_lista { Some(&opt.liste) } else { None }, &opt.medii_formula, opt.gutenberg);
    let mut capitole = Vec::new();
    let are_capitole = d.contains(MARCA_CAPITOL);
    let mut rest = d.as_str();
    if !are_capitole {
        let p = filtreaza_r3(paragrafe(rest), &mut n, opt.gutenberg);
        capitole.push(Capitol { titlu: String::new(), paragrafe: p });
        return Modul { capitole, numar: n };
    }
    while let Some(k) = rest.find(MARCA_CAPITOL) {
        rest = &rest[k + MARCA_CAPITOL.len_utf8()..];
        let e = rest.find(MARCA_SFARSIT).unwrap_or(0);
        let titlu = String::from(&rest[..e]);
        rest = &rest[e + MARCA_SFARSIT.len_utf8()..];
        let sf = rest.find(MARCA_CAPITOL).unwrap_or(rest.len());
        let corp = &rest[..sf];
        let mic = titlu.to_lowercase();
        if CAPITOLE_AFARA.contains(&mic.trim()) { n.capitole_r1 += 1; }
        else {
            let p = filtreaza_r3(paragrafe(corp), &mut n, opt.gutenberg);
            capitole.push(Capitol { titlu, paragrafe: p });
        }
    }
    Modul { capitole, numar: n }
}

/// R3 (`???`) și R5: un paragraf care se termină în `:` și e urmat direct de un desen scos (R4) iese și el — fără desen
/// nu mai spune nimic („schema de mai jos arată:”). Mărcile de desen ies toate.
fn filtreaza_r3(v: Vec<String>, n: &mut Numaratori, g: bool) -> Vec<String> {
    let mut o: Vec<String> = Vec::new();
    let mut sar = false;
    for p in v {
        if let Some(t) = p.strip_prefix(MARCA_SECT) {
            sar = sectiune_afara(t);
            if sar { n.sectiuni_r1 += 1; } else { o.push(String::from(t.trim())); }
            continue;
        }
        if sar { continue; }
        if lista_goala(&p) { n.paragrafe_r6 += 1; continue; }
        if p == "\u{3}" {
            if o.last().map(|q| q.trim_end().ends_with(':')).unwrap_or(false) { o.pop(); n.paragrafe_r5 += 1; }
            continue;
        }
        if p.contains("???") { n.paragrafe_r3 += 1; continue; }
        if sablon_concepte(&p) { n.paragrafe_r7 += 1; continue; }
        if p.contains(MARCA_GREACA) { n.greaca_r10 += 1; continue; }
        if g && nota_voluntari(&p) { n.voluntari_r10 += 1; continue; }
        if g && greaca_in_formula(&p) { n.greaca_r10 += 1; continue; }
        if g && trimite_la_desen(&p) { n.desen_r10 += 1; continue; }
        o.push(p);
    }
    o
}

/// R7: paragraful-șablon „Important concepts related to … include …” (lista de concepte de la începutul fiecărui
/// modul, scrisă după același tipar, dar cu alte cuvinte în fiecare modul, deci R2 nu-l prinde) iese.
pub fn sablon_concepte(p: &str) -> bool {
    let m = p.trim_start();
    m.starts_with("Important concepts related to ") && m.contains(" include ")
}

/// FNV-1a pe 64 de biți, peste paragraful cu spațiile strânse (pentru R2).
pub fn amprenta(p: &str) -> u64 {
    let mut h: u64 = 0xcbf29ce484222325;
    let mut primul = true;
    for w in p.split_whitespace() {
        if !primul { h ^= b' ' as u64; h = h.wrapping_mul(0x100000001b3); }
        primul = false;
        for b in w.bytes() { h ^= b as u64; h = h.wrapping_mul(0x100000001b3); }
    }
    h
}

/// R2: scoate din toate modulele paragrafele care apar (o dată sau de mai multe ori) în `prag` sau mai multe module.
/// Întoarce câte paragrafe au ieșit.
pub fn aplica_r2(module: &mut [Modul], prag: usize) -> usize {
    let mut toate: Vec<(u64, usize)> = Vec::new(); // (amprenta, modulul)
    for (i, m) in module.iter().enumerate() {
        let mut ale: Vec<u64> = m.capitole.iter().flat_map(|c| c.paragrafe.iter()).map(|p| amprenta(p)).collect();
        ale.sort_unstable(); ale.dedup();
        for a in ale { toate.push((a, i)); }
    }
    toate.sort_unstable();
    let mut sablon: Vec<u64> = Vec::new();
    let mut k = 0;
    while k < toate.len() {
        let mut j = k; while j < toate.len() && toate[j].0 == toate[k].0 { j += 1; }
        if j - k >= prag { sablon.push(toate[k].0); }
        k = j;
    }
    let mut scoase = 0;
    for m in module.iter_mut() {
        for c in m.capitole.iter_mut() {
            let inainte = c.paragrafe.len();
            c.paragrafe.retain(|p| sablon.binary_search(&amprenta(p)).is_err());
            scoase += inainte - c.paragrafe.len();
        }
    }
    scoase
}

/// Un șir pus între ghilimele JSON (RFC 8259): `"`, `\` și caracterele de control scăpate.
pub fn json_sir(s: &str) -> String {
    let mut o = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => o.push_str("\\\""), '\\' => o.push_str("\\\\"), '\n' => o.push_str("\\n"),
            '\r' => o.push_str("\\r"), '\t' => o.push_str("\\t"),
            c if (c as u32) < 0x20 => o.push_str(&alloc::format!("\\u{:04x}", c as u32)),
            c => o.push(c),
        }
    }
    o.push('"');
    o
}
