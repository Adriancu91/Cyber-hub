//! Formatul v2 (`MEMNUMv2`): „tabelul tăiat”. Scris de noi, 24 dec 2026 (SIM-T).
//!
//! * Contextele stau ca **arbore**: un context de lungime k ține doar simbolul lui cel mai vechi;
//!   părintele lui e contextul de lungime k − 1 al acelorași poziții (fără simbolul cel mai vechi).
//!   Copiii unui părinte stau la rând, deci căutarea e una binară într-un șir scurt.
//! * Tăierile (`Taieri`): contextele văzute o singură dată scoase de la o lungime în sus;
//!   doar primele k urmări pe context; numărătorile pe 8 biți, pe trepte.
//! * Construirea pe **felii** (`felie` + `uneste`): fiecare felie numără o bucată din șir, iar unirea
//!   citește feliile pe rând, bucată cu bucată (`Sursa`), fără să le țină întregi în memorie.
//!   Iese **același fișier la octet** ca `construieste2` dintr-o bucată.
//!
//! Formatul e scris în `../FORMAT.md` (secțiunile v2 și „feliile”). Aceeași formulă f64 ca v1:
//! fără tăieri, probabilitățile sunt identice la bit cu cele din v1.
use crate::{sha256, Eroare, KMAX};
use alloc::vec::Vec;

/// Semnătura fișierului v2.
pub const MAGIC2: &[u8; 8] = b"MEMNUMv2";
/// Versiunea formatului v2.
pub const VERSIUNE2: u32 = 2;
/// Octeții antetului v2 dinaintea sumei SHA-256.
pub const ANTET2: usize = 104;
/// De aici începe conținutul v2 (acoperit de SHA-256).
pub const INCEPUT2: usize = ANTET2 + 32;

/// Semnătura unei felii.
pub const MAGIC_FELIE: &[u8; 8] = b"MEMFELv1";
/// Octeții antetului feliei dinaintea sumei SHA-256.
pub const ANTET_FELIE: usize = 72;
/// De aici începe conținutul feliei.
pub const INCEPUT_FELIE: usize = ANTET_FELIE + 32;
/// Mărimea unei înregistrări din felie: cheia (u64), următorul (u16), 2 octeți zero, numărul (u32).
pub const REC: usize = 16;

#[inline]
fn pad8(n: usize) -> usize {
    (n + 7) & !7
}
#[inline]
fn rd16(d: &[u8], o: usize) -> u16 {
    u16::from_le_bytes([d[o], d[o + 1]])
}
#[inline]
fn rd32(d: &[u8], o: usize) -> u32 {
    u32::from_le_bytes([d[o], d[o + 1], d[o + 2], d[o + 3]])
}
#[inline]
fn rd64(d: &[u8], o: usize) -> u64 {
    let mut b = [0u8; 8];
    b.copy_from_slice(&d[o..o + 8]);
    u64::from_le_bytes(b)
}

/// Ce se taie din tabel.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
pub struct Taieri {
    /// 0 = nimic; L (1 … 4) = contextele de lungime ≥ L văzute o singură dată (totalul inițial 1) se scot.
    pub singur_de_la: u32,
    /// 0 = toate urmările; k = doar primele k urmări ale fiecărui context (după număr, apoi după simbol).
    pub primele: u32,
    /// Numărătorile pe 8 biți, pe trepte (`TREPTE`).
    pub trepte: bool,
}

impl Taieri {
    /// Fără nicio tăiere.
    pub const NIMIC: Taieri = Taieri { singur_de_la: 0, primele: 0, trepte: false };
    fn steaguri(&self) -> u32 {
        self.singur_de_la | if self.trepte { 8 } else { 0 }
    }
}

const fn fa_trepte() -> [u32; 256] {
    let mut t = [0u32; 256];
    let mut c = 0;
    while c < 256 {
        t[c] = if c < 16 {
            c as u32 + 1
        } else {
            let p = t[c - 1];
            let d = if (p >> 4) > 0 { p >> 4 } else { 1 };
            p.saturating_add(d)
        };
        c += 1;
    }
    t
}

/// Valoarea fiecărui cod pe 8 biți: 0 … 15 → 1 … 16 exact; apoi fiecare treaptă = cea dinainte
/// plus a 16-a ei parte (rotunjit în jos, cel puțin 1). Numai numere întregi, deci la fel peste tot.
pub const TREPTE: [u32; 256] = fa_trepte();

