//! Vectorii de probă (`vectori/desfacere.json`, scriși de `vectori/fa_vectori_desfacere.py` cu `main()` ADEVĂRAT al
//! fiecărui `construieste.py`): 245 de examene mici inventate de program. Crate-ul trebuie să dea la fiecare exact ce a
//! dat Python: același text pe ecran, același cod de ieșire sau același refuz / aceeași excepție, aceleași sume SHA-256,
//! același număr de rânduri și de octeți ai fișierelor desfăcute.

use std::collections::BTreeMap;

use desface_examene::json::{loads, V};
use desface_examene::{cod, context, planificare, rationament, Disc, Eroare, Rezultat};

struct Mem(BTreeMap<String, Vec<u8>>);

impl Disc for Mem {
    fn citeste(&self, nume: &str) -> Option<Vec<u8>> {
        self.0.get(nume).cloned()
    }
}

fn s(v: &V) -> &str {
    v.text().unwrap()
}

#[test]
fn vectori_identici_cu_python() {
    let cale = concat!(env!("CARGO_MANIFEST_DIR"), "/../vectori/desfacere.json");
    let tot = loads(std::fs::read_to_string(cale).unwrap().trim_end()).unwrap();
    let litere: Vec<String> = tot.cheie("litere_c2").unwrap().lista().unwrap().iter().map(|x| s(x).to_string()).collect();
    let cazuri = tot.cheie("cazuri").unwrap().lista().unwrap();
    let (mut bune, mut rele) = (0, Vec::new());
    let mut pe_fel: BTreeMap<String, usize> = BTreeMap::new();
    for c in cazuri {
        let nume = s(c.cheie("nume").unwrap());
        let examen = s(c.cheie("examen").unwrap());
        let V::Obiect(f) = c.cheie("fisiere").unwrap() else { panic!() };
        let disc = Mem(f.iter().map(|(k, v)| (k.clone(), s(v).as_bytes().to_vec())).collect());
        let optiune = matches!(c.cheie("optiune").unwrap(), V::Bool(true));
        let r: Rezultat = match examen {
            "rationament" => rationament::principal(&disc, optiune, &mut |_, _| {}),
            "planificare" => planificare::principal(&disc, optiune, &mut |_, _| {}),
            "cod" => cod::principal(&disc, false, &mut |_, _| {}),
            "context" => {
                let pq: Option<Vec<(String, String)>> = if c.are("parquet") {
                    let reteta = c.cheie("parquet_reteta").unwrap().lista().unwrap();
                    Some(
                        c.cheie("parquet")
                            .unwrap()
                            .lista()
                            .unwrap()
                            .iter()
                            .zip(reteta)
                            .map(|(p, e)| {
                                let p = p.lista().unwrap();
                                let x = s(&p[1]);
                                let t = if matches!(e, V::Bool(true)) {
                                    x.chars().map(|ch| litere[ch as usize - 48].as_str()).collect::<Vec<_>>().join(" ")
                                } else {
                                    x.to_string()
                                };
                                (s(&p[0]).to_string(), t)
                            })
                            .collect(),
                    )
                } else {
                    None
                };
                context::principal(&disc, pq.as_deref(), &mut |_, _| {})
            }
            _ => panic!("{}", examen),
        };
        let py = c.cheie("python").unwrap();
        let asteptat: Result<i32, Eroare> = match py.cheie("iesire").unwrap() {
            V::Int(n) => Ok(*n as i32),
            V::Text(m) if m.starts_with("REFUZ") => Err(Eroare::Refuz(m.clone())),
            V::Text(m) => Err(Eroare::Python(Box::leak(m.clone().into_boxed_str()))),
            x => panic!("{:?}", x),
        };
        let fel = match &asteptat {
            Ok(n) => format!("{} cod {}", examen, n),
            Err(Eroare::Refuz(_)) => format!("{} REFUZ", examen),
            Err(Eroare::Python(n)) => format!("{} {}", examen, n),
        };
        *pe_fel.entry(fel).or_default() += 1;
        let mut bun = r.iesire == asteptat && r.ecran == s(py.cheie("ecran").unwrap());
        if matches!(py.cheie("complet").unwrap(), V::Bool(true)) {
            let mut a: Vec<(String, String, i64, i64)> = py
                .cheie("fisiere")
                .unwrap()
                .lista()
                .unwrap()
                .iter()
                .map(|e| {
                    let e = e.lista().unwrap();
                    (s(&e[0]).to_string(), s(&e[1]).to_string(), e[2].intreg().unwrap(), e[3].intreg().unwrap())
                })
                .collect();
            let mut b: Vec<(String, String, i64, i64)> =
                r.fisiere.iter().map(|(n, h, k, o)| (n.clone(), h.clone(), *k as i64, *o as i64)).collect();
            a.sort();
            b.sort();
            bun &= a == b;
        }
        if bun {
            bune += 1;
        } else {
            rele.push(format!("{}: Python {:?} / {:?}; Rust {:?} / {:?}", nume, asteptat, py.cheie("ecran").unwrap(),
                r.iesire, r.ecran));
        }
    }
    eprintln!("vectori: {} identici din {}", bune, cazuri.len());
    for (k, n) in &pe_fel {
        eprintln!("  {}: {}", k, n);
    }
    for x in rele.iter().take(15) {
        eprintln!("DIFERIT {}", x);
    }
    assert!(rele.is_empty(), "{} vectori diferiți", rele.len());
    assert!(cazuri.len() >= 200);
}
