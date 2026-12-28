//! ```text
//! primire_jsonl --intrare <dosarul scris de compara_chat> --iesire <dosar nou>
//!               [--lasa lasa.txt] [--cuvinte-lasate cuvinte.txt]
//! ```
//! Modul JSONL al `primire_text` (0.2.0; rețeta `biblioteca/retete/chat-kronos/RETETA.md` v0.2). Citește
//! `kronos-primit.jsonl` și `adrian-scris.jsonl` scrise de `compara_chat` și caută în fiecare pereche (întrebare și
//! răspuns) aceleași lucruri ca la fișierele lui Adrian: `LEGATURA`, `DATE_OAMENI`, `NUME_OAMENI`. Nu schimbă nimic:
//! o pereche fără nimic găsit (sau ridicată prin lista „lasă”) e copiată în `raft/` rând cu rând, la octet.
//! - Eticheta fiecărui rând trebuie să fie cea a fișierului lui (`compara_chat::ETICHETA_KRONOS` în `kronos-primit.jsonl`,
//!   `ETICHETA_ADRIAN` în `adrian-scris.jsonl`); altfel oprire cu cod 1 — textul unui model nu poate trece drept text de om.
//! - Lista „lasă”: rânduri `<fișier>#<nr_indreptat> <amprentă>` scrise de Adrian (amprenta: `amprenta_pereche`, primele
//!   12 cifre hex; dacă perechea se schimbă, se verifică din nou).
//! - `--iesire` trebuie să nu existe sau să fie gol (nimic scris peste).
//! Scrie: `raft/kronos-primit.jsonl`, `raft/adrian-scris.jsonl`; `raport.txt` (pentru Adrian, pe TUF: fiecare pereche
//! oprită cu motivul și ce s-a găsit — poate conține un nume găsit, deci nu urcă în hub); `numaratori.json` (doar numere
//! și sume SHA-256, singurul fișier care poate urca în hub). Cod 0; 1 la o eroare.
use aduna_set::json::{citeste, Val};
use primire_text::{amprenta_pereche, parte, verifica_pereche};
use std::fmt::Write as _;

fn opreste(m: &str) -> ! {
    eprintln!("primire_jsonl: {}", m);
    std::process::exit(1)
}

fn citeste_lista(cale: &Option<String>) -> Vec<String> {
    match cale {
        None => Vec::new(),
        Some(c) => match std::fs::read_to_string(c) {
            Ok(t) => t.lines().map(|r| r.trim().to_string()).filter(|r| !r.is_empty() && !r.starts_with('#')).collect(),
            Err(_) => opreste(&format!("nu pot citi {}", c)),
        },
    }
}

