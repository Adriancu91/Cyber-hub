//! Proba de aur: fișierele adevărate ale celor patru examene din hub (`examene/<examen>/EXAMEN/`) → fișierele desfăcute
//! trebuie să aibă exact sumele SHA-256 și numărul de rânduri din `MANIFEST.json` → `desfacute` (scrise de unealta
//! Python) și să spună pe ecran ce spune Python. Nimic nu se scrie pe disc. Dacă dosarul `examene/` nu e la locul lui
//! din hub (sau în `DESFACE_EXAMENE`), testele spun „sar” și trec.

use std::path::PathBuf;

use desface_examene::{cod, context, planificare, rationament, Disc};

struct Dosar(PathBuf);

impl Disc for Dosar {
    fn citeste(&self, nume: &str) -> Option<Vec<u8>> {
        std::fs::read(self.0.join(nume)).ok()
    }
}

fn examen(nume: &str) -> Option<Dosar> {
    let baza = std::env::var("DESFACE_EXAMENE")
        .map(PathBuf::from)
        .unwrap_or_else(|_| PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../../../examene"));
    let d = baza.join(nume).join("EXAMEN");
    if d.join("MANIFEST.json").exists() {
        Some(Dosar(d))
    } else {
        eprintln!("sar: nu găsesc {}", d.display());
        None
    }
}

#[test]
fn aur_rationament() {
    let Some(d) = examen("rationament") else { return };
    let r = rationament::principal(&d, false, &mut |_, _| {});
    assert_eq!(r.iesire, Ok(0), "{}", r.ecran);
    assert_eq!(
        r.ecran,
        "itemi_rat.jsonl: 25676 rânduri, sha256 26220f551c4d12036b4fa0016094aa30eb3cf6eb9bf85c00e12210f9f98a5615\nok\n"
    );
    assert_eq!(r.fisiere[0].3, 10504290);
}

#[test]
fn aur_planificare() {
    let Some(d) = examen("planificare") else { return };
    let r = planificare::principal(&d, false, &mut |_, _| {});
    assert_eq!(r.iesire, Ok(0), "{}", r.ecran);
    assert_eq!(
        r.ecran,
        "itemi_plan.jsonl: 24602 rânduri, sha256 321622e926f5139e08260fc4132c1fcb3df124d7cee7ac8206e25fdf84c411a0\nok\n"
    );
}

#[test]
fn aur_context_c1() {
    let Some(d) = examen("context") else { return };
    let r = context::principal(&d, None, &mut |_, _| {});
    assert_eq!(
        r.ecran,
        "C1: 18000 rânduri\n  itemi_c1.jsonl: 02279a50b494cd72e4b199a6d04bbbe8b124db5b6f42f2ee2ae8b354ad53bd58 — ok\n"
    );
    assert_eq!(r.iesire, Ok(0));
    assert_eq!(r.fisiere[0].3, 113719278);
}

#[test]
fn aur_cod() {
    let Some(d) = examen("cod") else { return };
    let r = cod::principal(&d, true, &mut |_, _| {});
    assert_eq!(r.iesire, Ok(0), "{}", r.ecran);
    assert_eq!(r.ecran, "itemi_cod.jsonl: 2118 rânduri; generare_cod.jsonl: 662 sarcini\nok\n");
    assert_eq!(r.fisiere[0].1, "e2587ff5d2036a54212e4ce5f9b2a7123ac3edd241ee60837688b1b0296d17f9");
    assert_eq!(r.fisiere[1].1, "d979f7344771ba5da196210a09e756eecf82a083ca22174e50992487f5f3ea8e");
}
