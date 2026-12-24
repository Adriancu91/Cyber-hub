"""Proba de mutație: pune pe rând câte o greșeală în crate (într-o copie) și vede dacă testele o prind.
Rulare (din curatare/): python3 -I unelte/mutatii.py DOSAR_DE_LUCRU"""
import os, shutil, subprocess, sys
M = [
    ("src/cod.rs", "if t.first() == Some(&'\\u{FEFF}')", "if t.last() == Some(&'\\u{FEFF}')", "BOM oriunde la capăt"),
    ("src/cod.rs", "        0xC2..=0xDF => 1,", "        0xC0..=0xDF => 1,", "C0/C1 primite ca început de secvență"),
    ("src/cod.rs", "        0xE0 => (0xA0, 0xBF),", "        0xE0 => (0x80, 0xBF),", "forme prea lungi primite"),
    ("src/cod.rs", "    let motiv = if u == 0 {", "    let motiv = if u == usize::MAX {", "fără cerința semnelor sigure"),
    ("src/cod.rs", "    } else if semne_latin2(t) > u {", "    } else if semne_latin2(t) >= u {", "> devine >="),
    ("src/cod.rs", "                p.amb.push(Ambiguu { poz: i, lung: 1, motiv: \"semn de control C1 fără pereche în cp1252\" });", "", "C1 nedefinit uitat"),
    ("src/cod.rs", "(w.len() == 2 && (w[0] == 'n' || w[0] == 'N') && (w[1] == 'º' || w[1] == 'ª'))", "(w.len() == 2 && (w[1] == 'º' || w[1] == 'ª'))", "aº ambiguu"),
    ("src/cod.rs", "    let islandez = t.iter().any(|&c| in_set(c, SEMN_IS));", "    let islandez = false && t.iter().any(|&c| in_set(c, SEMN_IS));", "fără paza islandeză"),
    ("src/cod.rs", "    for (i, &u) in CP1252[..0x20].iter().enumerate() {", "    for (i, &u) in CP1252[..0x00].iter().enumerate() {", "octetul cp1252 uitat"),
    ("src/diacritice.rs", "        ('a', '\\u{306}') => 'ă',", "        ('a', '\\u{306}') => 'â',", "compunere greșită"),
    ("src/diacritice.rs", "            } else if matches!(urm, Some('o' | 'O' | 'e' | 'E')) {", "            } else if matches!(urm, Some('o' | 'O')) {", "ãe neprins"),
    ("src/diacritice.rs", "            let motiv = if strain {\n                Some(\"cuvânt cu litere străine\")\n            } else if c == 'ţ' || c == 'Ţ' {", "            let motiv = if c == 'ţ' || c == 'Ţ' {\n                None\n            } else if strain {", "ţ schimbat și în cuvinte străine"),
    ("src/diacritice.rs", "            } else if tr > 0 {", "            } else if tr > 1 {", "pragul turcesc"),
    ("src/diacritice.rs", "            } else if pt > 0 || pt2 > r {", "            } else if pt > 0 {", "fără portugheza slabă"),
    ("src/diacritice.rs", "            } else if are_a > 0 {", "            } else if are_a > 1000000 {", "fără paza „textul are și ă”"),
    ("src/diacritice.rs", "            } else if virgula > 0 {", "            } else if virgula > 1000000 {", "fără paza „textul are și ș”"),
    ("src/forma.rs", "        } else if t[i] == '\\u{2028}' || t[i] == '\\u{2029}' {", "        } else if t[i] == '\\u{2028}' {", "U+2029 uitat"),
    ("src/forma.rs", "    matches!(o, 0xA0 | 0x1680 | 0x202F | 0x205F | 0x3000)", "    matches!(o, 0xA0 | 0x1680 | 0x202F | 0x205F)", "U+3000 uitat"),
    ("src/forma.rs", "        } else if c == '\\u{AD}' && !capat_de_rand_dupa(t, i + 1) {", "        } else if c == '\\u{AD}' {", "cratima moale scoasă și la capăt de rând"),
    ("src/forma.rs", "    let prag = core::cmp::max(3, (3 * n + 9) / 10);", "    let prag = core::cmp::max(3, (5 * n + 9) / 10);", "pragul antetelor 50 %"),
    ("src/forma.rs", "                    if r.1 - r.0 <= 100 && numar", "                    if r.1 - r.0 <= 1000 && numar", "antete lungi"),
    ("src/forma.rs", "    for _runda in 0..2 {", "    for _runda in 0..1 {", "o singură rundă de antete"),
    ("src/forma.rs", "        if s[i].is_ascii_digit() {", "        if false {", "cifrele nu devin #"),
    ("src/forma.rs", "        let (nou, regula) = if toate.contains(&merged[..]) {", "        let (nou, regula) = if false && toate.contains(&merged[..]) {", "fără dovada cuvântului întreg"),
    ("src/forma.rs", "        } else if perechi.contains(&(w, r)) || in_lista", "        } else if in_lista", "fără dovada perechii cu cratimă"),
    ("src/forma.rs", "        } else if t[h] == '\\u{AD}' {", "        } else if false {", "cratima moale fără regula ei"),
    ("src/forma.rs", "        if !e_mica(t[j]) {\n            p.amb.push", "        if !e_litera(t[j]) {\n            p.amb.push", "literă mare primită la despărțire"),
    ("src/forma.rs", " && e_mica(t[i - 1]) && e_litera(t[i - 2]) && e_mare", " && e_mica(t[i - 1]) && e_mare", "lipite: fără a doua literă"),
    ("src/forma.rs", "            if j >= t.len() || t[j] == '\\n' || t[j] == '\\u{c}' {", "            if j >= t.len() || t[j] == '\\n' {", "spații înainte de \\f"),
    ("src/forma.rs", "!matches!(t[i - 1], '\\n' | '\\u{c}' | '\\t')", "!matches!(t[i - 1], '\\n' | '\\u{c}')", "spații după tab"),
    ("src/forma.rs", "        } else if t[j] == '\\u{c}' || t[i - 1] == '\\u{c}' {", "        } else if t[j] == '\\u{c}' {", "linii goale după \\f"),
    ("src/forma.rs", "            if l >= 2 {\n                p.sch.push(sch(i, l, \"\\n\"));", "            if l >= 3 {\n                p.sch.push(sch(i, l, \"\\n\"));", "două linii goale la sfârșit"),
    ("src/dubluri.rs", "pub const TAU_MII: u64 = 500;", "pub const TAU_MII: u64 = 400;", "pragul 0,4"),
    ("src/dubluri.rs", "            if inter * 1000 >= TAU_MII * uni {", "            if inter * 1000 > TAU_MII * uni {", "pragul strict"),
    ("src/dubluri.rs", "inter as u128 * bu as u128 > bi as u128 * uni as u128", "inter as u128 * bu as u128 >= bi as u128 * uni as u128", "la egalitate ultimul"),
    ("src/dubluri.rs", "    if c.is_ascii_uppercase() || ((0xC0..=0xDE).contains(&o) && o != 0xD7) {", "    if c.is_ascii_uppercase() {", "majusculele latin1 uitate"),
    ("src/dubluri.rs", "        'Ș' | 'Ş' | 'ş' => 'ș',", "        'Ș' | 'Ş' => 'ș',", "ş cu sedilă nefăcut ș"),
    ("src/dubluri.rs", "        if e_litera(c) || c.is_ascii_digit() {", "        if e_litera(c) {", "cifrele scoase din cuvinte"),
    ("src/dubluri.rs", "pub const BUCATA: usize = 5;", "pub const BUCATA: usize = 4;", "bucăți de 4"),
    ("src/dubluri.rs", "            h = (h ^ b' ' as u64).wrapping_mul(0x100000001B3);", "", "fără spațiu între cuvinte"),
    ("src/dubluri.rs", "            let uni = s.len() as u64 + t.len() as u64 - inter;", "            let uni = s.len() as u64 + t.len() as u64;", "reuniunea greșită"),
    ("src/dubluri.rs", "            goale += 1;", "", "golurile nenumărate"),
    ("src/dubluri.rs", "    let mut x: u64 = 0x2525;", "    let mut x: u64 = 0x2526;", "altă sămânță a amprentelor"),
    ("src/limba.rs", "pub const PRAG_MII: i64 = -7875;", "pub const PRAG_MII: i64 = -7900;", "pragul limbii mutat"),
    ("src/limba.rs", "pub const MIN_LITERE: usize = 10;", "pub const MIN_LITERE: usize = 9;", "9 litere ajung"),
    ("src/limba.rs", "if sro > sen { (\"ro\", mro) }", "if sro >= sen { (\"ro\", mro) }", "la egalitate ro"),
    ("src/limba.rs", "(sro.div_euclid(n as i64), sen.div_euclid(n as i64))", "(sro / n as i64, sen / n as i64)", "împărțire spre zero"),
    ("src/limba.rs", "    if out.last() == Some(&' ') {\n        out.pop();\n    }", "", "spațiul de la sfârșit rămâne"),
    ("src/limba.rs", "            out.push(mic(c));", "            out.push(c);", "fără litere mici"),
    ("src/limba.rs", "            Err(_) => (NEVAZUT_RO as i64, NEVAZUT_EN as i64),", "            Err(_) => (NEVAZUT_EN as i64, NEVAZUT_RO as i64),", "nevăzutele schimbate"),
    ("src/limba.rs", "        if mb >= PRAG_MII { best }", "        if mb > PRAG_MII { best }", "pragul strict"),
    ("src/limba.rs", "    s.push(' ');\n    s.extend_from_slice(&n0);", "    s.extend_from_slice(&n0);", "fără spațiul din față"),
    ("src/jurnal.rs", "        r.push((rand, match ult { Some(k) => p - k, None => p + 1 }));", "        r.push((rand, match ult { Some(k) => p - k, None => p }));", "coloana 0 pe primul rând"),
    ("src/jurnal.rs", "format!(\"\\\\u{:04x}\", c as u32)", "format!(\"\\\\u{:04X}\", c as u32)", "\\u cu litere mari"),
    ("src/jurnal.rs", "intrare.len(), iesire.len()));", "intrare.len(), intrare.len()));", "lungimea ieșirii greșită"),
    ("src/jurnal.rs", "            t.splice(q..q + e.este.len(), e.era.iter().copied());", "            t.splice(q..q + e.este.len(), e.este.iter().copied());", "întoarcerea nu întoarce"),
    ("src/lib.rs", "        if !(gol || it == 2) {", "        if !(gol || it == 1) {", "ambiguele trecerii a doua"),
    ("src/litere.rs", "        || (0x1E00..=0x1EFF).contains(&o)", "", "litere vietnameze uitate"),
    ("src/litere.rs", "pub const SEMN_RO2: &str = \"ăĂțȚţŢșȘâîÂÎ\";", "pub const SEMN_RO2: &str = \"ăĂțȚţŢșȘîÂÎ\";", "â uitat din semnul românesc"),
    ("src/litere.rs", "pub const TARE_UTF8: &str = \"ăâîșțşţĂÂÎȘȚŞŢ„”“’‘–—…«»€\";", "pub const TARE_UTF8: &str = \"ăâîșțşţĂÂÎȘȚŞŢ„”“‘–—…«»€\";", "’ uitat din semnele sigure"),
    ("src/dubluri.rs", "pub const TAU_C_MII: u64 = 800;", "pub const TAU_C_MII: u64 = 700;", "§3b pragul 0,7"),
    ("src/dubluri.rs", "                    if inter * 1000 >= TAU_C_MII * ns && mama", "                    if inter * 1000 > TAU_C_MII * ns && mama", "§3b pragul strict"),
    ("src/dubluri.rs", "pub const MIN_CUV_C: usize = 20;", "pub const MIN_CUV_C: usize = 21;", "§3b 21 de cuvinte"),
    ("src/dubluri.rs", "mama.map_or(true, |(_, bi)| inter > bi)", "mama.map_or(true, |(_, bi)| inter >= bi)", "§3b la egalitate ultima mamă"),
    ("src/dubluri.rs", "                if t.len() >= s.len() && (l + necun)", "                if t.len() > s.len() && (l + necun)", "§3b mama de aceeași mărime"),
    ("src/dubluri.rs", "                        if viu[k] {", "                        if true {", "§3b texte scoase rămân mame"),
    ("src/dubluri.rs", "                    viu[k] = false;", "", "§3b textul înghițit rămâne viu"),
    ("src/dubluri.rs", "            if viu[k] && t.len() < s.len() && pastrate[k].2 >= MIN_CUV_C && (l", "            if viu[k] && t.len() < s.len() && (l", "§3b fără 20 de cuvinte la cel înghițit"),
    ("src/dubluri.rs", "                        Some(l) => plafon.map_or(false, |p| l.len() >= p),", "                        Some(l) => plafon.map_or(false, |p| l.len() > p),", "§3b plafonul 65"),
    ("src/dubluri.rs", "                Some(None) => necun += 1,", "                Some(None) => {}", "§3b necunoscutele uitate"),
    ("src/dubluri.rs", "            if viu[c] && s.len() > t.len() && pastrate[c].2 >= MIN_CUV_C", "            if false && viu[c]", "§3b fără înghițire la aproape"),
    ("src/dubluri.rs", "            if viu[k] && t.len() < s.len() && pastrate[k].2", "            if t.len() < s.len() && pastrate[k].2", "§3b cel înghițit la aproape, înghițit de două ori"),
    ("src/dubluri.rs", "    let vii = viu.iter().filter(|&&v| v).count();", "    let vii = viu.len();", "§3b păstratele numără și pe cei înghițiți"),
]
def main():
    lucru = sys.argv[1]
    src = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    prinse = 0
    if not os.path.exists(os.path.join(lucru, "pdf_text_r4")):
        shutil.copytree(os.path.join(src, "..", "pdf_text_r4"), os.path.join(lucru, "pdf_text_r4"),
                        ignore=shutil.ignore_patterns("target"))
    filtru = sys.argv[2] if len(sys.argv) > 2 else ""
    M2 = [m for m in M if filtru in m[3]]
    for f, a, b, nume in M2:
        d = os.path.join(lucru, "curatare")
        if os.path.exists(d):
            shutil.rmtree(d)
        shutil.copytree(src, d, ignore=shutil.ignore_patterns("target"))
        p = os.path.join(d, f)
        s = open(p, encoding="utf-8").read()
        assert s.count(a) == 1, (f, a)
        open(p, "w", encoding="utf-8").write(s.replace(a, b))
        r = subprocess.run(["cargo", "test", "--release", "--offline", "-q"], cwd=d, capture_output=True,
                           env=dict(os.environ, CARGO_TARGET_DIR=os.path.join(lucru, "target")))
        ok = r.returncode != 0
        prinse += ok
        print(("PRINSĂ  " if ok else "SCĂPATĂ ") + nume, flush=True)
    print(f"{prinse} din {len(M2)} prinse")
main()
