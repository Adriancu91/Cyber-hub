//! Pasul 9: crate-ul trebuie să scrie ACELAȘI `nota.json` (la octet), sau același refuz, sau să se oprească la aceeași
//! excepție, ca `main()` din `examene/<examen>/program/noteaza.py`, pe toate probele din `../vectori/examen_<examen>.json`
//! (scrise de `vectori/fa_vectori_examene.py`, Python 3.12.10).
//!
//! În plus, `real_*`: dacă variabila `NOTE_EXAMENE_REAL` numește un dosar scris de `vectori/fa_real.py` (structura
//! reală a itemilor, ținută în afara hub-ului), aceeași probă pe el; altfel testul doar spune că sare.

mod json_mic;

use json_mic::{citeste, J};
use note_examene::{
    cod, context, indexeaza, planificare, rationament, Antet, Eroare, Item, Raspuns,
};

fn item(j: &J) -> Item {
    let l = j.l();
    Item {
        id: l[0].s().to_string(),
        grup: l[1].s().to_string(),
        examen: l[2].s().to_string(),
        conditie: l[3].s().to_string(),
        corect: l[4].b(),
        start: l[5].b(),
        varianta: l[6].i(),
        octeti: l[7].i() as usize,
    }
}

fn raspuns(j: &J) -> Raspuns {
    let l = j.l();
    Raspuns {
        id: l[0].s().to_string(),
        biti: l[1].s().parse().unwrap(),
        octeti: l[2].i(),
    }
}

fn ruleaza(examen: &str, p: &J) -> Result<String, Eroare> {
    let itemi: Vec<Item> = p.get("itemi").l().iter().map(item).collect();
    let biti = indexeaza(p.get("raspunsuri").l().iter().map(raspuns).collect())?;
    let excluse: Vec<String> = match p.get("excluse") {
        J::Nul => Vec::new(),
        e => e.l().iter().map(|x| x.s().to_string()).collect(),
    };
    if examen == "context" {
        return context::nota_json(&itemi, &biti, &excluse);
    }
    let a = p.get("antet");
    let antet = Antet {
        examen: a.get("examen").s().to_string(),
        sha256_itemi: a.get("sha256_itemi").s().to_string(),
        excluse: 0,
        raspunsuri: a.get("raspunsuri").s().to_string(),
    };
    match examen {
        "rationament" => rationament::nota_json(&itemi, &biti, &excluse, &antet),
        "planificare" => planificare::nota_json(&itemi, &biti, &excluse, &antet),
        "cod" => cod::nota_json(&itemi, &biti, &excluse, &antet),
        _ => unreachable!(),
    }
}

fn proba(examen: &str) {
    proba_din(
        &format!(
            "{}/../vectori/examen_{}.json",
            env!("CARGO_MANIFEST_DIR"),
            examen
        ),
        examen,
        100,
    );
}

fn proba_reala(examen: &str) {
    match std::env::var("NOTE_EXAMENE_REAL") {
        Ok(d) => proba_din(&format!("{}/examen_{}.json", d, examen), examen, 1),
        Err(_) => eprintln!(
            "{}: NOTE_EXAMENE_REAL nu e dat, sar proba pe structura reală",
            examen
        ),
    }
}

fn proba_din(cale: &str, examen: &str, minim: usize) {
    let v = citeste(&std::fs::read_to_string(&cale).unwrap());
    let probe = v.get("probe").l();
    let (mut bune, mut note) = (0, 0);
    let mut gresite = Vec::new();
    for (k, p) in probe.iter().enumerate() {
        let rez = ruleaza(examen, p);
        let ok = match (&rez, p) {
            (Ok(t), p) if p.are("nota") => {
                note += 1;
                t == p.get("nota").s()
            }
            (Err(Eroare::Refuz(m)), p) if p.are("refuz") => m == p.get("refuz").s(),
            (Err(Eroare::Python(n)), p) if p.are("exceptie") => *n == p.get("exceptie").s(),
            _ => false,
        };
        if ok {
            bune += 1;
        } else if gresite.len() < 3 {
            let asteptat = if p.are("nota") {
                p.get("nota").s().chars().take(4000).collect::<String>()
            } else if p.are("refuz") {
                p.get("refuz").s().to_string()
            } else {
                p.get("exceptie").s().to_string()
            };
            gresite.push(format!(
                "proba {} ({}):\n crate: {:?}\n python: {}",
                k,
                p.get("fel").s(),
                rez,
                asteptat
            ));
        }
    }
    eprintln!(
        "{}: {} / {} identice ({} note întregi)",
        examen,
        bune,
        probe.len(),
        note
    );
    assert!(
        gresite.is_empty(),
        "{}: {} / {}\n{}",
        examen,
        bune,
        probe.len(),
        gresite.join("\n")
    );
    assert!(
        probe.len() >= minim && note * 2 >= minim,
        "prea puține probe"
    );
}

#[test]
fn rationament_identic() {
    proba("rationament");
}

#[test]
fn planificare_identic() {
    proba("planificare");
}

#[test]
fn context_identic() {
    proba("context");
}

#[test]
fn cod_identic() {
    proba("cod");
}

#[test]
fn real_rationament() {
    proba_reala("rationament");
}

#[test]
fn real_planificare() {
    proba_reala("planificare");
}

#[test]
fn real_context() {
    proba_reala("context");
}

#[test]
fn real_cod() {
    proba_reala("cod");
}
