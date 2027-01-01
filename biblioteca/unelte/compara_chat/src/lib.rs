//! `compara_chat`: compară discuția scoasă din chatul lui Kronos („originalul”) cu fișierul îndreptat de Adrian și
//! numără perechile **lăsate / îndreptate / scoase / adăugate** (sarcina `echipa-25/e25-chat-unelte/SARCINA.md`,
//! decizia lui Adrian din 28 dec 2026, 19:07). Forma fișierelor și regulile (N, P1, P2) sunt în `FORMA.md`, scrise
//! înainte de cod.
//!
//! Unealta **nu alege și nu judecă textul**: compară șiruri și numără. Nu schimbă niciun cuvânt; face doar
//! normalizarea N (ş ţ cu sedilă → ș ț cu virgulă, șirurile de spații → un spațiu).
//! Rata greșelilor = (îndreptate + scoase) / (lăsate + îndreptate + scoase).
#![no_std]
extern crate alloc;
use alloc::collections::BTreeMap;
use alloc::collections::VecDeque;
use alloc::string::String;
use alloc::vec::Vec;
use core::fmt::Write as _;

pub const VERSIUNE: &str = "compara_chat 0.3.0";
/// Eticheta perechilor lăsate (fișierul `kronos-primit.jsonl`).
pub const ETICHETA_KRONOS: &str = "răspuns al lui Kronos, primit de Adrian";
/// Eticheta perechilor îndreptate și adăugate (fișierul `adrian-scris.jsonl`).
pub const ETICHETA_ADRIAN: &str = "răspuns scris de Adrian";
/// P2: depărtarea × `APROAPE_ORI` ≤ numărul de cuvinte al întrebării mai lungi (cel mult un sfert).
pub const APROAPE_ORI: usize = 4;
/// P2: sub atâtea cuvinte, doar depărtare 0.
pub const APROAPE_MIN_CUVINTE: usize = 4;

// ------------------------------------------------------------------------------------------------ SHA-256
// După standardul public FIPS 180-4. Constantele nu sunt copiate dintr-un tabel: se socotesc din definiția lor
// (primii 32 de biți ai părții zecimale a rădăcinii pătrate / cubice a primelor numere prime).

fn prime(n: usize) -> Vec<u128> {
    let mut p: Vec<u128> = Vec::new();
    let mut k: u128 = 2;
    while p.len() < n {
        if p.iter().all(|q| k % q != 0) {
            p.push(k);
        }
        k += 1;
    }
    p
}

/// Cel mai mare x cu x^putere ≤ n (putere = 2 sau 3), prin înjumătățire.
fn radacina(n: u128, putere: u32) -> u128 {
    let (mut jos, mut sus): (u128, u128) = (0, 1u128 << 40);
    while jos + 1 < sus {
        let m = (jos + sus) / 2;
        let p = if putere == 2 { m * m } else { m * m * m };
        if p <= n {
            jos = m;
        } else {
            sus = m;
        }
    }
    jos
}

fn constante() -> ([u32; 8], [u32; 64]) {
    let p = prime(64);
    let mut h = [0u32; 8];
    let mut k = [0u32; 64];
    for i in 0..8 {
        h[i] = radacina(p[i] << 64, 2) as u32; // ⌊√p · 2^32⌋, ultimii 32 de biți
    }
    for i in 0..64 {
        k[i] = radacina(p[i] << 96, 3) as u32; // ⌊∛p · 2^32⌋, ultimii 32 de biți
    }
    (h, k)
}

/// SHA-256 al unui șir de octeți, scris cu 64 de cifre hex.
pub fn sha256_hex(date: &[u8]) -> String {
    let (mut h, k) = constante();
    let mut m: Vec<u8> = Vec::with_capacity(date.len() + 72);
    m.extend_from_slice(date);
    m.push(0x80);
    while m.len() % 64 != 56 {
        m.push(0);
    }
    m.extend_from_slice(&((date.len() as u64) * 8).to_be_bytes());
    for bloc in m.chunks(64) {
        let mut w = [0u32; 64];
        for i in 0..16 {
            w[i] = u32::from_be_bytes([bloc[4 * i], bloc[4 * i + 1], bloc[4 * i + 2], bloc[4 * i + 3]]);
        }
        for i in 16..64 {
            let s0 = w[i - 15].rotate_right(7) ^ w[i - 15].rotate_right(18) ^ (w[i - 15] >> 3);
            let s1 = w[i - 2].rotate_right(17) ^ w[i - 2].rotate_right(19) ^ (w[i - 2] >> 10);
            w[i] = w[i - 16].wrapping_add(s0).wrapping_add(w[i - 7]).wrapping_add(s1);
        }
        let mut v = h;
        for i in 0..64 {
            let s1 = v[4].rotate_right(6) ^ v[4].rotate_right(11) ^ v[4].rotate_right(25);
            let ch = (v[4] & v[5]) ^ (!v[4] & v[6]);
            let t1 = v[7].wrapping_add(s1).wrapping_add(ch).wrapping_add(k[i]).wrapping_add(w[i]);
            let s0 = v[0].rotate_right(2) ^ v[0].rotate_right(13) ^ v[0].rotate_right(22);
            let maj = (v[0] & v[1]) ^ (v[0] & v[2]) ^ (v[1] & v[2]);
            let t2 = s0.wrapping_add(maj);
            v[7] = v[6];
            v[6] = v[5];
            v[5] = v[4];
            v[4] = v[3].wrapping_add(t1);
            v[3] = v[2];
            v[2] = v[1];
            v[1] = v[0];
            v[0] = t1.wrapping_add(t2);
        }
        for i in 0..8 {
            h[i] = h[i].wrapping_add(v[i]);
        }
    }
    let mut o = String::with_capacity(64);
    for x in h {
        let _ = write!(o, "{:08x}", x);
    }
    o
}

