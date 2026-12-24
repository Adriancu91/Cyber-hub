//! `parquet`: cititorul nostru de fișiere Apache Parquet, doar cât trebuie pentru coloanele text ale copiei W2
//! (`wikimedia/wikipedia` `20231101.ro`): `id`, `title` (runda a douăsprezecea; FORMAT.md §32).
//!
//! Scris de noi după specificația publică a formatului (Apache Parquet „File Format”, „Encodings”, `parquet.thrift`),
//! a protocolului Thrift „compact” și a formatului Snappy („format_description.txt”); fără cod luat de nicăieri.
//! Ce știe: metadatele de la coada fișierului (Thrift compact), grupurile de rânduri, paginile de dicționar (PLAIN) și de
//! date v1 / v2, valorile PLAIN și RLE_DICTIONARY / PLAIN_DICTIONARY, nivelurile de definiție (coloane `optional`, fără
//! repetare), dezarhivarea Snappy sau nimic. Ce nu știe (și refuză cu mesaj): alte arhivări (gzip, zstd, …), coloane
//! repetate / imbricate, alte tipuri decât BYTE_ARRAY, valori lipsă (null).
//! Fără `std`, fără dependențe.

use alloc::format;
use alloc::string::String;
use alloc::vec::Vec;

/// O valoare Thrift „compact”, citită fără schemă.
#[derive(Clone, Debug, PartialEq)]
pub enum T<'a> {
    Bool(bool),
    Int(i64),
    Dublu(u64),
    Bin(&'a [u8]),
    Lista(Vec<T<'a>>),
    Struct(Vec<(i16, T<'a>)>),
    Map(Vec<(T<'a>, T<'a>)>),
}

impl<'a> T<'a> {
    /// Câmpul cu numărul `id` al unei structuri.
    pub fn camp(&self, id: i16) -> Option<&T<'a>> {
        match self {
            T::Struct(c) => c.iter().find(|(i, _)| *i == id).map(|(_, v)| v),
            _ => None,
        }
    }
    pub fn int(&self) -> Option<i64> {
        match self {
            T::Int(x) => Some(*x),
            _ => None,
        }
    }
    pub fn bin(&self) -> Option<&'a [u8]> {
        match self {
            T::Bin(b) => Some(b),
            _ => None,
        }
    }
    pub fn lista(&self) -> Option<&[T<'a>]> {
        match self {
            T::Lista(l) => Some(l),
            _ => None,
        }
    }
}

struct Cititor<'a> {
    d: &'a [u8],
    p: usize,
}

const ADANCIME_MAX: u32 = 64;

impl<'a> Cititor<'a> {
    fn octet(&mut self) -> Result<u8, String> {
        let b = *self.d.get(self.p).ok_or("Thrift: datele se termină")?;
        self.p += 1;
        Ok(b)
    }
    fn varint(&mut self) -> Result<u64, String> {
        let mut v = 0u64;
        for i in 0..10 {
            let b = self.octet()?;
            v |= ((b & 0x7f) as u64) << (7 * i);
            if b & 0x80 == 0 {
                return Ok(v);
            }
        }
        Err(String::from("Thrift: varint prea lung"))
    }
    fn zigzag(&mut self) -> Result<i64, String> {
        let v = self.varint()?;
        Ok(((v >> 1) as i64) ^ -((v & 1) as i64))
    }
    fn valoare(&mut self, tip: u8, ad: u32) -> Result<T<'a>, String> {
        if ad > ADANCIME_MAX {
            return Err(String::from("Thrift: structuri prea adânci"));
        }
        Ok(match tip {
            1 => T::Bool(true),
            2 => T::Bool(false),
            3 => T::Int(self.octet()? as i8 as i64),
            4 | 5 | 6 => T::Int(self.zigzag()?),
            7 => {
                let b = self.d.get(self.p..self.p + 8).ok_or("Thrift: datele se termină")?;
                self.p += 8;
                T::Dublu(u64::from_le_bytes(b.try_into().unwrap()))
            }
            8 => {
                let n = self.varint()? as usize;
                let b = self.d.get(self.p..self.p.checked_add(n).ok_or("Thrift: lungime")?).ok_or("Thrift: datele se termină")?;
                self.p += n;
                T::Bin(b)
            }
            9 | 10 => {
                let h = self.octet()?;
                let mut n = (h >> 4) as u64;
                if n == 15 {
                    n = self.varint()?;
                }
                let et = h & 0x0f;
                let mut l = Vec::new();
                for _ in 0..n {
                    l.push(if et == 1 || et == 2 { T::Bool(self.octet()? == 1) } else { self.valoare(et, ad + 1)? });
                }
                T::Lista(l)
            }
            11 => {
                let n = self.varint()?;
                let mut m = Vec::new();
                if n > 0 {
                    let kv = self.octet()?;
                    for _ in 0..n {
                        let k = self.valoare(kv >> 4, ad + 1)?;
                        let v = self.valoare(kv & 0x0f, ad + 1)?;
                        m.push((k, v));
                    }
                }
                T::Map(m)
            }
            12 => self.structura(ad + 1)?,
            _ => return Err(format!("Thrift: tip necunoscut {}", tip)),
        })
    }
    fn structura(&mut self, ad: u32) -> Result<T<'a>, String> {
        let mut c = Vec::new();
        let mut ultim: i16 = 0;
        loop {
            let h = self.octet()?;
            if h == 0 {
                return Ok(T::Struct(c));
            }
            let delta = (h >> 4) as i16;
            let id = if delta == 0 { self.zigzag()? as i16 } else { ultim.wrapping_add(delta) };
            ultim = id;
            let v = self.valoare(h & 0x0f, ad)?;
            c.push((id, v));
        }
    }
}

