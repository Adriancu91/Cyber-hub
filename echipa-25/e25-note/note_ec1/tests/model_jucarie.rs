//! Interfața modelului, cu un model de jucărie: oprirea la primul rând dă același răspuns tăiat ca scrierea întreagă
//! (ca `test_oprirea_la_rand_da_acelasi_raspuns_taiat` din Kronos), iar N1 adună nații primiți.

use note_ec1::*;

const EOT: u32 = 0x10FFFF + 1;

/// Simbol = un caracter; simbolul EOT se decodează „<|endoftext|>”. Următorul simbol depinde doar de fereastră.
struct Jucarie {
    ctx: usize,
    sem: u64,
}

impl Model for Jucarie {
    fn codifica(&self, text: &str) -> Vec<u32> {
        text.chars().map(|c| c as u32).collect()
    }
    fn decodeaza(&self, ids: &[u32]) -> String {
        ids.iter().map(|&i| if i == EOT { "<|endoftext|>".to_string() } else { char::from_u32(i).unwrap().to_string() }).collect()
    }
    fn context(&self) -> usize {
        self.ctx
    }
    fn urmatorul(&mut self, f: &[u32]) -> u32 {
        assert!(f.len() <= self.ctx);
        let mut h = self.sem;
        for &x in f {
            h = (h ^ x as u64).wrapping_mul(0x100000001B3);
        }
        const ALES: [&str; 12] = ["a", "ș", " ", "\n", "B", "1", ".", " ", "e", "\u{a0}", "z", "EOT"];
        match ALES[(h >> 33) as usize % ALES.len()] {
            "EOT" => EOT,
            s => s.chars().next().unwrap() as u32,
        }
    }
    fn nati(&mut self, f: &[u32], n: usize) -> f64 {
        // 0,5 nați pe fiecare țintă notată
        assert!(n < f.len());
        0.5 * n as f64
    }
}

fn scrie_tot(m: &mut Jucarie, inceput: &str, max: usize) -> String {
    let mut ids = m.codifica(if inceput.is_empty() { " " } else { inceput });
    let start = ids.len();
    for _ in 0..max {
        let s = ids.len().saturating_sub(m.ctx);
        let u = m.urmatorul(&ids[s..]);
        ids.push(u);
    }
    m.decodeaza(&ids[start..])
}

#[test]
fn oprirea_la_rand_da_acelasi_raspuns() {
    let mut cazuri = 0;
    for sem in 0..300u64 {
        for (inceput, ctx) in [("Întrebare: Salut!\nRăspuns:", 16), ("", 4), ("Ana are", 64), ("Răspuns:", 8)] {
            for max in [1, 7, 40, 80] {
                let mut m = Jucarie { ctx, sem };
                let scurt = completeaza_rand(&mut m, inceput, max);
                let plin = scrie_tot(&mut m, inceput, max);
                assert!(plin.starts_with(&scurt));
                assert_eq!(taie(&scurt), taie(&plin), "sem {} {:?} {}", sem, inceput, max);
                cazuri += 1;
            }
        }
    }
    assert_eq!(cazuri, 4800);
}

#[test]
fn raspunde_foloseste_intrebarea_si_80_de_simboluri() {
    let mut m = Jucarie { ctx: 64, sem: 7 };
    let r = raspunde(&mut m, "  Ce faci?  ");
    let asteptat = taie(&completeaza_rand(&mut m, "Întrebare: Ce faci?\nRăspuns:", 80)).to_string();
    assert_eq!(r, asteptat);
}

#[test]
fn conv_bpb_cu_model() {
    let mut m = Jucarie { ctx: 32, sem: 1 };
    let p = |fel: &str, prompt: &str, raspuns: &str| InregistrareN1 {
        id: "x".into(),
        fel: fel.into(),
        prompt: prompt.into(),
        raspuns: raspuns.into(),
    };
    let set = [p("chat_fapt", "Întrebare: x?\nRăspuns:", " Da. "), p("chat_dialog", "Întrebare: y?\nRăspuns:", "Țară")];
    let n = conv_bpb(&mut m, &set).unwrap();
    // „ Da.” = 4 simboluri, 4 octeți; „ Țară” = 5 simboluri, 7 octeți
    assert_eq!(n.octeti, 11);
    let biti = (0.5 * 4.0) / core::f64::consts::LN_2 + (0.5 * 5.0) / core::f64::consts::LN_2;
    assert!((n.conv_bpb - biti / 11.0).abs() < 1e-15);
    assert_eq!(n.pe_fel[0].0, "chat_fapt");
    // un răspuns mai lung decât contextul refuză N1
    let lung = [p("text", "a", &"x".repeat(40))];
    assert!(matches!(conv_bpb(&mut m, &lung), Err(Eroare::RaspunsPreaLung { .. })));
}