/// Codul pe 8 biți al numărului `n` ≥ 1: treapta cea mai apropiată (la egalitate, cea de jos).
pub fn cod_treapta(n: u32) -> u8 {
    if n <= 16 {
        return (n.max(1) - 1) as u8;
    }
    let (mut lo, mut hi) = (15usize, 255usize);
    while lo < hi {
        let m = (lo + hi + 1) / 2;
        if TREPTE[m] <= n {
            lo = m
        } else {
            hi = m - 1
        }
    }
    if lo == 255 {
        return 255;
    }
    let (a, b) = (TREPTE[lo], TREPTE[lo + 1]);
    if n - a <= b - n {
        lo as u8
    } else {
        (lo + 1) as u8
    }
}

/// Cheia „întoarsă” a unui context (c₁ … c_k, c₁ cel mai vechi): c₁ în biții de jos, c_k în cei de sus.
/// Ordinea după ea pune copiii aceluiași părinte la rând; părintele = cheia >> 16.
#[inline]
pub fn cheie_intoarsa(ctx: &[u16]) -> u64 {
    let mut k = 0u64;
    for (j, &t) in ctx.iter().enumerate() {
        k |= (t as u64) << (16 * j);
    }
    k
}

#[derive(Default)]
struct NivelOut {
    sim: Vec<u16>,
    start: Vec<u32>,
    tot: Vec<u32>,
    fii: Vec<u32>,
    urm: Vec<u16>,
    cnt32: Vec<u32>,
    cnt8: Vec<u8>,
}

/// Scriitorul v2: primește perechile (cheie întoarsă, următorul, număr) nivel cu nivel, în ordine
/// strict crescătoare, aplică tăierile și face fișierul. Îl folosesc și `construieste2`, și `uneste`.
struct Scriitor {
    v: u32,
    k: usize,
    taieri: Taieri,
    n: u64,
    uni: Vec<u32>,
    niv: Vec<NivelOut>,
    prec: Vec<u64>,
    cur: Vec<u64>,
    copii: Vec<u32>,
    p_prec: usize,
    ord: usize,
    ctx: u64,
    perechi: Vec<(u16, u32)>,
    ultima: Option<(u64, u16)>,
}

impl Scriitor {
    fn nou(v: u32, k: usize, taieri: Taieri, uni: Vec<u32>) -> Result<Self, Eroare> {
        if v == 0 || v > 65536 || k == 0 || k > KMAX || taieri.singur_de_la > KMAX as u32 || uni.len() != v as usize {
            return Err(Eroare::Parametri);
        }
        let n = uni.iter().map(|&x| x as u64).sum();
        let mut niv = Vec::new();
        for _ in 0..k {
            niv.push(NivelOut::default());
        }
        Ok(Scriitor {
            v, k, taieri, n, uni, niv, prec: Vec::new(), cur: Vec::new(), copii: Vec::new(), p_prec: 0, ord: 0,
            ctx: 0, perechi: Vec::new(), ultima: None,
        })
    }

    fn incepe_nivel(&mut self, ord: usize) -> Result<(), Eroare> {
        self.inchide_nivel()?;
        if ord != self.ord + 1 || ord > self.k {
            return Err(Eroare::Parametri);
        }
        self.ord = ord;
        self.copii = alloc::vec![0u32; self.prec.len()];
        self.p_prec = 0;
        self.ultima = None;
        self.niv[ord - 1].start.push(0);
        Ok(())
    }

    fn pune(&mut self, rk: u64, y: u16, c: u32) -> Result<(), Eroare> {
        let lim = if self.ord == 4 { u64::MAX } else { (1u64 << (16 * self.ord)) - 1 };
        if c == 0 || y as u32 >= self.v || rk > lim || (rk & 0xffff) as u32 >= self.v {
            return Err(Eroare::Structura);
        }
        if let Some(u) = self.ultima {
            if (rk, y) <= u {
                return Err(Eroare::Structura);
            }
            if rk != u.0 {
                self.goleste_ctx()?;
            }
        }
        self.ultima = Some((rk, y));
        self.ctx = rk;
        self.perechi.push((y, c));
        Ok(())
    }

