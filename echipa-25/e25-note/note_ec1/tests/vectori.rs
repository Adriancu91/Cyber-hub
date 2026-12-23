//! Pasul 3: crate-ul trebuie să dea ACELAȘI verdict ca funcțiile Python ale uneltei Kronos pe toți vectorii din
//! `../vectori/vectori.json` (scriși de `vectori/fa_vectori.py`, Python 3.12.10).

mod json_mic;

use json_mic::{citeste, J};
use note_ec1::n1::{partea_notata, Acumulator};
use note_ec1::note::{corect_chat, corect_formulari};
use note_ec1::*;
use std::sync::OnceLock;

fn vectori() -> &'static J {
    static V: OnceLock<J> = OnceLock::new();
    V.get_or_init(|| {
        let cale = concat!(env!("CARGO_MANIFEST_DIR"), "/../vectori/vectori.json");
        citeste(&std::fs::read_to_string(cale).expect("vectori.json lipsește"))
    })
}

struct Bilant {
    nume: &'static str,
    total: usize,
    gresite: Vec<String>,
}

impl Bilant {
    fn new(nume: &'static str) -> Self {
        Bilant { nume, total: 0, gresite: Vec::new() }
    }
    fn verifica(&mut self, ok: bool, ce: impl FnOnce() -> String) {
        self.total += 1;
        if !ok {
            self.gresite.push(ce());
        }
    }
    fn gata(self) {
        println!("{}: {}/{} la fel", self.nume, self.total - self.gresite.len(), self.total);
        for g in self.gresite.iter().take(20) {
            println!("  NEPOTRIVIRE {}", g);
        }
        assert!(self.gresite.is_empty(), "{}: {} nepotriviri din {}", self.nume, self.gresite.len(), self.total);
        assert!(self.total > 0);
    }
}

#[test]
fn are_destule_raspunsuri() {
    let v = vectori();
    assert_eq!(v.get("unicode").s(), VERSIUNE_UNICODE, "tabelele și vectorii au altă versiune Unicode");
    assert!(v.get("potrivire").l().len() >= 200);
}

#[test]
fn potrivirea_cheii() {
    let mut b = Bilant::new("norm + contine");
    for p in vectori().get("potrivire").l() {
        let r = p.get("r").s();
        b.verifica(norm(r) == p.get("norm").s(), || format!("norm({:?}) = {:?}, Python {:?}", r, norm(r), p.get("norm").s()));
        for k in p.get("chei").l() {
            let ks = k.get("k").s();
            b.verifica(norm(ks) == k.get("norm").s(), || format!("norm({:?})", ks));
            b.verifica(contine(r, ks) == k.get("contine").b(), || {
                format!("contine({:?}, {:?}) = {}, Python {}", r, ks, contine(r, ks), k.get("contine").b())
            });
        }
    }
    b.gata();
}

#[test]
fn numerele_si_calculele() {
    let mut b = Bilant::new("numere_din + corect");
    for p in vectori().get("numere").l() {
        let r = p.get("r").s();
        let noi = numere_din(r);
        let py = p.get("numere").l();
        let la_fel = noi.len() == py.len()
            && noi.iter().zip(py).all(|(n, x)| match (n, x.l()[0].s()) {
                (Numar::Intreg(Some(v)), "i") => v.to_string() == x.l()[1].s(),
                (Numar::Intreg(None), "i") => x.l()[1].s().len() > 38,
                (Numar::Zecimal(f), "f") => f.to_bits() == x.l()[1].f().to_bits(),
                _ => false,
            });
        b.verifica(la_fel, || format!("numere_din({:?}) = {:?}, Python {:?}", r, noi, py));
        for c in p.get("calcule").l() {
            let (a, bb, rez) = (c.get("a").i(), c.get("b").i(), c.get("rezultat").i());
            let ok = corect_calcul(a, bb, rez, r);
            b.verifica(ok == c.get("corect").b(), || format!("corect({},{},{}, {:?}) = {}", a, bb, rez, r, ok));
        }
    }
    b.gata();
}

#[test]
fn taierea_si_oprirea() {
    let mut b = Bilant::new("taie + gata_randul + strip");
    for t in vectori().get("taiere").l() {
        let s = t.get("t").s();
        b.verifica(taie(s) == t.get("taie").s(), || format!("taie({:?}) = {:?}", s, taie(s)));
        b.verifica(taie(s) == t.get("taie_f").s(), || format!("taie formulari({:?})", s));
        b.verifica(gata_randul(s) == t.get("gata").b(), || format!("gata_randul({:?})", s));
        b.verifica(strip(s) == t.get("strip").s(), || format!("strip({:?}) = {:?}", s, strip(s)));
    }
    for q in vectori().get("intrebarea").l() {
        let p = intrebarea(q.get("t").s(), q.get("c").s());
        b.verifica(p == q.get("p").s(), || format!("intrebarea({:?}, {:?}) = {:?}", q.get("t").s(), q.get("c").s(), p));
    }
    b.gata();
}

fn examen(j: &J) -> Examen {
    let mut ex = Examen::default();
    for (k, v) in j.get("cuvinte_cheie").o() {
        ex.cuvinte_cheie.insert(k.clone(), v.l().iter().map(|x| x.s().to_string()).collect());
    }
    for p in j.get("perechi").l() {
        let opt_i = |k: &str| if p.are(k) { Some(p.get(k).i()) } else { None };
        ex.perechi.push(Pereche {
            id: p.get("id").s().into(),
            parte: p.get("parte").s().into(),
            categorie: p.get("categorie").s().into(),
            cheie: if p.are("cheie") { Some(p.get("cheie").s().into()) } else { None },
            a: opt_i("a"),
            b: opt_i("b"),
            rezultat: opt_i("rezultat"),
            ..Default::default()
        });
    }
    ex
}