/// O structură Thrift compact de la începutul lui `d`; întoarce și câți octeți a citit.
pub fn thrift(d: &[u8]) -> Result<(T<'_>, usize), String> {
    let mut c = Cititor { d, p: 0 };
    let t = c.structura(0)?;
    Ok((t, c.p))
}

/// Dezarhivarea Snappy (formatul „brut”, fără cadre).
pub fn snappy(d: &[u8]) -> Result<Vec<u8>, String> {
    let mut c = Cititor { d, p: 0 };
    let n = c.varint().map_err(|_| String::from("Snappy: lungimea"))? as usize;
    let mut o: Vec<u8> = Vec::with_capacity(n);
    let mut p = c.p;
    let rd = |p: usize, k: usize| -> Result<usize, String> {
        let b = d.get(p..p + k).ok_or("Snappy: datele se termină")?;
        let mut x = 0usize;
        for (i, &v) in b.iter().enumerate() {
            x |= (v as usize) << (8 * i);
        }
        Ok(x)
    };
    while p < d.len() {
        let tag = d[p];
        p += 1;
        let (len, off) = match tag & 3 {
            0 => {
                let mut l = (tag >> 2) as usize;
                if l >= 60 {
                    let k = l - 59;
                    l = rd(p, k)?;
                    p += k;
                }
                let l = l + 1;
                let b = d.get(p..p + l).ok_or("Snappy: literal trunchiat")?;
                o.extend_from_slice(b);
                p += l;
                continue;
            }
            1 => {
                let x = rd(p, 1)?;
                p += 1;
                (4 + ((tag >> 2) & 7) as usize, (((tag >> 5) as usize) << 8) | x)
            }
            2 => {
                let x = rd(p, 2)?;
                p += 2;
                ((tag >> 2) as usize + 1, x)
            }
            _ => {
                let x = rd(p, 4)?;
                p += 4;
                ((tag >> 2) as usize + 1, x)
            }
        };
        if off == 0 || off > o.len() {
            return Err(String::from("Snappy: copie din afara datelor"));
        }
        let s = o.len() - off;
        for i in 0..len {
            let b = o[s + i];
            o.push(b);
        }
        if o.len() > n {
            return Err(String::from("Snappy: mai mult decât lungimea anunțată"));
        }
    }
    if o.len() != n {
        return Err(format!("Snappy: {} octeți, anunțați {}", o.len(), n));
    }
    Ok(o)
}

/// Codarea hibridă RLE / bit-packed: `n` valori de `bw` biți.
pub fn rle_hibrid(d: &[u8], bw: u32, n: usize) -> Result<Vec<u32>, String> {
    if bw > 32 {
        return Err(String::from("RLE: lățime peste 32 de biți"));
    }
    let mut c = Cititor { d, p: 0 };
    let mut o = Vec::with_capacity(n);
    let lat = bw.div_ceil(8) as usize;
    while o.len() < n {
        let h = c.varint()?;
        if h & 1 == 0 {
            let cnt = (h >> 1) as usize;
            let b = d.get(c.p..c.p + lat).ok_or("RLE: datele se termină")?;
            c.p += lat;
            let mut v = 0u32;
            for (i, &x) in b.iter().enumerate() {
                v |= (x as u32) << (8 * i);
            }
            for _ in 0..cnt.min(n - o.len()) {
                o.push(v);
            }
        } else {
            let grupe = (h >> 1) as usize;
            let octeti = grupe * bw as usize;
            let b = d.get(c.p..c.p + octeti).ok_or("RLE: bit-packed trunchiat")?;
            c.p += octeti;
            for i in 0..grupe * 8 {
                if o.len() == n {
                    break;
                }
                let mut v = 0u32;
                for j in 0..bw as usize {
                    let bit = i * bw as usize + j;
                    if b[bit / 8] >> (bit % 8) & 1 == 1 {
                        v |= 1 << j;
                    }
                }
                o.push(v);
            }
        }
    }
    Ok(o)
}

