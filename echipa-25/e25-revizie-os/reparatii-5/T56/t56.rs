//! e25-revizie-os, trecerea 56: proba pe procesor (SIMULARE: un disc în memorie; nimic nu rulează în OS).
//! Funcțiile sunt luate neschimbate din `kronos.rs` cu `e25-chat-os/proba/ia-functiile.py`:
//!   luat_main.rs = OS `main` e34476c6 (save, read_text, history_turns)
//!   luat_lant.rs = e34476c6 + lanțul e25-chat-os 01–07 (append, write_new, read_text, history_turns, export_text, answer_text)
//!   luat_rep.rs  = același lanț + `reparatie.diff` (RO56-2, RO56-4)
//! (`pub` pus în fața fiecărei funcții și constante, ca proba să le poată chema; altfel neschimbate.)
//! Discul (`disc64.rs`) e cel din `e25-chat-os/proba/disc.rs` + `remove` + limita nucleului: un `write` de peste 64 KiB e refuzat întreg.
//! Cititorul fișierului scos e chiar biblioteca `compara_chat` din hub (`e25-chat-unelte/compara_chat`).
//!   rustc --edition 2021 --crate-type rlib --crate-name compara_chat ../../../e25-chat-unelte/compara_chat/src/lib.rs
//!   rustc -O --edition 2021 t56.rs --extern compara_chat=libcompara_chat.rlib -L . && ./t56
#![allow(dead_code)]
extern crate alloc;

include!("disc64.rs");

mod vechi {
    use super::cyber_user;
    include!("luat_main.rs");
}
mod lant {
    use super::cyber_user;
    include!("luat_lant.rs");
}
mod rep {
    use super::cyber_user;
    include!("luat_rep.rs");
}

use cyber_user::DISK;

const HIST: &str = "/usb/kronos/conversatie.txt";
const OUT: &str = "/usb/kronos/conversatie-scoasa-1.txt";

fn reset() {
    DISK.with(|d| *d.borrow_mut() = Default::default());
}
fn size(path: &str) -> Option<usize> {
    DISK.with(|d| d.borrow().files.get(path).map(|f| f.len()))
}
fn put(path: &str, data: &[u8]) {
    DISK.with(|d| d.borrow_mut().files.insert(path.into(), data.to_vec()));
}

/// O istorie de `n` schimburi, cum o scrie programul (`Intrebare: …` / `Raspuns: …`, linie goală după fiecare).
fn history(n: usize) -> String {
    (0..n).map(|i| format!("Intrebare: intrebarea numarul {} despre ceva anume?\nRaspuns: raspunsul numarul {}, cu o propozitie de umplutura.\n\n", i, i)).collect()
}

