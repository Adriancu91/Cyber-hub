//! Pașii 5–6: N3, N5 și fișierele de rezultat. Pe fiecare probă din `../vectori/raport.json` (scrisă de
//! `vectori/fa_raport.py` cu `examen_ec1.noteaza` adevărat, Python 3.12.10), crate-ul refă raportul JSON și fișierul
//! celor 20 de răspunsuri din aceleași intrări; trebuie să fie IDENTICE LA OCTET (SHA-256 și lungimea).
//! La o nepotrivire, ce a scris crate-ul rămâne în `target/raport_<k>.json` / `target/douazeci_<k>.md`.

mod json_mic;

use json_mic::{citeste, J};
use note_ec1::aleator::RandomPy;
use note_ec1::n1::{partea_notata, Acumulator};
use note_ec1::n5::exceptii_din;
use note_ec1::pyfmt::{repr_float, round_py};
use note_ec1::*;
use std::collections::BTreeMap;
use std::sync::OnceLock;

fn vectori() -> &'static J {
    static V: OnceLock<J> = OnceLock::new();
    V.get_or_init(|| {
        let cale = concat!(env!("CARGO_MANIFEST_DIR"), "/../vectori/raport.json");
        citeste(&std::fs::read_to_string(cale).expect("raport.json lipsește"))
    })
}

// --- SHA-256 (FIPS 180-4), scris aici doar pentru teste ---------------------------------------------------------------
fn sha256(date: &[u8]) -> String {
    const K: [u32; 64] = [
        0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5, 0xd807aa98,
        0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174, 0xe49b69c1, 0xefbe4786,
        0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da, 0x983e5152, 0xa831c66d, 0xb00327c8,
        0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967, 0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13,
        0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85, 0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819,
        0xd6990624, 0xf40e3585, 0x106aa070, 0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a,
        0x5b9cca4f, 0x682e6ff3, 0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7,
        0xc67178f2,
    ];
    let mut h: [u32; 8] =
        [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19];
    let mut m = date.to_vec();
    let biti = (date.len() as u64) * 8;
    m.push(0x80);
    while m.len() % 64 != 56 {
        m.push(0);
    }
    m.extend_from_slice(&biti.to_be_bytes());
    for bloc in m.chunks(64) {
        let mut w = [0u32; 64];
        for i in 0..16 {
            w[i] = u32::from_be_bytes([bloc[4 * i], bloc[4 * i + 1], bloc[4 * i + 2], bloc[4 * i + 3]]);
        }
        for i in 16..64 {
            let s0 = w[i - 15].rotate_right(7) ^ w[i - 15].rotate_right(18) ^ (w[i - 15] >> 3);
            let s1 = w[i - 2].rotate_right(17) ^ w[i - 2].rotate_right(19) ^ (w[i - 2] >> 10);
            w[i] = w[i - 16].wrapping_add(s0).wrapping_add(w[i - 7]).wrapping_add(s1);
        }
        let mut v = h;
        for i in 0..64 {
            let s1 = v[4].rotate_right(6) ^ v[4].rotate_right(11) ^ v[4].rotate_right(25);
            let ch = (v[4] & v[5]) ^ (!v[4] & v[6]);
            let t1 = v[7].wrapping_add(s1).wrapping_add(ch).wrapping_add(K[i]).wrapping_add(w[i]);
            let s0 = v[0].rotate_right(2) ^ v[0].rotate_right(13) ^ v[0].rotate_right(22);
            let maj = (v[0] & v[1]) ^ (v[0] & v[2]) ^ (v[1] & v[2]);
            let t2 = s0.wrapping_add(maj);
            v = [t1.wrapping_add(t2), v[0], v[1], v[2], v[3].wrapping_add(t1), v[4], v[5], v[6]];
        }
        for i in 0..8 {
            h[i] = h[i].wrapping_add(v[i]);
        }
    }
    h.iter().map(|x| format!("{:08x}", x)).collect()
}