    fn goleste_ctx(&mut self) -> Result<(), Eroare> {
        if self.perechi.is_empty() {
            return Ok(());
        }
        let ord = self.ord;
        let rk = self.ctx;
        let mut p = core::mem::take(&mut self.perechi);
        let tot0: u64 = p.iter().map(|&(_, c)| c as u64).sum();
        let mut pastrez = !(self.taieri.singur_de_la > 0 && ord as u32 >= self.taieri.singur_de_la && tot0 == 1);
        let mut idx_par = 0;
        if pastrez && ord >= 2 {
            let par = rk >> 16;
            while self.p_prec < self.prec.len() && self.prec[self.p_prec] < par {
                self.p_prec += 1;
            }
            if self.p_prec < self.prec.len() && self.prec[self.p_prec] == par {
                idx_par = self.p_prec;
            } else {
                pastrez = false;
            }
        }
        if pastrez {
            let t = self.taieri;
            if t.primele > 0 && p.len() > t.primele as usize {
                // primele k după număr (descrescător), la egalitate simbolul mai mic; apoi înapoi după simbol
                p.sort_unstable_by(|a, b| b.1.cmp(&a.1).then(a.0.cmp(&b.0)));
                p.truncate(t.primele as usize);
                p.sort_unstable_by(|a, b| a.0.cmp(&b.0));
            }
            let l = &mut self.niv[ord - 1];
            let mut tot: u64 = 0;
            for &(y, c) in &p {
                l.urm.push(y);
                if t.trepte {
                    let q = cod_treapta(c);
                    l.cnt8.push(q);
                    tot += TREPTE[q as usize] as u64;
                } else {
                    l.cnt32.push(c);
                    tot += c as u64;
                }
            }
            if tot > u32::MAX as u64 || l.urm.len() > u32::MAX as usize {
                return Err(Eroare::Parametri);
            }
            l.sim.push((rk & 0xffff) as u16);
            l.start.push(l.urm.len() as u32);
            l.tot.push(tot as u32);
            if ord >= 2 {
                self.copii[idx_par] += 1;
            }
            self.cur.push(rk);
        }
        p.clear();
        self.perechi = p;
        Ok(())
    }

    fn inchide_nivel(&mut self) -> Result<(), Eroare> {
        if self.ord == 0 {
            return Ok(());
        }
        self.goleste_ctx()?;
        if self.ord >= 2 {
            let f = &mut self.niv[self.ord - 2].fii;
            f.clear();
            f.push(0);
            let mut s = 0u32;
            for &c in &self.copii {
                s += c;
                f.push(s);
            }
        }
        self.prec = core::mem::take(&mut self.cur);
        Ok(())
    }

    fn termina(mut self) -> Result<Vec<u8>, Eroare> {
        // nivelurile neatinse (șir prea scurt) rămân goale, dar cu start = [0]
        while self.ord < self.k {
            let o = self.ord + 1;
            self.incepe_nivel(o)?;
        }
        self.inchide_nivel()?;
        let k = self.k;
        // fii pentru ultimul nivel nu există; pentru nivelurile < K, dacă nivelul următor n-a avut nimic
        for ord in 1..k {
            if self.niv[ord - 1].fii.is_empty() {
                let n = self.niv[ord - 1].sim.len();
                self.niv[ord - 1].fii = alloc::vec![0u32; n + 1];
            }
        }
        let mut corp: Vec<u8> = Vec::new();
        for x in &self.uni {
            corp.extend_from_slice(&x.to_le_bytes());
        }
        corp.resize(pad8(corp.len()), 0);
        let mut nctx = [0u64; KMAX];
        let mut npair = [0u64; KMAX];
        for ord in 1..=k {
            let l = &self.niv[ord - 1];
            nctx[ord - 1] = l.sim.len() as u64;
            npair[ord - 1] = l.urm.len() as u64;
            for x in &l.sim {
                corp.extend_from_slice(&x.to_le_bytes());
            }
            corp.resize(pad8(corp.len()), 0);
            for x in &l.start {
                corp.extend_from_slice(&x.to_le_bytes());
            }
            corp.resize(pad8(corp.len()), 0);
            for x in &l.tot {
                corp.extend_from_slice(&x.to_le_bytes());
            }
            corp.resize(pad8(corp.len()), 0);
            if ord < k {
                for x in &l.fii {
                    corp.extend_from_slice(&x.to_le_bytes());
                }
                corp.resize(pad8(corp.len()), 0);
            }
            for x in &l.urm {
                corp.extend_from_slice(&x.to_le_bytes());
            }
            corp.resize(pad8(corp.len()), 0);
            if self.taieri.trepte {
                corp.extend_from_slice(&l.cnt8);
            } else {
                for x in &l.cnt32 {
                    corp.extend_from_slice(&x.to_le_bytes());
                }
            }
            corp.resize(pad8(corp.len()), 0);
        }
        let mut out: Vec<u8> = Vec::with_capacity(INCEPUT2 + corp.len());
        out.extend_from_slice(MAGIC2);
        for x in [VERSIUNE2, self.v, k as u32, self.taieri.steaguri(), self.taieri.primele, 0] {
            out.extend_from_slice(&x.to_le_bytes());
        }
        out.extend_from_slice(&self.n.to_le_bytes());
        for x in nctx.iter().chain(npair.iter()) {
            out.extend_from_slice(&x.to_le_bytes());
        }
        debug_assert_eq!(out.len(), ANTET2);
        out.extend_from_slice(&sha256(&corp));
        out.extend_from_slice(&corp);
        Ok(out)
    }
}