// ------------------------------------------------------------------------------------------------ citirea

/// N: ş ţ Ş Ţ → ș ț Ș Ț; orice șir de spații → un spațiu; fără spații la capete. Niciun cuvânt schimbat.
pub fn normalizeaza(s: &str) -> String {
    let mut o = String::with_capacity(s.len());
    let mut spatiu = false;
    for c in s.chars() {
        if c.is_whitespace() {
            if !o.is_empty() {
                spatiu = true;
            }
            continue;
        }
        if spatiu {
            o.push(' ');
            spatiu = false;
        }
        o.push(match c {
            'ş' => 'ș',
            'ţ' => 'ț',
            'Ş' => 'Ș',
            'Ţ' => 'Ț',
            x => x,
        });
    }
    o
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Pereche {
    /// Întrebarea, după N.
    pub intrebare: String,
    /// Răspunsul, după N (gol dacă lipsește).
    pub raspuns: String,
    /// A câta discuție din fișier (de la 1); discuțiile sunt despărțite de linii goale.
    pub discutie: usize,
}

#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct Citit {
    pub perechi: Vec<Pereche>,
    pub discutii: usize,
    /// Rânduri cu text care nu țin de nicio pereche (de pildă un titlu).
    pub randuri_in_afara: usize,
    /// `Răspuns:` fără `Întrebare:` deasupra.
    pub raspunsuri_fara_intrebare: usize,
}

/// Dacă rândul începe cu unul din cuvinte (cu literă mare sau mică), urmat de două puncte (cu sau fără spații
/// înainte), dă restul rândului.
fn dupa<'a>(r: &'a str, cuvinte: [&str; 2]) -> Option<&'a str> {
    'cuvant: for cuv in cuvinte {
        let mut rand = r.char_indices();
        let mut sfarsit = 0;
        for litera in cuv.chars() {
            match rand.next() {
                Some((loc, c)) if c.to_lowercase().eq(litera.to_lowercase()) => sfarsit = loc + c.len_utf8(),
                _ => continue 'cuvant,
            }
        }
        if let Some(rest) = r[sfarsit..].trim_start().strip_prefix(':') {
            return Some(rest);
        }
    }
    None
}

#[derive(PartialEq, Eq, Clone, Copy)]
enum Stare {
    Nimic,
    Intrebare,
    Raspuns,
}

/// Citește un fișier în felul „Dialog” (vezi `FORMA.md`).
pub fn citeste(text: &str) -> Citit {
    let text = text.strip_prefix('\u{feff}').unwrap_or(text);
    let mut c = Citit::default();
    let mut stare = Stare::Nimic;
    let mut dupa_gol = true;
    for rand in text.split('\n') {
        let r = rand.trim();
        if r.is_empty() {
            stare = Stare::Nimic;
            dupa_gol = true;
            continue;
        }
        if let Some(rest) = dupa(r, ["întrebare", "intrebare"]) {
            if dupa_gol {
                c.discutii += 1;
                dupa_gol = false;
            }
            c.perechi.push(Pereche { intrebare: String::from(rest), raspuns: String::new(), discutie: c.discutii });
            stare = Stare::Intrebare;
        } else if let Some(rest) = dupa(r, ["răspuns", "raspuns"]) {
            if stare == Stare::Intrebare {
                if let Some(p) = c.perechi.last_mut() {
                    p.raspuns.push_str(rest);
                }
                stare = Stare::Raspuns;
            } else {
                c.raspunsuri_fara_intrebare += 1;
                stare = Stare::Nimic;
            }
        } else {
            match (stare, c.perechi.last_mut()) {
                (Stare::Intrebare, Some(p)) => {
                    p.intrebare.push(' ');
                    p.intrebare.push_str(r);
                }
                (Stare::Raspuns, Some(p)) => {
                    p.raspuns.push(' ');
                    p.raspuns.push_str(r);
                }
                _ => c.randuri_in_afara += 1,
            }
        }
    }
    for p in c.perechi.iter_mut() {
        p.intrebare = normalizeaza(&p.intrebare);
        p.raspuns = normalizeaza(&p.raspuns);
    }
    c
}

// ------------------------------------------------------------------------------------------------ compararea

/// Cuvintele unei întrebări pentru P2: litere mici, fără punctuația de la capetele cuvântului.
pub fn cuvinte_aproape(s: &str) -> Vec<String> {
    s.split(' ')
        .map(|w| w.trim_matches(|c: char| !c.is_alphanumeric()))
        .filter(|w| !w.is_empty())
        .map(|w| w.chars().flat_map(|c| c.to_lowercase()).collect::<String>())
        .collect()
}

/// Depărtarea de editare pe cuvinte (schimbat / scos / adăugat = 1).
pub fn departare<T: PartialEq>(a: &[T], b: &[T]) -> usize {
    let mut sus: Vec<usize> = (0..=b.len()).collect();
    for i in 1..=a.len() {
        let mut rand: Vec<usize> = Vec::with_capacity(b.len() + 1);
        rand.push(i);
        for j in 1..=b.len() {
            let schimb = sus[j - 1] + if a[i - 1] == b[j - 1] { 0 } else { 1 };
            rand.push(schimb.min(sus[j] + 1).min(rand[j - 1] + 1));
        }
        sus = rand;
    }
    sus[b.len()]
}

