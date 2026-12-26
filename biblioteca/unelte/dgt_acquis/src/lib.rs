//! `dgt_acquis`: actele UE în română din DGT-Acquis, pachetul „paragraph level in column-file format” (`biblioteca/rafturi/legi.md`
//! §10; Î9, Î55). Pagina sursei: un fișier pe limbă, un paragraf pe rând, rândul gol unde limba lipsește; `data.a1.txt` dă pe
//! fiecare rând numele fișierului de unde vine paragraful. Programul nu schimbă niciun cuvânt: doar reface documentele și
//! alege, după regulile scrise, primul motiv câștigă:
//! - DA0: cele două coloane au același număr de rânduri (altfel eroare, nu se scrie nimic pe jumătate);
//! - DA1: un document = rândurile la rând cu același nume în `a1`; un nume care revine după altul se numără (`reluate`) și dă
//!   un document separat, cu `~2`, `~3` … după nume;
//! - DA2: rândurile românești goale (doar spații) nu intră; un document fără niciun rând românesc nu se scrie (`fara_ro`);
//! - DA3: `SCURT` — sub `MIN_CUVINTE` cuvinte;
//! - DA4: `PERSOANE` (doar cu opțiunea) — actul are un tipar de listă de persoane (`TIPARE_PERSOANE`), căutat după litere mici
//!   și cu „ş ţ” (sedilă) aduse la „ș ț” (virgulă) doar pentru căutare.
#![no_std]
extern crate alloc;
use alloc::string::String;
use alloc::vec::Vec;

pub const VERSIUNE: &str = "dgt_acquis 0.1.0";
pub const MIN_CUVINTE: usize = 100;
/// Tiparele DA4 (Î55 (3 b), propunere): sancțiunile dau data și locul nașterii și pașaportul; numirile dau nume.
pub const TIPARE_PERSOANE: [&str; 8] = [
    "data nașterii",
    "data nasterii",
    "locul nașterii",
    "locul nasterii",
    "pașaport",
    "pasaport",
    "privind numirea",
    "de numire a",
];

pub fn cuvinte(t: &str) -> usize {
    t.split_whitespace().count()
}

/// Textul pentru căutarea tiparelor (nu se scrie nicăieri): litere mici, `ş ţ` → `ș ț`.
pub fn pentru_cautare(t: &str) -> String {
    let mut o = String::with_capacity(t.len());
    for c in t.chars() {
        for m in c.to_lowercase() {
            o.push(match m {
                'ş' => 'ș',
                'ţ' => 'ț',
                x => x,
            });
        }
    }
    o
}

/// DA3–DA4: motivul pentru care documentul iese (și tiparul găsit, la DA4), sau `None`.
pub fn motiv_afara(text: &str, persoane: bool) -> Option<(&'static str, Option<&'static str>)> {
    if cuvinte(text) < MIN_CUVINTE {
        return Some(("SCURT", None));
    }
    if persoane {
        let c = pentru_cautare(text);
        if let Some(p) = TIPARE_PERSOANE.iter().find(|p| c.contains(**p)) {
            return Some(("PERSOANE", Some(*p)));
        }
    }
    None
}

#[derive(Debug, PartialEq, Eq)]
pub struct Document {
    pub id: String,
    pub paragrafe: Vec<String>,
}

impl Document {
    pub fn text(&self) -> String {
        let mut t = String::new();
        for (i, p) in self.paragrafe.iter().enumerate() {
            if i > 0 {
                t.push('\n');
            }
            t.push_str(p);
        }
        t
    }
}

/// DA1–DA2, pe flux: se dau rândurile pe rând (`a1`, `ro`); întoarce documentul încheiat când se schimbă numele.
#[derive(Default)]
pub struct Grupare {
    /// (numele din `a1`, id-ul scris, paragrafele românești)
    curent: Option<(String, String, Vec<String>)>,
    /// numele deja începute, sortate, cu de câte ori au început (căutare binară)
    vazute: Vec<(String, usize)>,
    pub reluate: usize,
    pub fara_ro: usize,
    pub randuri_goale: usize,
}

impl Grupare {
    fn incheie(&mut self) -> Option<Document> {
        let (_, id, p) = self.curent.take()?;
        if p.is_empty() {
            self.fara_ro += 1;
            None
        } else {
            Some(Document { id, paragrafe: p })
        }
    }

    fn id_nou(&mut self, a1: &str) -> String {
        match self.vazute.binary_search_by(|(v, _)| v.as_str().cmp(a1)) {
            Ok(i) => {
                self.vazute[i].1 += 1;
                self.reluate += 1;
                alloc::format!("{}~{}", a1, self.vazute[i].1)
            }
            Err(i) => {
                self.vazute.insert(i, (String::from(a1), 1));
                String::from(a1)
            }
        }
    }

    pub fn rand(&mut self, a1: &str, ro: &str) -> Option<Document> {
        let a1 = a1.trim_end_matches('\r');
        let ro = ro.trim_end_matches('\r');
        let acelasi = matches!(&self.curent, Some((n, _, _)) if n.as_str() == a1);
        let mut gata = None;
        if !acelasi {
            gata = self.incheie();
            let id = self.id_nou(a1);
            self.curent = Some((String::from(a1), id, Vec::new()));
        }
        if ro.trim().is_empty() {
            self.randuri_goale += 1;
        } else if let Some((_, _, p)) = self.curent.as_mut() {
            p.push(String::from(ro));
        }
        gata
    }

    pub fn sfarsit(&mut self) -> Option<Document> {
        self.incheie()
    }
}