fn verifica_simb(simb: &[u16], v: u32, k: usize) -> Result<(), Eroare> {
    if v == 0 || v > 65536 || k == 0 || k > KMAX || simb.len() >= u32::MAX as usize {
        return Err(Eroare::Parametri);
    }
    if simb.iter().any(|&t| t as u32 >= v) {
        return Err(Eroare::Parametri);
    }
    Ok(())
}

/// Perechile (cheie întoarsă << 16 | următorul) ale nivelului `ord` pentru țintele a … b−1, sortate.
fn perechi_nivel(simb: &[u16], a: usize, b: usize, ord: usize, out: &mut Vec<u128>) {
    out.clear();
    let i0 = a.max(ord);
    if b <= i0 {
        return;
    }
    out.reserve(b - i0);
    let mut c = cheie_intoarsa(&simb[i0 - ord..i0]);
    let sus = 16 * (ord as u32 - 1);
    for i in i0..b {
        out.push(((c as u128) << 16) | simb[i] as u128);
        c = (c >> 16) | ((simb[i] as u64) << sus);
    }
    out.sort_unstable();
}

/// Construiește fișierul v2 dintr-o bucată (tot șirul în memorie).
pub fn construieste2(simb: &[u16], v: u32, k: usize, taieri: Taieri) -> Result<Vec<u8>, Eroare> {
    verifica_simb(simb, v, k)?;
    let mut uni = alloc::vec![0u32; v as usize];
    for &t in simb {
        uni[t as usize] += 1;
    }
    let mut w = Scriitor::nou(v, k, taieri, uni)?;
    let mut p: Vec<u128> = Vec::new();
    for ord in 1..=k {
        w.incepe_nivel(ord)?;
        perechi_nivel(simb, 0, simb.len(), ord, &mut p);
        let mut i = 0;
        while i < p.len() {
            let mut j = i + 1;
            while j < p.len() && p[j] == p[i] {
                j += 1;
            }
            w.pune((p[i] >> 16) as u64, (p[i] & 0xffff) as u16, (j - i) as u32)?;
            i = j;
        }
    }
    w.termina()
}

/// O felie: numărările pentru țintele a … b−1 ale șirului (contextele pot începe înainte de a).
/// Toate feliile unui șir, la rând (a₀ = 0, bᵢ = aᵢ₊₁, b_ultim = N), unite, dau tabelul întreg.
pub fn felie(simb: &[u16], a: usize, b: usize, v: u32, k: usize) -> Result<Vec<u8>, Eroare> {
    verifica_simb(simb, v, k)?;
    if a > b || b > simb.len() {
        return Err(Eroare::Parametri);
    }
    let mut corp: Vec<u8> = Vec::new();
    let mut uni = alloc::vec![0u32; v as usize];
    for &t in &simb[a..b] {
        uni[t as usize] += 1;
    }
    for x in &uni {
        corp.extend_from_slice(&x.to_le_bytes());
    }
    corp.resize(pad8(corp.len()), 0);
    let mut nrec = [0u64; KMAX];
    let mut p: Vec<u128> = Vec::new();
    for ord in 1..=k {
        perechi_nivel(simb, a, b, ord, &mut p);
        let mut i = 0;
        while i < p.len() {
            let mut j = i + 1;
            while j < p.len() && p[j] == p[i] {
                j += 1;
            }
            corp.extend_from_slice(&((p[i] >> 16) as u64).to_le_bytes());
            corp.extend_from_slice(&((p[i] & 0xffff) as u16).to_le_bytes());
            corp.extend_from_slice(&[0, 0]);
            corp.extend_from_slice(&((j - i) as u32).to_le_bytes());
            nrec[ord - 1] += 1;
            i = j;
        }
    }
    let mut out = Vec::with_capacity(INCEPUT_FELIE + corp.len());
    out.extend_from_slice(MAGIC_FELIE);
    for x in [1u32, v, k as u32, 0] {
        out.extend_from_slice(&x.to_le_bytes());
    }
    out.extend_from_slice(&(a as u64).to_le_bytes());
    out.extend_from_slice(&(b as u64).to_le_bytes());
    for x in &nrec {
        out.extend_from_slice(&x.to_le_bytes());
    }
    debug_assert_eq!(out.len(), ANTET_FELIE);
    out.extend_from_slice(&sha256(&corp));
    out.extend_from_slice(&corp);
    Ok(out)
}