/// Lungimea celui mai lung șir comun (în ordine).
pub fn sir_comun<T: PartialEq>(a: &[T], b: &[T]) -> usize {
    let mut sus: Vec<usize> = alloc::vec![0; b.len() + 1];
    for i in 1..=a.len() {
        let mut rand: Vec<usize> = Vec::with_capacity(b.len() + 1);
        rand.push(0);
        for j in 1..=b.len() {
            rand.push(if a[i - 1] == b[j - 1] { sus[j - 1] + 1 } else { sus[j].max(rand[j - 1]) });
        }
        sus = rand;
    }
    sus[b.len()]
}

fn cuvinte(s: &str) -> Vec<&str> {
    s.split(' ').filter(|w| !w.is_empty()).collect()
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Fel {
    Lasata,
    Indreptata,
    /// Nepotrivită cu nimic din fișierul îndreptat.
    Scoasa,
    /// Potrivită, dar răspunsul din fișierul îndreptat e gol.
    ScoasaRaspunsGol,
}

impl Fel {
    pub fn nume(self) -> &'static str {
        match self {
            Fel::Lasata => "lasata",
            Fel::Indreptata => "indreptata",
            Fel::Scoasa => "scoasa",
            Fel::ScoasaRaspunsGol => "scoasa_raspuns_gol",
        }
    }
}

/// Ce s-a întâmplat cu o pereche din original.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Soarta {
    /// A câta pereche din original (de la 1).
    pub nr_original: usize,
    pub fel: Fel,
    /// A câta pereche din fișierul îndreptat (de la 1), dacă s-a potrivit.
    pub nr_indreptat: Option<usize>,
    /// Potrivită prin P2 („aproape”), nu întocmai.
    pub intrebare_usor_schimbata: bool,
    /// Doar la cele îndreptate: cuvintele răspunsului vechi, ale celui nou și cele păstrate.
    pub cuvinte_vechi: usize,
    pub cuvinte_noi: usize,
    pub cuvinte_pastrate: usize,
}

#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct Numere {
    pub lasate: usize,
    pub indreptate: usize,
    /// Toate cele scoase (și cele prin răspuns gol).
    pub scoase: usize,
    pub scoase_raspuns_gol: usize,
    pub adaugate: usize,
    pub adaugate_fara_raspuns: usize,
    /// CK1 (0.2.0, biblioteca): dintre cele adăugate, câte au răspunsul egal (după N) cu răspunsul unei perechi
    /// scoase din original — răspunsul e al lui Kronos, doar întrebarea a fost schimbată mult.
    pub adaugate_cu_raspuns_din_chat: usize,
    /// CK3 (0.3.0): rânduri care ar fi mers în `adrian-scris.jsonl` dar au răspunsul egal (după N) cu răspunsul nevid al
    /// unei perechi din original (în afara celor de la CK1) — merg în `kronos-primit.jsonl`.
    pub paza_etichetei: usize,
    pub mutate: usize,
    pub intrebari_usor_schimbate: usize,
    pub cuvinte_vechi: usize,
    pub cuvinte_noi: usize,
    pub cuvinte_pastrate: usize,
}

impl Numere {
    /// Numărătorul ratei: îndreptate + scoase.
    pub fn greseli(&self) -> usize {
        self.indreptate + self.scoase
    }
    /// Numitorul ratei: lăsate + îndreptate + scoase.
    pub fn din(&self) -> usize {
        self.lasate + self.indreptate + self.scoase
    }
    /// RH (0.3.0): numitorul ratei pe cele hotărâte: lăsate + îndreptate + scoase prin răspuns gol.
    pub fn din_hotarate(&self) -> usize {
        self.lasate + self.indreptate + self.scoase_raspuns_gol
    }
    /// RH la mie, rotunjită în jos; `None` dacă nu e nicio pereche hotărâtă.
    pub fn rata_hotarate_la_mie(&self) -> Option<usize> {
        if self.din_hotarate() == 0 {
            None
        } else {
            Some((self.indreptate + self.scoase_raspuns_gol) * 1000 / self.din_hotarate())
        }
    }
    /// Rata la mie, rotunjită în jos; `None` fără nicio pereche în original.
    pub fn rata_la_mie(&self) -> Option<usize> {
        if self.din() == 0 {
            None
        } else {
            Some(self.greseli() * 1000 / self.din())
        }
    }
}

#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct Rezultat {
    /// Câte una pentru fiecare pereche din original, în ordine.
    pub soarta: Vec<Soarta>,
    /// Numerele (de la 1, din fișierul îndreptat) ale perechilor adăugate cu răspuns.
    pub adaugate: Vec<usize>,
    /// La fel, pentru cele adăugate fără răspuns.
    pub adaugate_fara_raspuns: Vec<usize>,
    /// CK1: (nr. în fișierul îndreptat, nr. perechii scoase din original al cărei răspuns îl are), în ordine.
    pub adaugate_cu_raspuns_din_chat: Vec<(usize, usize)>,
    /// CK3: numerele (din fișierul îndreptat) ale rândurilor mutate la `kronos-primit.jsonl` de paza etichetei.
    pub paza_etichetei: Vec<usize>,
    pub numere: Numere,
}