fn pe_categorie_py(j: &J) -> Vec<(String, String)> {
    j.o().iter().map(|(k, v)| (k.clone(), v.s().to_string())).collect()
}

#[test]
fn nota_n2() {
    let mut b = Bilant::new("N2 (examen_chat)");
    for x in vectori().get("n2").l() {
        let ex = examen(x.get("examen"));
        let rasp = x.get("raspunsuri").harta_text();
        for (p, c) in ex.perechi.iter().zip(x.get("corect").l()) {
            let r = rasp.get(&p.id).map(|s| s.as_str()).unwrap_or("");
            let noi = corect_chat(&ex, p, r).unwrap();
            let py = if c.nul() { None } else { Some(c.b()) };
            b.verifica(noi == py, || format!("corect_chat {} {:?}: {:?} vs {:?}", p.id, r, noi, py));
        }
        let n = noteaza_chat(&ex, |id| rasp.get(id).map(|s| s.as_str())).unwrap();
        let py = x.get("nota");
        let la_fel = n.a as i64 == py.get("a").i()
            && n.a_din as i64 == py.get("a_din").i()
            && n.b as i64 == py.get("b").i()
            && n.b_din as i64 == py.get("b_din").i()
            && n.total as i64 == py.get("total").i()
            && n.total_din as i64 == py.get("total_din").i()
            && n.pe_categorie == pe_categorie_py(py.get("pe_categorie"))
            && n.nu_scrie_pe_nedrept as i64 == py.get("nu_scrie_pe_nedrept").i();
        b.verifica(la_fel, || format!("nota N2 {:?} vs {:?}", n, py));
    }
    b.gata();
}

#[test]
fn nota_n4() {
    let mut b = Bilant::new("N4 (examen_formulari)");
    for x in vectori().get("n4").l() {
        let ex = examen(x.get("examen"));
        let rasp = x.get("raspunsuri").harta_text();
        for (p, c) in ex.perechi.iter().zip(x.get("corect").l()) {
            let r = rasp.get(&p.id).map(|s| s.as_str()).unwrap_or("");
            let noi = corect_formulari(&ex, p, r).unwrap();
            b.verifica(noi == c.b(), || format!("corect_formulari {} {:?}: {}", p.id, r, noi));
        }
        let n = noteaza_formulari(&ex, |id| rasp.get(id).map(|s| s.as_str())).unwrap();
        let py = x.get("nota");
        let la_fel = n.total as i64 == py.get("total").i()
            && n.total_din as i64 == py.get("total_din").i()
            && n.calcule as i64 == py.get("calcule").i()
            && n.calcule_din as i64 == py.get("calcule_din").i()
            && n.sociale as i64 == py.get("sociale").i()
            && n.sociale_din as i64 == py.get("sociale_din").i()
            && n.pe_categorie == pe_categorie_py(py.get("pe_categorie"))
            && n.nu_scrie_in_text as i64 == py.get("nu_scrie_in_text").i()
            && n.procent() == py.get("procent").f();
        b.verifica(la_fel, || format!("nota N4 {:?} vs {:?}", n, py));
    }
    b.gata();
}

#[test]
fn adunarea_n1() {
    let mut b = Bilant::new("N1 conv_bpb (adunarea)");
    for x in vectori().get("n1").l() {
        let mut acc = Acumulator::default();
        for p in x.get("inregistrari").l() {
            acc.adauga_biti(p.get("fel").s(), p.get("biti").f(), p.get("octeti").i() as usize);
        }
        let n = acc.nota();
        let py = x.get("nota");
        b.verifica(n.conv_bpb.to_bits() == py.get("conv_bpb").f().to_bits(), || {
            format!("conv_bpb {:e} vs {}", n.conv_bpb, match py.get("conv_bpb") { J::Num(s) => s.clone(), _ => String::new() })
        });
        b.verifica(n.octeti as i64 == py.get("octeti").i() && n.inregistrari as i64 == py.get("inregistrari").i(), || "octeti".into());
        let pf = py.get("pe_fel").o();
        b.verifica(pf.len() == n.pe_fel.len(), || "nr. feluri".into());
        for ((fel, bpb, oct), (pfel, pv)) in n.pe_fel.iter().zip(pf) {
            b.verifica(
                fel == pfel && bpb.to_bits() == pv.get("conv_bpb").f().to_bits() && *oct as i64 == pv.get("octeti").i(),
                || format!("pe fel {}", fel),
            );
        }
    }
    b.gata();
}

#[test]
fn fereastra_n1() {
    let mut b = Bilant::new("N1 fereastra (simboluri_notate)");
    let tok = |s: &str| s.chars().map(|c| c as u32).collect::<Vec<u32>>();
    for x in vectori().get("ferestre").l() {
        let p = InregistrareN1 {
            id: "w".into(),
            fel: "chat_fapt".into(),
            prompt: x.get("prompt").s().into(),
            raspuns: x.get("raspuns").s().into(),
        };
        let r = simboluri_notate(tok, &p, x.get("context").i() as usize);
        match (r, x.get("ids").nul()) {
            (Err(_), true) => b.verifica(true, String::new),
            (Ok((ids, n)), false) => {
                let py: Vec<u32> = x.get("ids").l().iter().map(|v| v.i() as u32).collect();
                b.verifica(ids == py && n as i64 == x.get("n").i(), || format!("fereastra {:?}", p.prompt));
                b.verifica(partea_notata(&p.raspuns).len() as i64 == x.get("octeti").i(), || "octeti".into());
            }
            (r, _) => b.verifica(false, || format!("eroare diferită: {:?}", r)),
        }
    }
    b.gata();
}