/// De unde citește unirea o felie: octeți de la o poziție (un fișier pe disc, sau octeți în memorie).
pub trait Sursa {
    /// Umple `buf` cu octeții de la poziția `poz`.
    fn citeste(&mut self, poz: u64, buf: &mut [u8]) -> Result<(), Eroare>;
    /// Lungimea totală.
    fn lungime(&mut self) -> u64;
}

impl Sursa for &[u8] {
    fn citeste(&mut self, poz: u64, buf: &mut [u8]) -> Result<(), Eroare> {
        let p = poz as usize;
        if p.checked_add(buf.len()).map_or(true, |e| e > self.len()) {
            return Err(Eroare::Lungime);
        }
        buf.copy_from_slice(&self[p..p + buf.len()]);
        Ok(())
    }
    fn lungime(&mut self) -> u64 {
        self.len() as u64
    }
}

/// Câte înregistrări citește unirea deodată dintr-o felie (memoria: felii × BUC × 16 octeți).
pub const BUC: usize = 4096;

struct Cursor {
    poz: u64,
    ramase: u64,
    buf: Vec<u8>,
    i: usize,
    n: usize,
}

impl Cursor {
    fn cap<S: Sursa>(&mut self, s: &mut S) -> Result<Option<(u64, u16, u32)>, Eroare> {
        if self.i == self.n {
            if self.ramase == 0 {
                return Ok(None);
            }
            let m = (self.ramase as usize).min(BUC);
            self.buf.resize(m * REC, 0);
            s.citeste(self.poz, &mut self.buf)?;
            self.poz += (m * REC) as u64;
            self.ramase -= m as u64;
            self.i = 0;
            self.n = m;
        }
        let o = self.i * REC;
        let b = &self.buf;
        if b[o + 10] != 0 || b[o + 11] != 0 {
            return Err(Eroare::Structura);
        }
        Ok(Some((rd64(b, o), rd16(b, o + 8), rd32(b, o + 12))))
    }
}

/// Unește feliile (date la rând) într-un fișier v2, cu tăierile cerute. Memoria folosită:
/// fișierul rezultat + cheile nivelului de dinainte + câte un tampon mic pe felie (nu feliile întregi).
/// Nu verifică SHA-256 al feliilor (ar cere citirea lor de două ori); verifică ordinea și antetele.
pub fn uneste<S: Sursa>(felii: &mut [S], taieri: Taieri) -> Result<Vec<u8>, Eroare> {
    if felii.is_empty() {
        return Err(Eroare::Parametri);
    }
    let mut ante = Vec::new();
    let (mut v, mut k, mut b_prec) = (0u32, 0usize, 0u64);
    for (j, s) in felii.iter_mut().enumerate() {
        let mut h = [0u8; ANTET_FELIE];
        s.citeste(0, &mut h)?;
        if &h[..8] != MAGIC_FELIE || rd32(&h, 8) != 1 || rd32(&h, 20) != 0 {
            return Err(Eroare::Semnatura);
        }
        let (vv, kk) = (rd32(&h, 12), rd32(&h, 16) as usize);
        if j == 0 {
            v = vv;
            k = kk;
            if v == 0 || v > 65536 || k == 0 || k > KMAX {
                return Err(Eroare::Structura);
            }
        } else if vv != v || kk != k {
            return Err(Eroare::Structura);
        }
        let (a, b) = (rd64(&h, 24), rd64(&h, 32));
        if a != b_prec || b < a {
            return Err(Eroare::Structura);
        }
        b_prec = b;
        let mut nrec = [0u64; KMAX];
        let mut lung = (INCEPUT_FELIE + pad8(4 * v as usize)) as u64;
        for o in 0..KMAX {
            nrec[o] = rd64(&h, 40 + 8 * o);
            if o >= k && nrec[o] != 0 {
                return Err(Eroare::Structura);
            }
            lung += nrec[o] * REC as u64;
        }
        if lung != s.lungime() {
            return Err(Eroare::Lungime);
        }
        ante.push(nrec);
    }
    // unigramele: suma feliilor
    let mut uni = alloc::vec![0u32; v as usize];
    let mut bu = alloc::vec![0u8; 4 * v as usize];
    for s in felii.iter_mut() {
        s.citeste(INCEPUT_FELIE as u64, &mut bu)?;
        for y in 0..v as usize {
            uni[y] = uni[y].checked_add(rd32(&bu, 4 * y)).ok_or(Eroare::Parametri)?;
        }
    }
    let n: u64 = uni.iter().map(|&x| x as u64).sum();
    if n != b_prec {
        return Err(Eroare::Structura);
    }
    let mut w = Scriitor::nou(v, k, taieri, uni)?;
    let baza = (INCEPUT_FELIE + pad8(4 * v as usize)) as u64;
    let mut inceput: Vec<u64> = alloc::vec![baza; felii.len()];
    for ord in 1..=k {
        w.incepe_nivel(ord)?;
        let mut cur: Vec<Cursor> = Vec::new();
        for j in 0..felii.len() {
            cur.push(Cursor { poz: inceput[j], ramase: ante[j][ord - 1], buf: Vec::new(), i: 0, n: 0 });
            inceput[j] += ante[j][ord - 1] * REC as u64;
        }
        let mut cap: Vec<Option<(u64, u16, u32)>> = Vec::new();
        for (j, c) in cur.iter_mut().enumerate() {
            cap.push(c.cap(&mut felii[j])?);
        }
        loop {
            // cea mai mică pereche dintre capetele feliilor; numerele egale se adună
            let mut min: Option<(u64, u16)> = None;
            for x in cap.iter().flatten() {
                let p = (x.0, x.1);
                if min.map_or(true, |m| p < m) {
                    min = Some(p);
                }
            }
            let m = match min {
                None => break,
                Some(m) => m,
            };
            let mut s: u64 = 0;
            for j in 0..cur.len() {
                if let Some(x) = cap[j] {
                    if (x.0, x.1) == m {
                        s += x.2 as u64;
                        cur[j].i += 1;
                        let urm = cur[j].cap(&mut felii[j])?;
                        if let Some(u) = urm {
                            if (u.0, u.1) <= m {
                                return Err(Eroare::Structura);
                            }
                        }
                        cap[j] = urm;
                    }
                }
            }
            if s > u32::MAX as u64 {
                return Err(Eroare::Parametri);
            }
            w.pune(m.0, m.1, s as u32)?;
        }
    }
    w.termina()
}