fn camp_int(t: &T, id: i16, ce: &str) -> Result<i64, String> {
    t.camp(id).and_then(|x| x.int()).ok_or_else(|| format!("parquet: lipsește {}", ce))
}

/// Valorile BYTE_ARRAY PLAIN: `n` bucăți de (lungime u32 LE, octeți).
fn plain_bin(d: &[u8], n: usize) -> Result<Vec<&[u8]>, String> {
    let mut o = Vec::with_capacity(n);
    let mut p = 0usize;
    for _ in 0..n {
        let l = d.get(p..p + 4).map(|b| u32::from_le_bytes(b.try_into().unwrap()) as usize).ok_or("PLAIN: trunchiat")?;
        p += 4;
        o.push(d.get(p..p + l).ok_or("PLAIN: trunchiat")?);
        p += l;
    }
    Ok(o)
}

/// Metadatele fișierului (Thrift `FileMetaData`) și unde încep.
pub fn metadate(f: &[u8]) -> Result<T<'_>, String> {
    if f.len() < 12 || &f[..4] != b"PAR1" || &f[f.len() - 4..] != b"PAR1" {
        return Err(String::from("nu e un fișier parquet (PAR1)"));
    }
    let l = u32::from_le_bytes(f[f.len() - 8..f.len() - 4].try_into().unwrap()) as usize;
    let st = f.len().checked_sub(8 + l).filter(|&s| s >= 4).ok_or("parquet: lungimea metadatelor")?;
    Ok(thrift(&f[st..f.len() - 8])?.0)
}

/// Numărul de rânduri și numele coloanelor (frunzele schemei, în ordine).
pub fn coloane(f: &[u8]) -> Result<(u64, Vec<String>), String> {
    let m = metadate(f)?;
    let rows = camp_int(&m, 3, "num_rows")? as u64;
    let mut nume = Vec::new();
    for s in m.camp(2).and_then(|x| x.lista()).ok_or("parquet: lipsește schema")?.iter().skip(1) {
        if s.camp(5).and_then(|x| x.int()).unwrap_or(0) == 0 {
            let n = s.camp(4).and_then(|x| x.bin()).ok_or("parquet: coloană fără nume")?;
            nume.push(String::from(core::str::from_utf8(n).map_err(|_| String::from("parquet: nume nu e UTF-8"))?));
        }
    }
    Ok((rows, nume))
}