#[test]
fn sha256_merge() {
    assert_eq!(sha256(b""), "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855");
    assert_eq!(sha256(b"abc"), "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
}

// --- citirea intrărilor ------------------------------------------------------------------------------------------------
fn opt_i(p: &J, k: &str) -> Option<i64> {
    if p.are(k) {
        Some(p.get(k).i())
    } else {
        None
    }
}

fn opt_s(p: &J, k: &str) -> String {
    if p.are(k) {
        p.get(k).s().into()
    } else {
        String::new()
    }
}

fn examen(j: &J) -> Examen {
    let mut ex = Examen::default();
    if j.are("cuvinte_cheie") {
        for (k, v) in j.get("cuvinte_cheie").o() {
            ex.cuvinte_cheie.insert(k.clone(), v.l().iter().map(|x| x.s().to_string()).collect());
        }
    }
    for p in j.get("perechi").l() {
        ex.perechi.push(Pereche {
            id: p.get("id").s().into(),
            parte: opt_s(p, "parte"),
            categorie: opt_s(p, "categorie"),
            cheie: if p.are("cheie") { Some(p.get("cheie").s().into()) } else { None },
            a: opt_i(p, "a"),
            b: opt_i(p, "b"),
            rezultat: opt_i(p, "rezultat"),
            operatie: opt_s(p, "operatie"),
            formulare: opt_s(p, "formulare"),
            intrebare: p.get("intrebare").s().into(),
        });
    }
    ex
}

fn perechi_r1(j: &J) -> Vec<PerecheR1> {
    j.l()
        .iter()
        .map(|p| PerecheR1 {
            id: p.get("id").s().into(),
            fel: p.get("fel").s().into(),
            prompt: p.get("prompt").s().into(),
            raspuns: p.get("raspuns").s().into(),
            cheie: p.get("cheie").l().iter().map(|x| x.s().to_string()).collect(),
            subiect: if p.get("subiect").nul() { None } else { Some(p.get("subiect").s().into()) },
            numar: opt_i(p, "numar"),
        })
        .collect()
}

/// Ce face „modelul” din probă: textul scris la (prompt, simboluri).
fn scris(j: &J) -> BTreeMap<(String, i64), String> {
    j.l().iter().map(|x| ((x.get("prompt").s().into(), x.get("simboluri").i()), x.get("text").s().into())).collect()
}

struct Iesire {
    raport: String,
    douazeci: String,
    n3: NotaCalcule,
    n5: NotaR1,
}

/// Ce ar face OS-ul cu crate-ul: N1–N5, rezultatele, cele 20, raportul.
fn ruleaza(pr: &J) -> Iesire {
    let sc = scris(pr.get("scris"));
    let ex_chat = examen(pr.get("examen_chat"));
    let ex_calc = examen(pr.get("examen_calcule"));
    let ex_form = examen(pr.get("examen_formulari"));
    let taiate = |ex: &Examen| -> BTreeMap<String, String> {
        ex.perechi
            .iter()
            .map(|p| {
                let brut = &sc[&(intrebarea(&p.intrebare, ""), SIMBOLURI_CHAT as i64)];
                (p.id.clone(), taie(brut).to_string())
            })
            .collect()
    };
    let (r2, r3, r4) = (taiate(&ex_chat), taiate(&ex_calc), taiate(&ex_form));
    // N1: biții de probă (în locul rețelei), octeții părții notate
    let mut acc = Acumulator::default();
    for p in pr.get("conv").l() {
        acc.adauga_biti(p.get("fel").s(), p.get("biti").f(), partea_notata(p.get("raspuns").s()).len());
    }
    let n1 = acc.nota();
    let n2 = noteaza_chat(&ex_chat, |id| r2.get(id).map(|s| s.as_str())).unwrap();
    let n3 = noteaza_calcule(&ex_calc, |id| r3.get(id).map(|s| s.as_str())).unwrap();
    let n4 = noteaza_formulari(&ex_form, |id| r4.get(id).map(|s| s.as_str())).unwrap();
    let rez2 = rezultate(Fel::Chat, "examen_chat.json", &ex_chat, |id| r2.get(id).map(|s| s.as_str())).unwrap();
    let rez3 = rezultate(Fel::Calcule, "examen_calcule.json", &ex_calc, |id| r3.get(id).map(|s| s.as_str())).unwrap();
    let rez4 =
        rezultate(Fel::Formulari, "examen_formulari.json", &ex_form, |id| r4.get(id).map(|s| s.as_str())).unwrap();
    // N5: textul netăiat, cu 64 de simboluri, pe promptul din set
    let r1 = perechi_r1(pr.get("r1"));
    let brute: BTreeMap<String, String> =
        r1.iter().map(|p| (p.id.clone(), sc[&(p.prompt.clone(), SIMBOLURI_R1 as i64)].clone())).collect();
    let cun = Cunoscute::din_lista(pr.get("lista").s()).unwrap();
    let exc = if pr.get("exceptii").nul() { Default::default() } else { exceptii_din(pr.get("exceptii").s()) };
    let n5 = noteaza_r1(&r1, |id| brute.get(id).map(|s| s.as_str()), &cun, &exc).unwrap();
    // antetul vine de la OS (căi, sume SHA-256); calea celor 20 o face crate-ul
    let a = pr.get("antet");
    let antet = Antet {
        model: a.get("model").s().into(),
        fisier_model: a.get("fisier_model").s().into(),
        sha256_model_inainte: a.get("sha256_model_inainte").s().into(),
        sha256_model_dupa: a.get("sha256_model_dupa").s().into(),
        dispozitiv: a.get("dispozitiv").s().into(),
        manifest_sha256: a.get("manifest_sha256").s().into(),
        douazeci: cale_douazeci(a.get("model").s(), false),
    };
    assert_eq!(antet.douazeci, pr.get("douazeci").s(), "calea celor 20");
    let t: Vec<f64> = pr.get("momente").l().iter().map(|x| x.f()).collect();
    assert_eq!(t.len(), 12, "unealta cere ceasul de 12 ori");
    let secunde = Secunde {
        n1: t[2] - t[1],
        n2: t[4] - t[3],
        n3: t[6] - t[5],
        n4: t[8] - t[7],
        n5: t[10] - t[9],
        total: t[11] - t[0],
    };
    let note = Note {
        n1: &n1,
        n2: &n2,
        n3: &n3,
        n4: &n4,
        n5: &n5,
        rezultate_n2: &rez2,
        rezultate_n3: &rez3,
        rezultate_n4: &rez4,
    };
    let raport = raport_json(&antet, &note, &secunde);
    let alese = alege_20(&rez2, &rez4).expect("cel puțin 20 de rezultate N2 + N4");
    Iesire { raport, douazeci: tabel_20(&antet.model, &alese), n3, n5 }
}

#[test]
fn fisierele_identice_la_octet() {
    let probe = vectori().get("probe").l();
    assert!(probe.len() >= 5);
    let mut gresite = Vec::new();
    let (mut n3, mut n5) = (0, 0);
    for (k, pr) in probe.iter().enumerate() {
        let ies = ruleaza(pr);
        n3 += ies.n3.total_din;
        n5 += ies.n5.note.len();
        for (nume, text, sha, oct) in [
            ("raport", &ies.raport, "raport_sha256", "raport_octeti"),
            ("douazeci", &ies.douazeci, "douazeci_sha256", "douazeci_octeti"),
        ] {
            let ok = sha256(text.as_bytes()) == pr.get(sha).s() && text.len() as i64 == pr.get(oct).i();
            if !ok {
                let ext = if nume == "raport" { "json" } else { "md" };
                let cale = format!("{}/target/{}_{}.{}", env!("CARGO_MANIFEST_DIR"), nume, k, ext);
                std::fs::write(&cale, text).unwrap();
                gresite.push(format!("proba {}: {} diferă (scris în {})", k, nume, cale));
            }
        }
    }
    println!("{} probe, {} perechi N3, {} răspunsuri R1; diferențe: {}", probe.len(), n3, n5, gresite.len());
    assert!(n3 >= 200 && n5 >= 200);
    assert!(gresite.is_empty(), "{:#?}", gresite);
}

#[test]
fn alegerea_celor_20_pe_raportul_real() {
    // Doar identificatorii din 20_raspunsuri_S218_kc1.md (raportul adevărat al lui Kronos): același generator.
    let r = vectori().get("alegerea_reala");
    let (nc, nf) = (r.get("chat").i() as usize, r.get("form").i() as usize);
    let ids: Vec<String> = (0..nc).map(|i| format!("chat_{:03}", i)).chain((0..nf).map(|i| format!("form_{:03}", i))).collect();
    let alese: Vec<String> = RandomPy::new(2216).sample(nc + nf, 20).unwrap().into_iter().map(|i| ids[i].clone()).collect();
    let asteptat: Vec<String> = r.get("ids").l().iter().map(|x| x.s().to_string()).collect();
    assert_eq!(asteptat.len(), 20);
    assert_eq!(alese, asteptat);
}

#[test]
fn scrierea_numerelor_ca_python() {
    // valori cu forma știută din Python 3.12 (repr și round)
    for (x, s) in [
        (1e-05, "1e-05"),
        (0.0001, "0.0001"),
        (50.0, "50.0"),
        (1e16, "1e+16"),
        (1e15, "1000000000000000.0"),
        (123456789012345680.0, "1.2345678901234568e+17"),
        (0.1, "0.1"),
        (-0.0, "-0.0"),
        (2.5e-320, "2.5e-320"),
        (f64::INFINITY, "Infinity"),
        (1.5, "1.5"),
        (33.33, "33.33"),
    ] {
        assert_eq!(repr_float(x), s, "{:?}", x);
    }
    assert_eq!(round_py(2.675, 2), 2.67); // 2.675 e de fapt 2.67499999…
    assert_eq!(round_py(0.125, 2), 0.12); // jumătate exactă → par
    assert_eq!(round_py(0.375, 2), 0.38);
    assert_eq!(round_py(0.05, 1), 0.1); // 0.05 e puțin peste jumătate
    assert_eq!(round_py(0.25, 1), 0.2);
    assert_eq!(round_py(100.0 / 3.0, 2), 33.33);
    assert!(round_py(-0.001, 2).is_sign_negative());
}