/// Câte elemente dintr-un șir trebuie mutate ca el să fie crescător (lungimea − cel mai lung subșir crescător).
fn mutate(sir: &[usize]) -> usize {
    let mut capete: Vec<usize> = Vec::new();
    for &x in sir {
        match capete.binary_search(&x) {
            Ok(_) => {}
            Err(p) => {
                if p == capete.len() {
                    capete.push(x);
                } else {
                    capete[p] = x;
                }
            }
        }
    }
    sir.len() - capete.len()
}

/// Compară originalul (`a`) cu fișierul îndreptat (`b`) după regulile din `FORMA.md`.
pub fn compara(a: &Citit, b: &Citit) -> Rezultat {
    let na = a.perechi.len();
    let nb = b.perechi.len();
    let mut al_lui_a: Vec<Option<usize>> = alloc::vec![None; na]; // a[i] ↔ b[j]
    let mut luat_b: Vec<bool> = alloc::vec![false; nb];
    let mut aproape: Vec<bool> = alloc::vec![false; na];

    // P1: întrebări egale după N; aceeași întrebare de mai multe ori: în ordinea din fișiere.
    let mut dupa_intrebare: BTreeMap<&str, VecDeque<usize>> = BTreeMap::new();
    for (j, p) in b.perechi.iter().enumerate() {
        dupa_intrebare.entry(p.intrebare.as_str()).or_default().push_back(j);
    }
    // CK2 (0.3.0): întâi perechile cu aceeași întrebare și același răspuns (nevid), în ordinea din fișiere.
    for (i, p) in a.perechi.iter().enumerate() {
        if p.raspuns.is_empty() {
            continue;
        }
        if let Some(coada) = dupa_intrebare.get_mut(p.intrebare.as_str()) {
            if let Some(k) = coada.iter().position(|&j| b.perechi[j].raspuns == p.raspuns) {
                if let Some(j) = coada.remove(k) {
                    al_lui_a[i] = Some(j);
                    luat_b[j] = true;
                }
            }
        }
    }
    // Apoi restul, prima cu prima.
    for (i, p) in a.perechi.iter().enumerate() {
        if al_lui_a[i].is_some() {
            continue;
        }
        if let Some(coada) = dupa_intrebare.get_mut(p.intrebare.as_str()) {
            if let Some(j) = coada.pop_front() {
                al_lui_a[i] = Some(j);
                luat_b[j] = true;
            }
        }
    }

    // P2: „aproape”, doar între cele rămase.
    let ramase_a: Vec<usize> = (0..na).filter(|&i| al_lui_a[i].is_none()).collect();
    let ramase_b: Vec<usize> = (0..nb).filter(|&j| !luat_b[j]).collect();
    if !ramase_a.is_empty() && !ramase_b.is_empty() {
        let ca: Vec<Vec<String>> = ramase_a.iter().map(|&i| cuvinte_aproape(&a.perechi[i].intrebare)).collect();
        let cb: Vec<Vec<String>> = ramase_b.iter().map(|&j| cuvinte_aproape(&b.perechi[j].intrebare)).collect();
        let mut candidati: Vec<(usize, usize, usize)> = Vec::new(); // (depărtare, i, j)
        for (x, &i) in ramase_a.iter().enumerate() {
            for (y, &j) in ramase_b.iter().enumerate() {
                let lung = ca[x].len().max(cb[y].len());
                if lung == 0 {
                    continue;
                }
                let d = departare(&ca[x], &cb[y]);
                let se_potriveste = if lung >= APROAPE_MIN_CUVINTE { d * APROAPE_ORI <= lung } else { d == 0 };
                if se_potriveste {
                    candidati.push((d, i, j));
                }
            }
        }
        candidati.sort();
        for (_, i, j) in candidati {
            if al_lui_a[i].is_none() && !luat_b[j] {
                al_lui_a[i] = Some(j);
                luat_b[j] = true;
                aproape[i] = true;
            }
        }
    }

    let mut r = Rezultat::default();
    let mut ordine: Vec<usize> = Vec::new();
    for i in 0..na {
        let mut s = Soarta {
            nr_original: i + 1,
            fel: Fel::Scoasa,
            nr_indreptat: al_lui_a[i].map(|j| j + 1),
            intrebare_usor_schimbata: aproape[i],
            cuvinte_vechi: 0,
            cuvinte_noi: 0,
            cuvinte_pastrate: 0,
        };
        match al_lui_a[i] {
            None => r.numere.scoase += 1,
            Some(j) => {
                ordine.push(j);
                if aproape[i] {
                    r.numere.intrebari_usor_schimbate += 1;
                }
                let vechi = &a.perechi[i].raspuns;
                let nou = &b.perechi[j].raspuns;
                if nou.is_empty() {
                    s.fel = Fel::ScoasaRaspunsGol;
                    r.numere.scoase += 1;
                    r.numere.scoase_raspuns_gol += 1;
                } else if vechi == nou {
                    s.fel = Fel::Lasata;
                    r.numere.lasate += 1;
                } else {
                    s.fel = Fel::Indreptata;
                    r.numere.indreptate += 1;
                    let (cv, cn) = (cuvinte(vechi), cuvinte(nou));
                    s.cuvinte_vechi = cv.len();
                    s.cuvinte_noi = cn.len();
                    s.cuvinte_pastrate = sir_comun(&cv, &cn);
                    r.numere.cuvinte_vechi += s.cuvinte_vechi;
                    r.numere.cuvinte_noi += s.cuvinte_noi;
                    r.numere.cuvinte_pastrate += s.cuvinte_pastrate;
                }
            }
        }
        r.soarta.push(s);
    }
    r.numere.mutate = mutate(&ordine);
    for j in 0..nb {
        if !luat_b[j] {
            if b.perechi[j].raspuns.is_empty() {
                r.adaugate_fara_raspuns.push(j + 1);
            } else {
                r.adaugate.push(j + 1);
            }
        }
    }
    r.numere.adaugate = r.adaugate.len();
    r.numere.adaugate_fara_raspuns = r.adaugate_fara_raspuns.len();

    // CK1: o pereche adăugată al cărei răspuns e întocmai (după N) răspunsul unei perechi scoase din original
    // (nepotrivite) poartă un răspuns scris de Kronos, nu de Adrian. Fiecare răspuns scos se folosește o dată,
    // în ordinea din fișiere. Felul și rata nu se schimbă (regulile din `FORMA.md` rămân); se schimbă doar
    // eticheta: perechea merge în `kronos-primit.jsonl`.
    let mut raspunsuri_scoase: BTreeMap<&str, VecDeque<usize>> = BTreeMap::new();
    for (i, s) in r.soarta.iter().enumerate() {
        if s.fel == Fel::Scoasa && !a.perechi[i].raspuns.is_empty() {
            raspunsuri_scoase.entry(a.perechi[i].raspuns.as_str()).or_default().push_back(i + 1);
        }
    }
    for &j in &r.adaugate {
        if let Some(coada) = raspunsuri_scoase.get_mut(b.perechi[j - 1].raspuns.as_str()) {
            if let Some(i) = coada.pop_front() {
                r.adaugate_cu_raspuns_din_chat.push((j, i));
            }
        }
    }
    r.numere.adaugate_cu_raspuns_din_chat = r.adaugate_cu_raspuns_din_chat.len();

    // CK3 (0.3.0): paza etichetei. Un rând care ar merge la `adrian-scris.jsonl` (îndreptat sau adăugat, în afara CK1)
    // și are răspunsul egal (după N) cu răspunsul nevid al oricărei perechi din original poartă text scris de Kronos.
    let mut din_original: BTreeMap<&str, ()> = BTreeMap::new();
    for p in &a.perechi {
        if !p.raspuns.is_empty() {
            din_original.insert(p.raspuns.as_str(), ());
        }
    }
    let mut paza: Vec<usize> = Vec::new();
    for s in &r.soarta {
        if s.fel == Fel::Indreptata {
            if let Some(j) = s.nr_indreptat {
                if din_original.contains_key(b.perechi[j - 1].raspuns.as_str()) {
                    paza.push(j);
                }
            }
        }
    }
    for &j in &r.adaugate {
        let ck1 = r.adaugate_cu_raspuns_din_chat.iter().any(|x| x.0 == j);
        if !ck1 && din_original.contains_key(b.perechi[j - 1].raspuns.as_str()) {
            paza.push(j);
        }
    }
    paza.sort();
    r.numere.paza_etichetei = paza.len();
    r.paza_etichetei = paza;
    r
}