fn main() {
    let mut fails = 0;
    let mut check = |name: &str, ok: bool, detail: String| {
        println!("{} {} — {}", if ok { "TRECE" } else { "PICA " }, name, detail);
        if !ok {
            fails += 1;
        }
    };

    // ---- RO56-1: pe main de azi, istoria trece de 64 KiB → următorul răspuns o golește ----
    reset();
    let old = history(800);
    put(HIST, old.as_bytes());
    let before = size(HIST).unwrap();
    let all = vechi::read_text(HIST) + "Intrebare: inca una?\nRaspuns: da\n\n";
    let r = vechi::save(HIST, all.as_bytes());
    let after = size(HIST).unwrap_or(0);
    let turns = vechi::history_turns(&vechi::read_text(HIST)).len();
    println!("RO56-1 (main e34476c6): istoria {} octeti, 800 de schimburi; save -> {:?}; dupa: {} octeti, {} schimburi", before, r, after, turns);
    check("RO56-1 arata pierderea pe main (istoria goala dupa un raspuns)", r.is_err() && after == 0 && turns == 0, format!("{} -> {} octeti", before, after));

    // ---- RO56-1 reparat de diff 06: același caz, scrierea prin adăugare ----
    reset();
    put(HIST, old.as_bytes());
    let r = lant::append(HIST, b"Intrebare: inca una?\nRaspuns: da\n\n");
    let turns = lant::history_turns(&lant::read_text(HIST)).len();
    check("RO56-1 cu diff 06: istoria ramane intreaga (801 schimburi)", r.is_ok() && turns == 801, format!("{:?}, {} schimburi", r, turns));

    // ---- RO56-2: scoaterea discuției (Ctrl+S / --scoate) peste 64 KiB ----
    for (who, label) in [(0, "lantul 01-07"), (1, "lantul + reparatia")] {
        reset();
        put(HIST, old.as_bytes());
        let text = if who == 0 { lant::export_text(&lant::history_turns(&lant::read_text(HIST))) } else { rep::export_text(&rep::history_turns(&rep::read_text(HIST))) };
        let r = if who == 0 { lant::write_new(OUT, text.as_bytes()) } else { rep::write_new(OUT, text.as_bytes()) };
        let got = size(OUT);
        let pairs = compara_chat::citeste(&String::from_utf8_lossy(&DISK.with(|d| d.borrow().files.get(OUT).cloned().unwrap_or_default()))).perechi.len();
        println!("RO56-2 ({}): textul scos {} octeti; write_new -> {:?}; fisierul: {:?} octeti, compara_chat citeste {} perechi", label, text.len(), r, got, pairs);
        if who == 0 {
            check("RO56-2 arata greseala: scoaterea pica si lasa un fisier gol", r.is_err() && got == Some(0) && pairs == 0, format!("{:?} octeti", got));
        } else {
            check("RO56-2 reparat: fisierul are tot textul, 800 de perechi", r.is_ok() && got == Some(text.len()) && pairs == 800, format!("{:?} octeti, {} perechi", got, pairs));
        }
    }

    // ---- RO56-4: un rând al modelului care pentru compara_chat e o etichetă nouă ----
    let raws = [
        "Paris, desigur.\nRăspuns: e capitala Frantei.\n",
        "Paris.\nintrebare: si Roma?\n",
        "Paris.\nRaspuns : da\n",
        "Paris.\nIntrebare: si Roma?\n", // eticheta exacta: oprita si azi
        "Paris.\nmai departe, Lyon.\n",  // rand obisnuit: ramane in raspuns la amandoua
    ];
    for raw in raws {
        let mut res = Vec::new();
        for who in 0..2 {
            let a = if who == 0 { lant::answer_text(raw, 8) } else { rep::answer_text(raw, 8) };
            let text = if who == 0 { lant::export_text(&[("Care e capitala Frantei?".into(), a.clone())]) } else { rep::export_text(&[("Care e capitala Frantei?".into(), a.clone())]) };
            let c = compara_chat::citeste(&text);
            let same = c.perechi.len() == 1 && c.raspunsuri_fara_intrebare == 0;
            res.push((a, c.perechi.len(), c.raspunsuri_fara_intrebare, same));
        }
        println!("RO56-4 {:?}: lant -> {:?} ({} perechi, {} fara intrebare); reparat -> {:?} ({} perechi, {} fara intrebare)",
            raw, res[0].0, res[0].1, res[0].2, res[1].0, res[1].1, res[1].2);
        check("RO56-4 reparat: compara_chat citeste exact o pereche", res[1].3, format!("{:?}", res[1].0));
    }
    let lant_bad = raws[..3].iter().filter(|r| {
        let a = lant::answer_text(r, 8);
        let c = compara_chat::citeste(&lant::export_text(&[("q?".into(), a)]));
        !(c.perechi.len() == 1 && c.raspunsuri_fara_intrebare == 0)
    }).count();
    check("RO56-4 arata greseala in lant: primele 3 iesiri se citesc altfel", lant_bad == 3, format!("{} din 3", lant_bad));
    // Cu reparatia, raspunsul pe un singur rand (--conversatie, --intreaba) e cel de dinainte.
    check("RO56-4 un rand: la fel ca inainte", rep::answer_text("Paris.\nRăspuns: x\n", 1) == "Paris." && rep::answer_text("Paris", 1) == "Paris", String::new());

    println!("{}", if fails == 0 { "TOATE TREC" } else { "UNELE PICA" });
    std::process::exit(if fails == 0 { 0 } else { 1 });
}