#[derive(Clone, Copy, Default, Debug)]
struct Nivel2 {
    nctx: usize,
    sim: usize,
    start: usize,
    tot: usize,
    fii: usize,
    urm: usize,
    cnt: usize,
}

/// Tabelul v2 deschis peste octeții fișierului (fără copiere).
#[derive(Clone, Copy, Debug)]
pub struct Tabel2<'a> {
    d: &'a [u8],
    v: usize,
    k: usize,
    n: u64,
    trepte: bool,
    taieri: Taieri,
    niv: [Nivel2; KMAX],
}

impl<'a> Tabel2<'a> {
    /// Deschide fișierul v2 și îi verifică structura (fără SHA-256; pentru ea: `deschide_verificat`).
    pub fn deschide(d: &'a [u8]) -> Result<Self, Eroare> {
        if d.len() < INCEPUT2 || &d[..8] != MAGIC2 || rd32(d, 8) != VERSIUNE2 {
            return Err(Eroare::Semnatura);
        }
        let v = rd32(d, 12) as usize;
        let k = rd32(d, 16) as usize;
        let st = rd32(d, 20);
        let primele = rd32(d, 24);
        let n = rd64(d, 32);
        if v == 0 || v > 65536 || k == 0 || k > KMAX || rd32(d, 28) != 0 || (st & !15) != 0 || (st & 7) > KMAX as u32 {
            return Err(Eroare::Structura);
        }
        let taieri = Taieri { singur_de_la: st & 7, primele, trepte: st & 8 != 0 };
        let mut niv = [Nivel2::default(); KMAX];
        let mut p = INCEPUT2 + pad8(4 * v);
        for ord in 0..KMAX {
            let nc = rd64(d, 40 + 8 * ord);
            let np = rd64(d, 72 + 8 * ord);
            if ord >= k {
                if nc != 0 || np != 0 {
                    return Err(Eroare::Structura);
                }
                continue;
            }
            if nc > u32::MAX as u64 || np > u32::MAX as u64 || nc > np {
                return Err(Eroare::Structura);
            }
            let (nc, np) = (nc as usize, np as usize);
            let l = &mut niv[ord];
            l.nctx = nc;
            l.sim = p;
            p += pad8(2 * nc);
            l.start = p;
            p += pad8(4 * (nc + 1));
            l.tot = p;
            p += pad8(4 * nc);
            if ord + 1 < k {
                l.fii = p;
                p += pad8(4 * (nc + 1));
            }
            l.urm = p;
            p += pad8(2 * np);
            l.cnt = p;
            p += pad8(if taieri.trepte { np } else { 4 * np });
            if p > d.len() {
                return Err(Eroare::Lungime);
            }
        }
        if p != d.len() {
            return Err(Eroare::Lungime);
        }
        let t = Tabel2 { d, v, k, n, trepte: taieri.trepte, taieri, niv };
        t.verifica_structura()?;
        Ok(t)
    }

