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
    ("src/jurnal.rs", "        r.push((rand, match ult { Some(k) => p - k, None => p + 1 }));", "        r.push((rand, match ult { Some(k) => p - k, None => p }));", "coloana 0 pe primul rând"),
    ("src/jurnal.rs", "format!(\"\\\\u{:04x}\", c as u32)", "format!(\"\\\\u{:04X}\", c as u32)", "\\u cu litere mari"),
    ("src/jurnal.rs", "intrare.len(), iesire.len()));", "intrare.len(), intrare.len()));", "lungimea ieșirii greșită"),
    ("src/jurnal.rs", "            t.splice(q..q + e.este.len(), e.era.iter().copied());", "            t.splice(q..q + e.este.len(), e.este.iter().copied());", "întoarcerea nu întoarce"),
    ("src/lib.rs", "        if !(gol || it == 2) {", "        if !(gol || it == 1) {", "ambiguele trecerii a doua"),
    ("src/litere.rs", "        || (0x1E00..=0x1EFF).contains(&o)", "", "litere vietnameze uitate"),
    ("src/litere.rs", "pub const SEMN_RO2: &str = \"ăĂțȚţŢșȘâîÂÎ\";", "pub const SEMN_RO2: &str = \"ăĂțȚţŢșȘîÂÎ\";", "â uitat din semnul românesc"),
    ("src/litere.rs", "pub const TARE_UTF8: &str = \"ăâîșțşţĂÂÎȘȚŞŢ„”“’‘–—…«»€\";", "pub const TARE_UTF8: &str = \"ăâîșțşţĂÂÎȘȚŞŢ„”“‘–—…«»€\";", "’ uitat din semnele sigure"),
]
def main():
    lucru = sys.argv[1]
    src = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    prinse = 0
    if not os.path.exists(os.path.join(lucru, "pdf_text_r4")):
        shutil.copytree(os.path.join(src, "..", "pdf_text_r4"), os.path.join(lucru, "pdf_text_r4"),
                        ignore=shutil.ignore_patterns("target"))
    for f, a, b, nume in M:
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
    print(f"{prinse} din {len(M)} prinse")
main()
