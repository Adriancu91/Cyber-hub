//! Vectorii de probă (`vectori/r4_noteaza_*.json`, `vectori/r4_scurgeri_*.json`, scriși de `vectori/fa_vectori_r4.py`
//! cu `main()` ADEVĂRAT al lui `noteaza.py` / `scurgeri.py`): examene R4 mici inventate de program. Crate-ul trebuie să
//! dea la fiecare exact ce a dat Python: același fișier scris (la octet), același text pe ecran, același cod de ieșire
//! sau același refuz / aceeași excepție. Singura diferență îngăduită: ceasul de pe ecran (Python „N s” → „# s”).
//! Din runda R5 și `vectori/r4_parquet_*.json` (`fa_vectori_parquet.py`, pyarrow 27.0.0): fișiere `.parquet` de probă.
//! Acolo cazurile cu `"limita": true` (arhivare / codare pe care cititorul nu o știe) trebuie să se oprească cu
//! „nesuportat: .parquet …” și se numără separat; toate celelalte, identice.

use std::collections::BTreeMap;

use note_r4::json::{loads, V};
use note_r4::scurgeri::{cale_py, nume_si_sufix};
use note_r4::{noteaza, scurgeri, Eroare};

fn s(v: &V) -> &str {
    v.text().unwrap()
}

fn hex(h: &str) -> Vec<u8> {
    (0..h.len()).step_by(2).map(|i| u8::from_str_radix(&h[i..i + 2], 16).unwrap()).collect()
}

struct Mem(BTreeMap<String, Vec<u8>>);

impl scurgeri::Disc for Mem {
    fn citeste(&self, cale: &str) -> Option<Vec<u8>> {
        let c = if cale == "itemi_r4.jsonl" { String::from("dest/itemi_r4.jsonl") } else { cale_py(cale) };
        self.0.get(&c).cloned()
    }
}

fn opt<'a>(argv: &'a [String], k: &str) -> Option<&'a str> {
    argv.iter().position(|x| x == k).map(|i| argv[i + 1].as_str())
}

fn fisiere(prefix: &str) -> Vec<std::path::PathBuf> {
    let d = concat!(env!("CARGO_MANIFEST_DIR"), "/../vectori");
    let mut v: Vec<_> = std::fs::read_dir(d)
        .unwrap()
        .map(|e| e.unwrap().path())
        .filter(|p| p.file_name().unwrap().to_str().unwrap().starts_with(prefix))
        .collect();
    v.sort();
    v
}