// ------------------------------------------------------------------------------------------------ ieșirile

/// Scrie un șir JSON (cu ghilimele), după RFC 8259.
pub fn scrie_sir(o: &mut String, s: &str) {
    o.push('"');
    for c in s.chars() {
        match c {
            '"' => o.push_str("\\\""),
            '\\' => o.push_str("\\\\"),
            '\n' => o.push_str("\\n"),
            '\r' => o.push_str("\\r"),
            '\t' => o.push_str("\\t"),
            c if (c as u32) < 0x20 => {
                let _ = write!(o, "\\u{:04x}", c as u32);
            }
            c => o.push(c),
        }
    }
    o.push('"');
}

/// Tot ce scrie unealta pentru o pereche de fișiere.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Iesire {
    pub rezultat: Rezultat,
    /// `numaratori.json`: doar numere și sume SHA-256 (singurul care poate urca în hub).
    pub numaratori_json: String,
    /// `raport.txt`: pentru Adrian; fără niciun cuvânt din text.
    pub raport: String,
    /// `kronos-primit.jsonl`: perechile lăsate.
    pub kronos_primit: String,
    /// `adrian-scris.jsonl`: perechile îndreptate și adăugate.
    pub adrian_scris: String,
}

fn rand_jsonl(o: &mut String, eticheta: &str, fel: &str, nr_original: Option<usize>, nr_indreptat: usize, p: &Pereche) {
    o.push_str("{\"eticheta\":");
    scrie_sir(o, eticheta);
    let _ = write!(o, ",\"fel\":\"{}\",\"nr_original\":", fel);
    match nr_original {
        Some(n) => {
            let _ = write!(o, "{}", n);
        }
        None => o.push_str("null"),
    }
    let _ = write!(o, ",\"nr_indreptat\":{},\"discutie\":{},\"intrebare\":", nr_indreptat, p.discutie);
    scrie_sir(o, &p.intrebare);
    o.push_str(",\"raspuns\":");
    scrie_sir(o, &p.raspuns);
    o.push_str("}\n");
}