    /// Ca `deschide`, plus verificarea sumei SHA-256 a conținutului.
    pub fn deschide_verificat(d: &'a [u8]) -> Result<Self, Eroare> {
        let t = Self::deschide(d)?;
        if sha256(&d[INCEPUT2..]) != d[ANTET2..INCEPUT2] {
            return Err(Eroare::Sha);
        }
        Ok(t)
    }

    fn verifica_structura(&self) -> Result<(), Eroare> {
        let d = self.d;
        let mut s: u64 = 0;
        for y in 0..self.v {
            s += rd32(d, INCEPUT2 + 4 * y) as u64;
        }
        if s != self.n {
            return Err(Eroare::Structura);
        }
        for ord in 0..self.k {
            let l = &self.niv[ord];
            let np = rd64(d, 72 + 8 * ord) as usize;
            if rd32(d, l.start) != 0 || rd32(d, l.start + 4 * l.nctx) as usize != np {
                return Err(Eroare::Structura);
            }
            // simbolurile contextelor: < V și strict crescătoare între copiii aceluiași părinte
            if ord == 0 {
                for j in 0..l.nctx {
                    let x = rd16(d, l.sim + 2 * j) as usize;
                    if x >= self.v || (j > 0 && x <= rd16(d, l.sim + 2 * (j - 1)) as usize) {
                        return Err(Eroare::Structura);
                    }
                }
            } else {
                let pl = &self.niv[ord - 1];
                if rd32(d, pl.fii) != 0 || rd32(d, pl.fii + 4 * pl.nctx) as usize != l.nctx {
                    return Err(Eroare::Structura);
                }
                for j in 0..pl.nctx {
                    let (a, b) = (rd32(d, pl.fii + 4 * j) as usize, rd32(d, pl.fii + 4 * j + 4) as usize);
                    if a > b || b > l.nctx {
                        return Err(Eroare::Structura);
                    }
                    for i in a..b {
                        let x = rd16(d, l.sim + 2 * i) as usize;
                        if x >= self.v || (i > a && x <= rd16(d, l.sim + 2 * (i - 1)) as usize) {
                            return Err(Eroare::Structura);
                        }
                    }
                }
            }
            for j in 0..l.nctx {
                let (a, b) = (rd32(d, l.start + 4 * j) as usize, rd32(d, l.start + 4 * j + 4) as usize);
                if a >= b || b > np {
                    return Err(Eroare::Structura);
                }
                if self.taieri.primele > 0 && b - a > self.taieri.primele as usize {
                    return Err(Eroare::Structura);
                }
                let mut t: u64 = 0;
                for i in a..b {
                    let y = rd16(d, l.urm + 2 * i) as usize;
                    if y >= self.v || (i > a && y <= rd16(d, l.urm + 2 * (i - 1)) as usize) {
                        return Err(Eroare::Structura);
                    }
                    let c = self.cnt_la(l, i);
                    if c == 0 {
                        return Err(Eroare::Structura);
                    }
                    t += c as u64;
                }
                if t != rd32(d, l.tot + 4 * j) as u64 {
                    return Err(Eroare::Structura);
                }
            }
        }
        Ok(())
    }

    #[inline]
    fn cnt_la(&self, l: &Nivel2, i: usize) -> u32 {
        if self.trepte {
            TREPTE[self.d[l.cnt + i] as usize]
        } else {
            rd32(self.d, l.cnt + 4 * i)
        }
    }

    /// Mărimea vocabularului.
    pub fn v(&self) -> usize {
        self.v
    }
    /// Cel mai lung context.
    pub fn k(&self) -> usize {
        self.k
    }
    /// Câte simboluri au fost numărate.
    pub fn n(&self) -> u64 {
        self.n
    }
    /// Tăierile cu care a fost făcut.
    pub fn taieri(&self) -> Taieri {
        self.taieri
    }
    /// Câte contexte și câte perechi are nivelul `ord` (1 … K).
    pub fn marime_nivel(&self, ord: usize) -> (u64, u64) {
        (rd64(self.d, 40 + 8 * (ord - 1)), rd64(self.d, 72 + 8 * (ord - 1)))
    }