#[test]
fn vectori_identici_cu_python() {
    let (mut bune, mut rele, mut limite, mut pq_bune) = (0, Vec::new(), 0, 0);
    let mut pe_fel: BTreeMap<String, usize> = BTreeMap::new();
    let mut tot = 0;
    for f in fisiere("r4_noteaza_").into_iter().chain(fisiere("r4_scurgeri_")).chain(fisiere("r4_parquet_")) {
        let doc = loads(std::fs::read_to_string(&f).unwrap().trim_end()).unwrap();
        for c in doc.cheie("cazuri").unwrap().lista().unwrap() {
            tot += 1;
            let nume = s(c.cheie("nume").unwrap()).to_string();
            let V::Obiect(fs) = c.cheie("fisiere").unwrap() else { panic!() };
            let mem: BTreeMap<String, Vec<u8>> = fs
                .iter()
                .map(|(k, v)| {
                    let b = if v.are("t") { s(v.cheie("t").unwrap()).as_bytes().to_vec() } else { hex(s(v.cheie("h").unwrap())) };
                    (k.clone(), b)
                })
                .collect();
            let argv: Vec<String> = c.cheie("argv").unwrap().lista().unwrap().iter().map(|x| s(x).to_string()).collect();
            let program = s(c.cheie("program").unwrap());
            let (ecran, fisier, iesire) = if program == "noteaza" {
                let rasp = opt(&argv, "--raspunsuri").unwrap();
                let exc = opt(&argv, "--excluse").unwrap();
                let nume_r = nume_si_sufix(rasp).0;
                let r = noteaza::principal(&noteaza::Intrari {
                    manifest: mem.get("dest/MANIFEST.json").map(|v| v.as_slice()),
                    itemi: mem.get("dest/itemi_r4.jsonl").map(|v| v.as_slice()),
                    excluse: mem.get(&cale_py(exc)).map(|v| v.as_slice()),
                    raspunsuri: mem.get(&cale_py(rasp)).map(|v| v.as_slice()),
                    nume_raspunsuri: &nume_r,
                });
                (r.ecran, r.fisier, r.iesire)
            } else {
                let i = argv.iter().position(|x| x == "--antrenare").unwrap();
                let antr: Vec<&str> = argv[i + 1..].iter().take_while(|x| !x.starts_with("--")).map(|x| x.as_str()).collect();
                let data = opt(&argv, "--data-surse").unwrap_or(scurgeri::DATA_SURSE);
                let car: i64 = opt(&argv, "--caractere").map(|x| x.parse().unwrap()).unwrap_or(scurgeri::CARACTERE);
                let r = scurgeri::principal(&Mem(mem), &antr, data, car, &mut || 0.0);
                let e = r.ecran.replace(", 0 s\n", ", # s\n");
                (e, r.fisier, r.iesire)
            };
            let py = c.cheie("python").unwrap();
            let asteptat: Result<i32, Eroare> = match py.cheie("iesire").unwrap() {
                V::Int(n) => Ok(*n as i32),
                V::Text(m) if m.starts_with("REFUZ") => Err(Eroare::Refuz(m.clone())),
                V::Text(m) => Err(Eroare::Python(Box::leak(m.clone().into_boxed_str()))),
                x => panic!("{:?}", x),
            };
            let py_ecran = s(py.cheie("ecran").unwrap());
            let py_fisier = match py.cheie("fisier").unwrap() {
                V::Nul => None,
                v => Some(s(v).to_string()),
            };
            let fel = match &asteptat {
                Ok(n) => format!("{} cod {}", program, n),
                Err(Eroare::Refuz(_)) => format!("{} REFUZ", program),
                Err(Eroare::Python(n)) => format!("{} {}", program, n),
            };
            *pe_fel.entry(fel).or_default() += 1;
            let limita = matches!(c.cheie("limita"), Ok(V::Bool(true)));
            let e_pq = argv.iter().any(|a| a.to_lowercase().ends_with(".parquet"));
            let bun = if limita {
                matches!(&iesire, Err(Eroare::Python(n)) if n.starts_with("nesuportat: .parquet"))
            } else {
                iesire == asteptat && ecran == py_ecran && fisier == py_fisier
            };
            if bun {
                if limita {
                    limite += 1;
                } else {
                    bune += 1;
                    if e_pq {
                        pq_bune += 1;
                    }
                }
            } else {
                rele.push(format!(
                    "{}: iesire {:?} / python {:?}; ecran egal {}; fisier egal {}\n--- rust ---\n{}\n--- python ---\n{}",
                    nume,
                    iesire,
                    asteptat,
                    ecran == py_ecran,
                    fisier == py_fisier,
                    fisier.as_deref().unwrap_or(&ecran).chars().take(1500).collect::<String>(),
                    py_fisier.as_deref().unwrap_or(py_ecran).chars().take(1500).collect::<String>()
                ));
            }
        }
    }
    eprintln!(
        "{} din {} identici ({} cu .parquet); {} limite declarate oprite cu „nesuportat”; pe feluri: {:?}",
        bune, tot - limite, pq_bune, limite, pe_fel
    );
    for r in rele.iter().take(4) {
        eprintln!("{}\n", r);
    }
    assert!(tot >= 400, "prea puțini vectori: {}", tot);
    assert!(rele.is_empty(), "{} vectori diferă", rele.len());
}