const MOTIVE: [&str; 3] = ["LEGATURA", "DATE_OAMENI", "NUME_OAMENI"];

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let ia = |n: &str| a.iter().position(|x| x == n).and_then(|i| a.get(i + 1).cloned());
    let intrare = ia("--intrare").unwrap_or_else(|| opreste("lipsește --intrare"));
    let iesire = ia("--iesire").unwrap_or_else(|| opreste("lipsește --iesire"));
    let lasa: Vec<String> = citeste_lista(&ia("--lasa"));
    let lasate: Vec<String> = match ia("--cuvinte-lasate") {
        None => Vec::new(),
        c => citeste_lista(&c).iter().map(|w| w.to_lowercase()).collect(),
    };
    if let Ok(mut d) = std::fs::read_dir(&iesire) {
        if d.next().is_some() {
            opreste("--iesire nu e gol (nimic nu se scrie peste)");
        }
    }
    std::fs::create_dir_all(format!("{}/raft", iesire)).unwrap_or_else(|e| opreste(&e.to_string()));
    let mut raport = String::from("Primirea perechilor din chat (primire_jsonl, primire_text 0.2.0)\n");
    let mut num = String::from("{\n  \"versiune\": \"primire_text 0.2.0 (primire_jsonl)\",\n");
    let fisiere = [
        ("kronos-primit.jsonl", compara_chat::ETICHETA_KRONOS),
        ("adrian-scris.jsonl", compara_chat::ETICHETA_ADRIAN),
    ];
    for (k, (f, eticheta)) in fisiere.iter().enumerate() {
        let cale = format!("{}/{}", intrare, f);
        let t = std::fs::read_to_string(&cale).unwrap_or_else(|_| opreste(&format!("nu pot citi {} (UTF-8)", cale)));
        let (mut randuri, mut primite, mut ridicate) = (0usize, 0usize, 0usize);
        let mut oprite = [0usize; 3];
        let mut out = String::new();
        let _ = write!(raport, "\n{}:\n", f);
        for (i, r) in t.lines().enumerate() {
            if r.trim().is_empty() {
                continue;
            }
            randuri += 1;
            let v = citeste(r).unwrap_or_else(|e| opreste(&format!("{} rândul {}: {}", f, i + 1, e)));
            let et = v.camp("eticheta").and_then(|x| x.sir()).unwrap_or("");
            if et != *eticheta {
                opreste(&format!("{} rândul {}: eticheta nu e cea a fișierului", f, i + 1));
            }
            let q = v.camp("intrebare").and_then(|x| x.sir()).unwrap_or_else(|| opreste("rând fără „intrebare”"));
            let rs = v.camp("raspuns").and_then(|x| x.sir()).unwrap_or_else(|| opreste("rând fără „raspuns”"));
            let nr = match v.camp("nr_indreptat") {
                Some(Val::Num(n)) if *n >= 1.0 && n.fract() == 0.0 => *n as usize,
                _ => opreste(&format!("{} rândul {}: nr_indreptat lipsă", f, i + 1)),
            };
            let id = format!("{}#{}", f, nr);
            let g = verifica_pereche(q, rs, &lasate);
            if g.is_empty() {
                primite += 1;
                out.push_str(r);
                out.push('\n');
                continue;
            }
            let amp = amprenta_pereche(q, rs);
            if lasa.iter().any(|l| *l == format!("{} {}", id, amp)) {
                ridicate += 1;
                primite += 1;
                out.push_str(r);
                out.push('\n');
                let _ = writeln!(raport, "  perechea {}: primită (ridicată prin „lasă”, amprenta {})", nr, amp);
                continue;
            }
            let m = MOTIVE.iter().position(|x| *x == g[0].0).unwrap_or(0);
            oprite[m] += 1;
            let _ = writeln!(raport, "  perechea {}: OPRITĂ {} — în {}: {} (ca s-o lași: „{} {}” în lasa.txt)", nr, g[0].0, parte(g[0].1.rand), g[0].1.ce, id, amp);
            for (mm, gg) in g.iter().skip(1) {
                let _ = writeln!(raport, "      și {} — în {}: {}", mm, parte(gg.rand), gg.ce);
            }
        }
        std::fs::write(format!("{}/raft/{}", iesire, f), &out).unwrap_or_else(|e| opreste(&e.to_string()));
        let _ = write!(
            num,
            "  \"{}\": {{\"randuri\": {}, \"primite\": {}, \"ridicate_prin_lasa\": {}, \"oprite\": {{\"LEGATURA\": {}, \"DATE_OAMENI\": {}, \"NUME_OAMENI\": {}}}, \"sha256_intrare\": \"{}\", \"sha256_raft\": \"{}\"}}{}\n",
            f,
            randuri,
            primite,
            ridicate,
            oprite[0],
            oprite[1],
            oprite[2],
            pachet_kronos::sha256::sha256_hex(t.as_bytes()),
            pachet_kronos::sha256::sha256_hex(out.as_bytes()),
            if k == 0 { "," } else { "" }
        );
        let _ = writeln!(raport, "  rânduri {}, primite {} (din ele ridicate prin „lasă” {}), oprite {}", randuri, primite, ridicate, oprite.iter().sum::<usize>());
    }
    num.push_str("}\n");
    std::fs::write(format!("{}/raport.txt", iesire), &raport).unwrap_or_else(|e| opreste(&e.to_string()));
    std::fs::write(format!("{}/numaratori.json", iesire), &num).unwrap_or_else(|e| opreste(&e.to_string()));
    print!("{}", num);
}