fn json_fisier(o: &mut String, nume: &str, text: &str, c: &Citit) {
    let _ = write!(
        o,
        "  \"{}\": {{\"sha256\": \"{}\", \"octeti\": {}, \"perechi\": {}, \"discutii\": {}, \"randuri_in_afara_perechilor\": {}, \"raspunsuri_fara_intrebare\": {}}},\n",
        nume,
        sha256_hex(text.as_bytes()),
        text.len(),
        c.perechi.len(),
        c.discutii,
        c.randuri_in_afara,
        c.raspunsuri_fara_intrebare
    );
}

fn lista(nr: &[usize]) -> String {
    let mut o = String::new();
    for (k, n) in nr.iter().enumerate() {
        if k > 0 {
            o.push_str(", ");
        }
        let _ = write!(o, "{}", n);
    }
    o
}

/// Rulează totul pe cele două texte (octeții fișierelor, deja verificați ca UTF-8).
pub fn ruleaza(original: &str, indreptat: &str) -> Iesire {
    let a = citeste(original);
    let b = citeste(indreptat);
    let r = compara(&a, &b);
    let n = &r.numere;

    // Cele două JSONL, în ordinea fișierului îndreptat (discuțiile rămân la un loc); textul e cel al lui Adrian, după N.
    let mut de_unde: Vec<Option<&Soarta>> = alloc::vec![None; b.perechi.len()];
    for s in &r.soarta {
        if let Some(j) = s.nr_indreptat {
            de_unde[j - 1] = Some(s);
        }
    }
    let mut kronos = String::new();
    let mut adrian = String::new();
    let (mut randuri_k, mut randuri_a) = (0usize, 0usize);
    // C (0.3.0): cuvintele raftului, pe rândurile scrise.
    let (mut c_intrebari, mut c_adrian, mut c_kronos, mut c_pastrate) = (0usize, 0usize, 0usize, 0usize);
    for (j, p) in b.perechi.iter().enumerate() {
        let pazit = r.paza_etichetei.contains(&(j + 1));
        let (ci, cr) = (cuvinte(&p.intrebare).len(), cuvinte(&p.raspuns).len());
        match de_unde[j] {
            Some(s) if s.fel == Fel::Lasata => {
                rand_jsonl(&mut kronos, ETICHETA_KRONOS, "lasat", Some(s.nr_original), j + 1, p);
                randuri_k += 1;
                c_intrebari += ci;
                c_kronos += cr;
            }
            Some(s) if s.fel == Fel::Indreptata && pazit => {
                rand_jsonl(&mut kronos, ETICHETA_KRONOS, "indreptat_raspuns_din_chat", Some(s.nr_original), j + 1, p);
                randuri_k += 1;
                c_intrebari += ci;
                c_kronos += cr;
            }
            Some(s) if s.fel == Fel::Indreptata => {
                rand_jsonl(&mut adrian, ETICHETA_ADRIAN, "indreptat", Some(s.nr_original), j + 1, p);
                randuri_a += 1;
                c_intrebari += ci;
                c_adrian += cr;
                c_pastrate += s.cuvinte_pastrate;
            }
            Some(_) => {}
            None => {
                if !p.raspuns.is_empty() {
                    c_intrebari += ci;
                    match r.adaugate_cu_raspuns_din_chat.iter().find(|x| x.0 == j + 1) {
                        Some(&(_, i)) => {
                            rand_jsonl(&mut kronos, ETICHETA_KRONOS, "adaugat_raspuns_din_chat", Some(i), j + 1, p);
                            randuri_k += 1;
                            c_kronos += cr;
                        }
                        None if pazit => {
                            rand_jsonl(&mut kronos, ETICHETA_KRONOS, "adaugat_raspuns_din_chat", None, j + 1, p);
                            randuri_k += 1;
                            c_kronos += cr;
                        }
                        None => {
                            rand_jsonl(&mut adrian, ETICHETA_ADRIAN, "adaugat", None, j + 1, p);
                            randuri_a += 1;
                            c_adrian += cr;
                        }
                    }
                }
            }
        }
    }

    // numaratori.json
    let mut j = String::new();
    j.push_str("{\n");
    let _ = write!(j, "  \"unealta\": \"{}\",\n", VERSIUNE);
    json_fisier(&mut j, "original", original, &a);
    json_fisier(&mut j, "indreptat", indreptat, &b);
    let _ = write!(
        j,
        "  \"lasate\": {},\n  \"indreptate\": {},\n  \"scoase\": {},\n  \"scoase_din_care_raspuns_gol\": {},\n  \"adaugate\": {},\n  \"adaugate_fara_raspuns\": {},\n  \"adaugate_cu_raspuns_din_chat\": {},\n  \"paza_etichetei\": {},\n  \"mutate\": {},\n  \"intrebari_usor_schimbate\": {},\n  \"lipsa_din_indreptat\": {},\n",
        n.lasate, n.indreptate, n.scoase, n.scoase_raspuns_gol, n.adaugate, n.adaugate_fara_raspuns, n.adaugate_cu_raspuns_din_chat, n.paza_etichetei, n.mutate, n.intrebari_usor_schimbate, n.scoase - n.scoase_raspuns_gol
    );
    let _ = write!(j, "  \"rata_greselilor\": {{\"greseli\": {}, \"din\": {}, \"la_mie\": ", n.greseli(), n.din());
    match n.rata_la_mie() {
        Some(x) => {
            let _ = write!(j, "{}", x);
        }
        None => j.push_str("null"),
    }
    j.push_str("},\n");
    let _ = write!(
        j,
        "  \"rata_pe_hotarate\": {{\"greseli\": {}, \"din\": {}, \"la_mie\": ",
        n.indreptate + n.scoase_raspuns_gol,
        n.din_hotarate()
    );
    match n.rata_hotarate_la_mie() {
        Some(x) => {
            let _ = write!(j, "{}", x);
        }
        None => j.push_str("null"),
    }
    j.push_str("},\n");
    let _ = write!(
        j,
        "  \"cuvinte_raft\": {{\"intrebari\": {}, \"raspunsuri_adrian_scris\": {}, \"raspunsuri_kronos_primit\": {}, \"kronos_pastrate_in_indreptate\": {}, \"ale_lui_adrian\": {}, \"ale_lui_kronos_neschimbate\": {}}},\n",
        c_intrebari,
        c_adrian,
        c_kronos,
        c_pastrate,
        c_intrebari + c_adrian - c_pastrate,
        c_kronos + c_pastrate
    );
    let _ = write!(
        j,
        "  \"cuvinte_raspunsuri_indreptate\": {{\"vechi\": {}, \"noi\": {}, \"pastrate\": {}, \"scoase\": {}, \"adaugate\": {}}},\n",
        n.cuvinte_vechi,
        n.cuvinte_noi,
        n.cuvinte_pastrate,
        n.cuvinte_vechi - n.cuvinte_pastrate,
        n.cuvinte_noi - n.cuvinte_pastrate
    );
    j.push_str("  \"pe_pereche\": [");
    for (k, s) in r.soarta.iter().enumerate() {
        j.push_str(if k == 0 { "\n" } else { ",\n" });
        let _ = write!(j, "    {{\"nr_original\": {}, \"fel\": \"{}\", \"nr_indreptat\": ", s.nr_original, s.fel.nume());
        match s.nr_indreptat {
            Some(x) => {
                let _ = write!(j, "{}", x);
            }
            None => j.push_str("null"),
        }
        let _ = write!(
            j,
            ", \"intrebare_usor_schimbata\": {}, \"cuvinte_vechi\": {}, \"cuvinte_noi\": {}, \"pastrate\": {}, \"scoase\": {}, \"adaugate\": {}}}",
            s.intrebare_usor_schimbata,
            s.cuvinte_vechi,
            s.cuvinte_noi,
            s.cuvinte_pastrate,
            s.cuvinte_vechi - s.cuvinte_pastrate,
            s.cuvinte_noi - s.cuvinte_pastrate
        );
    }
    j.push_str(if r.soarta.is_empty() { "],\n" } else { "\n  ],\n" });
    let _ = write!(j, "  \"adaugate_nr_indreptat\": [{}],\n", lista(&r.adaugate));
    let _ = write!(j, "  \"adaugate_fara_raspuns_nr_indreptat\": [{}],\n", lista(&r.adaugate_fara_raspuns));
    let ck1: Vec<usize> = r.adaugate_cu_raspuns_din_chat.iter().map(|x| x.0).collect();
    let _ = write!(j, "  \"adaugate_cu_raspuns_din_chat_nr_indreptat\": [{}],\n", lista(&ck1));
    let _ = write!(j, "  \"paza_etichetei_nr_indreptat\": [{}],\n", lista(&r.paza_etichetei));
    let _ = write!(
        j,
        "  \"iesiri\": {{\n    \"kronos-primit.jsonl\": {{\"sha256\": \"{}\", \"randuri\": {}}},\n    \"adrian-scris.jsonl\": {{\"sha256\": \"{}\", \"randuri\": {}}}\n  }}\n}}\n",
        sha256_hex(kronos.as_bytes()),
        randuri_k,
        sha256_hex(adrian.as_bytes()),
        randuri_a
    );

    // raport.txt
    let mut t = String::new();
    let _ = write!(t, "RAPORT — {}\n(doar numere: niciun cuvânt din discuție nu e copiat aici)\n\n", VERSIUNE);
    let _ = write!(t, "Perechi în discuția scoasă din chat: {}\n", a.perechi.len());
    let _ = write!(t, "Perechi în fișierul îndreptat de tine: {}\n\n", b.perechi.len());
    let _ = write!(t, "Lăsate (răspunsul lui Kronos, primit de tine): {}\n", n.lasate);
    let _ = write!(t, "Îndreptate (răspuns rescris de tine): {}\n", n.indreptate);
    let _ = write!(t, "Scoase: {} (din care {} prin răspuns lăsat gol)\n", n.scoase, n.scoase_raspuns_gol);
    let _ = write!(t, "Adăugate de tine: {}\n", n.adaugate);
    if n.adaugate_cu_raspuns_din_chat > 0 {
        let _ = write!(
            t,
            "  din care cu răspunsul lui Kronos dintr-o pereche scoasă (întrebarea schimbată mult): {}\n",
            n.adaugate_cu_raspuns_din_chat
        );
    }
    let _ = write!(t, "Mutate din loc: {}\n", n.mutate);
    let _ = write!(t, "Întrebări ușor schimbate (potrivite „aproape”): {}\n\n", n.intrebari_usor_schimbate);
    t.push_str("Rata greșelilor = (îndreptate + scoase) / (lăsate + îndreptate + scoase)\n");
    match n.rata_la_mie() {
        Some(x) => {
            let _ = write!(t, "                = {} / {} = {} la mie (cam {} la sută)\n", n.greseli(), n.din(), x, x / 10);
        }
        None => t.push_str("                = nu se poate socoti: discuția scoasă din chat nu are nicio pereche\n"),
    }
    t.push_str("Rata pe cele hotărâte = (îndreptate + scoase prin răspuns gol) / (lăsate + îndreptate + scoase prin răspuns gol)\n");
    match n.rata_hotarate_la_mie() {
        Some(x) => {
            let _ = write!(
                t,
                "                = {} / {} = {} la mie (cam {} la sută)\n",
                n.indreptate + n.scoase_raspuns_gol,
                n.din_hotarate(),
                x,
                x / 10
            );
        }
        None => t.push_str("                = nu se poate socoti: nicio pereche hotărâtă\n"),
    }
    let _ = write!(
        t,
        "Perechi care lipsesc din fișierul tău (nehotărâte sau scoase fără urmă): {}\n",
        n.scoase - n.scoase_raspuns_gol
    );
    let _ = write!(
        t,
        "\nCuvinte în răspunsurile îndreptate: {} vechi, {} noi; {} păstrate, {} scoase, {} adăugate.\n",
        n.cuvinte_vechi,
        n.cuvinte_noi,
        n.cuvinte_pastrate,
        n.cuvinte_vechi - n.cuvinte_pastrate,
        n.cuvinte_noi - n.cuvinte_pastrate
    );
    let _ = write!(
        t,
        "Cuvinte pe raft: {} ale tale (întrebări și răspunsuri scrise de tine), {} ale lui Kronos rămase neschimbate.\n",
        c_intrebari + c_adrian - c_pastrate,
        c_kronos + c_pastrate
    );
    t.push_str("\nPereche cu pereche (numărul = a câta pereche din discuția scoasă din chat):\n");
    if r.soarta.is_empty() {
        t.push_str("  (nicio pereche)\n");
    }
    for s in &r.soarta {
        let _ = write!(t, "  perechea {}: ", s.nr_original);
        match s.fel {
            Fel::Lasata => t.push_str("lăsată"),
            Fel::Indreptata => {
                let _ = write!(
                    t,
                    "îndreptată — {} cuvinte vechi, {} noi; {} păstrate, {} scoase, {} adăugate",
                    s.cuvinte_vechi,
                    s.cuvinte_noi,
                    s.cuvinte_pastrate,
                    s.cuvinte_vechi - s.cuvinte_pastrate,
                    s.cuvinte_noi - s.cuvinte_pastrate
                );
            }
            Fel::Scoasa => t.push_str("scoasă"),
            Fel::ScoasaRaspunsGol => t.push_str("scoasă (răspuns lăsat gol)"),
        }
        if s.intrebare_usor_schimbata {
            t.push_str("; întrebarea ușor schimbată");
        }
        if let Some(x) = s.nr_indreptat {
            if x != s.nr_original {
                let _ = write!(t, "; în fișierul tău e perechea {}", x);
            }
        }
        t.push('\n');
    }
    if !r.adaugate.is_empty() {
        let _ = write!(t, "\nPerechi adăugate de tine (numărul = a câta pereche din fișierul tău): {}\n", lista(&r.adaugate));
    }
    if !r.adaugate_cu_raspuns_din_chat.is_empty() {
        t.push_str("\nPerechi adăugate cu răspunsul lui Kronos (merg la kronos-primit.jsonl, cu eticheta lui Kronos):");
        for (k, (jb, ia)) in r.adaugate_cu_raspuns_din_chat.iter().enumerate() {
            let _ = write!(t, "{} perechea {} din fișierul tău (răspunsul din perechea scoasă {})", if k == 0 { "" } else { ";" }, jb, ia);
        }
        t.push('\n');
    }
    if !r.paza_etichetei.is_empty() {
        let _ = write!(
            t,
            "\nRânduri cu răspunsul întocmai ca unul al lui Kronos din discuție (merg la kronos-primit.jsonl, cu eticheta lui Kronos; numărul din fișierul tău): {}\n",
            lista(&r.paza_etichetei)
        );
    }
    if !r.adaugate_fara_raspuns.is_empty() {
        let _ = write!(
            t,
            "\nDe văzut: perechi noi fără răspuns, care nu intră nicăieri (numărul din fișierul tău): {}\n",
            lista(&r.adaugate_fara_raspuns)
        );
    }
    for (nume, c) in [("discuția scoasă din chat", &a), ("fișierul tău", &b)] {
        if c.randuri_in_afara > 0 || c.raspunsuri_fara_intrebare > 0 {
            let _ = write!(
                t,
                "\nDe văzut în {}: {} rânduri în afara perechilor, {} răspunsuri fără întrebare deasupra (nu intră nicăieri).\n",
                nume, c.randuri_in_afara, c.raspunsuri_fara_intrebare
            );
        }
    }
    t.push_str("\nCe intră în bibliotecă: perechile lăsate (și celelalte cu răspunsul lui Kronos) → kronos-primit.jsonl (");
    let _ = write!(t, "{} rânduri, „{}”);\n", randuri_k, ETICHETA_KRONOS);
    let _ = write!(t, "perechile îndreptate și celelalte adăugate → adrian-scris.jsonl ({} rânduri, „{}”).\n", randuri_a, ETICHETA_ADRIAN);
    t.push_str("Programul doar compară și numără: nu alege și nu judecă textul.\n");

    Iesire { rezultat: r, numaratori_json: j, raport: t, kronos_primit: kronos, adrian_scris: adrian }
}