    /// Caută copilul cu simbolul `x` între copiii a … b−1 de la nivelul `ord` (0-bazat).
    #[inline]
    fn copil(&self, ord: usize, a: usize, b: usize, x: u16) -> Option<usize> {
        let l = &self.niv[ord];
        let (mut lo, mut hi) = (a, b);
        while lo < hi {
            let m = (lo + hi) / 2;
            let s = rd16(self.d, l.sim + 2 * m);
            if s < x {
                lo = m + 1;
            } else if s > x {
                hi = m;
            } else {
                return Some(m);
            }
        }
        None
    }

    /// Mergând în arbore: indicii contextelor de lungime 1, 2, … găsite pentru ultimele simboluri din `ctx`.
    /// Întoarce câte s-au găsit; `idx[o]` = indicele la nivelul o (0-bazat).
    #[inline]
    fn drum(&self, ctx: &[u16], idx: &mut [usize; KMAX]) -> usize {
        let mut a = 0usize;
        let mut b = self.niv[0].nctx;
        let mut g = 0;
        for ord in 0..self.k {
            if ctx.len() < ord + 1 {
                break;
            }
            match self.copil(ord, a, b, ctx[ctx.len() - 1 - ord]) {
                None => break,
                Some(j) => {
                    idx[ord] = j;
                    g = ord + 1;
                    if ord + 1 < self.k {
                        let l = &self.niv[ord];
                        a = rd32(self.d, l.fii + 4 * j) as usize;
                        b = rd32(self.d, l.fii + 4 * j + 4) as usize;
                    }
                }
            }
        }
        g
    }

    /// Lungimea celui mai lung context găsit (0 … K).
    pub fn lungime(&self, ctx: &[u16]) -> usize {
        let mut idx = [0usize; KMAX];
        self.drum(ctx, &mut idx)
    }

    #[inline]
    fn numar(&self, ord: usize, j: usize, y: u16) -> (u32, u32) {
        let l = &self.niv[ord];
        let a = rd32(self.d, l.start + 4 * j) as usize;
        let b = rd32(self.d, l.start + 4 * j + 4) as usize;
        let t = rd32(self.d, l.tot + 4 * j);
        let (mut lo, mut hi) = (a, b);
        while lo < hi {
            let m = (lo + hi) / 2;
            let x = rd16(self.d, l.urm + 2 * m);
            if x < y {
                lo = m + 1;
            } else if x > y {
                hi = m;
            } else {
                return (self.cnt_la(l, m), t);
            }
        }
        (0, t)
    }

    /// p(y | ultimele cel mult K simboluri din `ctx`): aceeași formulă ca v1 (`Tabel::prob`), cu
    /// numărătorile păstrate (după tăieri) și totalul = suma lor.
    pub fn prob(&self, ctx: &[u16], y: u16, alfa: f64) -> f64 {
        let mut idx = [0usize; KMAX];
        let g = self.drum(ctx, &mut idx);
        let mut p = 1.0 / self.v as f64;
        p = (rd32(self.d, INCEPUT2 + 4 * y as usize) as f64 + alfa * p) / (self.n as f64 + alfa);
        for ord in 0..g {
            let (c, t) = self.numar(ord, idx[ord], y);
            p = (c as f64 + alfa * p) / (t as f64 + alfa);
        }
        p
    }

    /// Toată distribuția (V numere); fiecare `out[y]` e identic la bit cu `prob(ctx, y, alfa)`.
    pub fn distributie(&self, ctx: &[u16], alfa: f64, out: &mut [f64]) {
        assert_eq!(out.len(), self.v);
        let d = self.d;
        let mut idx = [0usize; KMAX];
        let g = self.drum(ctx, &mut idx);
        let p0 = 1.0 / self.v as f64;
        let nn = self.n as f64 + alfa;
        for (y, o) in out.iter_mut().enumerate() {
            *o = (rd32(d, INCEPUT2 + 4 * y) as f64 + alfa * p0) / nn;
        }
        for ord in 0..g {
            let l = &self.niv[ord];
            let j = idx[ord];
            let a = rd32(d, l.start + 4 * j) as usize;
            let b = rd32(d, l.start + 4 * j + 4) as usize;
            let tt = rd32(d, l.tot + 4 * j) as f64 + alfa;
            let mut ui = a;
            let mut uy = if a < b { rd16(d, l.urm + 2 * a) as usize } else { usize::MAX };
            for (y, o) in out.iter_mut().enumerate() {
                if y == uy {
                    let c = self.cnt_la(l, ui) as f64;
                    *o = (c + alfa * *o) / tt;
                    ui += 1;
                    uy = if ui < b { rd16(d, l.urm + 2 * ui) as usize } else { usize::MAX };
                } else {
                    *o = (alfa * *o) / tt;
                }
            }
        }
    }
}
