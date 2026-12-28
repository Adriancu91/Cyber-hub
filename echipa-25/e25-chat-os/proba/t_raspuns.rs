//! e25-chat-os, diff 02: the test on the processor (a SIMULATION; no model, no window, nothing runs in the OS here).
//! The functions under test are the ones of the patched `kronos.rs`, taken as they are by `ia-functiile.py`:
//!   python3 ia-functiile.py <cyber-universe>/user/src/bin/kronos.rs luat.rs history_turns answer_text answer_ended export_text
//!   rustc -O --edition 2021 t_raspuns.rs && ./t_raspuns [file for the exported text of case 6]
//! "The model" here is a fixed text handed over a few bytes at a time, the way tokens come.
#![allow(dead_code)]
extern crate alloc;

include!("luat.rs");

/// The code before the diff (OS `e34476c`, `answer_one`): the answer = the first line; the end = the first end of line.
fn old_text(raw: &str) -> String {
    String::from(raw.trim_start().lines().next().unwrap_or("").trim())
}
fn old_ended(raw: &str) -> bool {
    raw.trim_start().contains('\n')
}
/// The history reader before the diff.
fn old_turns(text: &str) -> Vec<(String, String)> {
    let mut turns = Vec::new();
    let mut q: Option<String> = None;
    for line in text.lines() {
        if let Some(x) = line.strip_prefix(ASK_Q) {
            q = Some(x.trim().into());
        } else if let (Some(x), Some(qq)) = (line.strip_prefix(ASK_A), q.take()) {
            turns.push((qq, String::from(x.trim())));
        }
    }
    turns
}

/// Every beginning of `text` that ends between two characters.
fn prefixes(text: &str) -> Vec<&str> {
    text.char_indices().map(|(i, _)| &text[..i]).chain([text]).collect()
}

/// Lets "the model" write `text` character by character: where generation stops and the answer kept.
fn generate(text: &str, lines: usize) -> (usize, String) {
    for p in prefixes(text) {
        if answer_ended(p, lines) {
            return (p.chars().count(), answer_text(p, lines));
        }
    }
    (text.chars().count(), answer_text(text, lines))
}

fn main() {
    let mut failed = 0;
    let mut check = |nr: usize, what: &str, ok: bool, detail: String| {
        println!("{} {}. {} — {}", if ok { "TRECE" } else { "PICA " }, nr, what, detail);
        if !ok {
            failed += 1;
        }
    };

    // 1. with one line: exactly the old code, on every beginning of 6 texts
    let texts = [
        " Un râu curge spre mare.\nAltceva.\n",
        "Șapte.",
        "\n\n  Da.  \n\nIntrebare: Si?\nRaspuns: Nu.",
        " Intrebare: ciudat\nRaspuns: x\n",
        "",
        "   \n",
    ];
    let mut compared = 0;
    let mut same = true;
    for t in texts {
        for p in prefixes(t) {
            compared += 1;
            same &= answer_text(p, 1) == old_text(p) && answer_ended(p, 1) == old_ended(p);
        }
    }
    check(1, "cu 1 rand: la fel ca vechiul cod", same, format!("{} inceputuri de text comparate pe {} texte", compared, texts.len()));

    // 2. three lines, then an empty line
    let t = " Unu, primul rând.\nDoi.\n  Trei, ultimul.  \n\nAlt text care nu mai e răspuns.";
    let (at, a) = generate(t, 8);
    let want_at = t.find("\n\n").unwrap() + 2;
    check(2, "3 randuri + linie goala: 3 pastrate, oprire la linia goala", a == "Unu, primul rând.\nDoi.\nTrei, ultimul." && t.chars().take(at).collect::<String>().len() == want_at, format!("{:?}, oprit dupa {} caractere din {}", a, at, t.chars().count()));

    // 3. the model goes on with a new exchange by itself
    let t = " Da, așa e.\nIntrebare: Și apoi?\nRaspuns: Apoi nimic.\n";
    let (at, a) = generate(t, 8);
    let stop: String = t.chars().take(at).collect();
    check(3, "modelul continua cu `Intrebare:`: taiat inaintea ei, generarea oprita", a == "Da, așa e." && stop.ends_with("Intrebare:"), format!("{:?}, oprit la {:?}", a, stop));

    // 4. the limit of lines
    let t: String = (1..=12).map(|i| format!("rândul {}\n", i)).collect();
    let (at, a) = generate(&t, 8);
    let stop: String = t.chars().take(at).collect();
    check(4, "limita de 8 randuri: al 9-lea nu intra", a.lines().count() == 8 && a.ends_with("rândul 8") && stop.ends_with("rândul 8\n"), format!("{} randuri pastrate, oprit dupa {} caractere din {}", a.lines().count(), at, t.chars().count()));

    // 5. the history: written the way `answer_one` writes it, read back the same; an old history reads as before
    let pairs: Vec<(String, String)> = vec![
        ("Ce e un râu?".into(), "O apă care curge.\nPornește din munte.\nAjunge la mare.".into()),
        ("Și un lac?".into(), "O apă care stă.".into()),
        ("Fără răspuns?".into(), "".into()),
        ("Ultima?".into(), "Da.\nAtât.".into()),
    ];
    let hist: String = pairs.iter().map(|(q, a)| format!("{}{}\n{}{}\n\n", ASK_Q, q, ASK_A, a)).collect();
    let old_hist = "Intrebare: a\nRaspuns: b\n\nun rand ratacit\nIntrebare: c\nRaspuns: d\n\nRaspuns: fara intrebare\nIntrebare: e\n";
    check(5, "istoricul pe mai multe randuri: scris -> citit la fel; istoricul vechi ca inainte", history_turns(&hist) == pairs && history_turns(old_hist) == old_turns(old_hist), format!("{} perechi citite inapoi; istoricul vechi: {} perechi", history_turns(&hist).len(), history_turns(old_hist).len()));

    // 6. the exported file (diff 01) with an answer on 3 lines, for `compara_chat`
    let out = export_text(&history_turns(&hist)[..1]);
    println!("---- fisierul scos (cazul 6) ----\n{}---- sfarsit ----", out);
    if let Some(path) = std::env::args().nth(1) {
        std::fs::write(&path, &out).unwrap();
    }
    check(6, "fisierul scos: randurile de continuare sub `Răspuns:`", out == "Întrebare: Ce e un râu?\nRăspuns: O apă care curge.\nPornește din munte.\nAjunge la mare.\n", format!("{} octeti", out.len()));

    println!("{}", if failed == 0 { "TOATE TREC".to_string() } else { format!("{} PICA", failed) });
    std::process::exit(if failed == 0 { 0 } else { 1 });
}
