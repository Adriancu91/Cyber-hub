//! Literele și cuvintele (REGULI-CURATARE.md §0). Definiția e scrisă cu intervale fixe, ca să nu depindă de tabelele
//! Unicode ale cuiva: un „cuvânt” e o bucată cât mai lungă de litere.

use alloc::vec::Vec;

pub fn e_litera(c: char) -> bool {
    let o = c as u32;
    c.is_ascii_alphabetic()
        || o == 0xAA
        || o == 0xB5
        || o == 0xBA
        || (0xC0..=0xD6).contains(&o)
        || (0xD8..=0xF6).contains(&o)
        || (0xF8..=0x24F).contains(&o)
        || (0x300..=0x36F).contains(&o)
        || (0x370..=0x3FF).contains(&o)
        || (0x400..=0x52F).contains(&o)
        || (0x1E00..=0x1EFF).contains(&o)
}

/// Diacriticele alfabetului românesc (cu virgulă și cu sedilă).
pub const RO_DIA: &str = "ăâîșțşţĂÂÎȘȚŞŢ";
/// Semnele numai românești (î și â sunt și în alte limbi).
pub const SEMN_RO: &str = "ăĂțȚţŢșȘ";
/// Semnele numai turcești (și azere, tătare).
pub const SEMN_TR: &str = "ğĞıİ";
/// Islandeză, feroeză, engleză veche.
pub const SEMN_IS: &str = "ðÐæÆ";
/// Portugheză (sigur).
pub const SEMN_PT: &str = "õÕ";
/// Portugheză, dar și alte limbi.
pub const SEMN_PT_SLAB: &str = "çÇêÊôÔáÁóÓúÚíÍéÉàÀ";
/// Semnul că textul e românesc (cu â și î).
pub const SEMN_RO2: &str = "ăĂțȚţŢșȘâîÂÎ";
/// Ce dă de obicei UTF-8 românesc citit greșit.
pub const TARE_UTF8: &str = "ăâîșțşţĂÂÎȘȚŞŢ„”“’‘–—…«»€";

pub fn in_set(c: char, s: &str) -> bool {
    s.chars().any(|x| x == c)
}

pub fn e_romana(c: char) -> bool {
    c.is_ascii_alphabetic() || in_set(c, RO_DIA)
}

pub fn numara(t: &[char], s: &str) -> usize {
    t.iter().filter(|&&c| in_set(c, s)).count()
}

/// Cuvintele: perechi (început, sfârșit) în semne.
pub fn cuvinte(t: &[char]) -> Vec<(usize, usize)> {
    let mut r = Vec::new();
    let mut i = 0;
    let n = t.len();
    while i < n {
        if e_litera(t[i]) {
            let mut j = i;
            while j < n && e_litera(t[j]) {
                j += 1;
            }
            r.push((i, j));
            i = j;
        } else {
            i += 1;
        }
    }
    r
}