/// Toate valorile coloanei text (BYTE_ARRAY, `optional` sau `required`, neimbricată) cu numele dat, în ordinea rândurilor.
pub fn coloana_text<'f>(f: &'f [u8], nume: &str) -> Result<Vec<Vec<u8>>, String> {
    let m = metadate(f)?;
    // schema: frunza cu numele cerut, direct sub rădăcină
    let schema = m.camp(2).and_then(|x| x.lista()).ok_or("parquet: lipsește schema")?;
    let mut max_def = None;
    for s in schema.iter().skip(1) {
        if s.camp(4).and_then(|x| x.bin()) == Some(nume.as_bytes()) {
            if s.camp(5).and_then(|x| x.int()).unwrap_or(0) != 0 {
                return Err(format!("parquet: {} nu e o coloană simplă", nume));
            }
            if s.camp(1).and_then(|x| x.int()) != Some(6) {
                return Err(format!("parquet: {} nu e BYTE_ARRAY", nume));
            }
            max_def = Some(match s.camp(3).and_then(|x| x.int()).unwrap_or(0) {
                0 => 0u32,
                1 => 1,
                _ => return Err(format!("parquet: {} e repetată (nu știu)", nume)),
            });
        }
    }
    let max_def = max_def.ok_or_else(|| format!("parquet: nu există coloana {}", nume))?;
    let mut out: Vec<Vec<u8>> = Vec::new();
    for rg in m.camp(4).and_then(|x| x.lista()).ok_or("parquet: lipsesc grupurile de rânduri")? {
        let cols = rg.camp(1).and_then(|x| x.lista()).ok_or("parquet: grup fără coloane")?;
        let cm = cols.iter().filter_map(|c| c.camp(3)).find(|md| {
            md.camp(3).and_then(|x| x.lista()).map_or(false, |p| p.len() == 1 && p[0].bin() == Some(nume.as_bytes()))
        }).ok_or_else(|| format!("parquet: grup fără coloana {}", nume))?;
        let codec = camp_int(cm, 4, "codec")?;
        if codec != 0 && codec != 1 {
            return Err(format!("parquet: arhivarea {} nu e cunoscută (doar nimic / Snappy)", codec));
        }
        let total = camp_int(cm, 5, "num_values")? as usize;
        let mut poz = camp_int(cm, 9, "data_page_offset")? as usize;
        if let Some(dp) = cm.camp(11).and_then(|x| x.int()) {
            if dp > 0 {
                poz = poz.min(dp as usize);
            }
        }
        let mut dict: Vec<Vec<u8>> = Vec::new();
        let mut citite = 0usize;
        while citite < total {
            let (ph, l) = thrift(f.get(poz..).ok_or("parquet: pagină în afara fișierului")?)?;
            poz += l;
            let tip = camp_int(&ph, 1, "tipul paginii")?;
            let necomp = camp_int(&ph, 2, "uncompressed_page_size")? as usize;
            let comp = camp_int(&ph, 3, "compressed_page_size")? as usize;
            let brut = f.get(poz..poz + comp).ok_or("parquet: pagină trunchiată")?;
            poz += comp;
            let desf = |b: &[u8], n: usize| -> Result<Vec<u8>, String> {
                let o = if codec == 1 { snappy(b)? } else { b.to_vec() };
                if o.len() != n {
                    return Err(String::from("parquet: mărimea paginii desfăcute"));
                }
                Ok(o)
            };
            match tip {
                2 => {
                    let dh = ph.camp(7).ok_or("parquet: pagină de dicționar fără antet")?;
                    let n = camp_int(dh, 1, "num_values (dicționar)")? as usize;
                    let enc = dh.camp(2).and_then(|x| x.int()).unwrap_or(0);
                    if enc != 0 && enc != 2 {
                        return Err(format!("parquet: dicționar codat {}", enc));
                    }
                    let d = desf(brut, necomp)?;
                    dict = plain_bin(&d, n)?.into_iter().map(|x| x.to_vec()).collect();
                }
                0 | 3 => {
                    let (n, enc, def, val) = if tip == 0 {
                        let dh = ph.camp(5).ok_or("parquet: pagină de date fără antet")?;
                        let n = camp_int(dh, 1, "num_values")? as usize;
                        let enc = camp_int(dh, 2, "encoding")?;
                        let d = desf(brut, necomp)?;
                        let (def, rest) = if max_def == 0 {
                            (alloc::vec![0u32; n], d)
                        } else {
                            let dl = d.get(..4).map(|b| u32::from_le_bytes(b.try_into().unwrap()) as usize).ok_or("parquet: nivelurile")?;
                            let lv = rle_hibrid(d.get(4..4 + dl).ok_or("parquet: nivelurile")?, 1, n)?;
                            (lv, d[4 + dl..].to_vec())
                        };
                        (n, enc, def, rest)
                    } else {
                        let dh = ph.camp(8).ok_or("parquet: pagină v2 fără antet")?;
                        let n = camp_int(dh, 1, "num_values")? as usize;
                        let enc = camp_int(dh, 4, "encoding")?;
                        let dl = camp_int(dh, 5, "definition_levels_byte_length")? as usize;
                        let rl = camp_int(dh, 6, "repetition_levels_byte_length")? as usize;
                        if rl != 0 {
                            return Err(String::from("parquet: niveluri de repetare (nu știu)"));
                        }
                        let comprimat = !matches!(dh.camp(7), Some(T::Bool(false)));
                        let lv = if max_def == 0 { alloc::vec![0u32; n] } else {
                            rle_hibrid(brut.get(..dl).ok_or("parquet: nivelurile")?, 1, n)?
                        };
                        let rest = brut.get(dl..).ok_or("parquet: nivelurile")?;
                        let v = if comprimat { desf(rest, necomp - dl)? } else { rest.to_vec() };
                        (n, enc, lv, v)
                    };
                    let prezente = def.iter().filter(|&&x| x == max_def).count();
                    if prezente != n {
                        return Err(format!("parquet: {} valori lipsă în coloana {} (nu le scriu)", n - prezente, nume));
                    }
                    match enc {
                        0 => out.extend(plain_bin(&val, n)?.into_iter().map(|x| x.to_vec())),
                        2 | 8 => {
                            let bw = *val.first().ok_or("parquet: lățimea indicilor")? as u32;
                            for i in rle_hibrid(&val[1..], bw, n)? {
                                out.push(dict.get(i as usize).ok_or("parquet: index în afara dicționarului")?.clone());
                            }
                        }
                        e => return Err(format!("parquet: codarea valorilor {} nu e cunoscută", e)),
                    }
                    citite += n;
                }
                _ => {} // paginile de index: sărite
            }
        }
    }
    Ok(out)
}
