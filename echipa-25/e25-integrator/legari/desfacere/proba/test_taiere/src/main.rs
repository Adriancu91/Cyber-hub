//! `desface` over a disk in memory: a run cut at every change (a rename in each of the states the OS's FAT leaves, R21-1), then a
//! second run, whole or cut the same way, then runs until it ends; when it refuses because of an incomplete set, the file it
//! names is deleted, as the message says. At the end: every file of the exam whole, none empty. Invented exams only.
mod desface;
use cyber_user::{Disc, Pana, Taiat};
use std::{collections::BTreeMap, fs, panic, path::Path};

fn incarca(d: &mut Disc, real: &Path, at: &str) {
    d.dosare.insert(at.into());
    for e in fs::read_dir(real).unwrap().flatten() {
        let p = format!("{}/{}", at, e.file_name().to_str().unwrap());
        if e.path().is_dir() { incarca(d, &e.path(), &p) } else { d.pune(&p, &fs::read(e.path()).unwrap()) }
    }
}
fn ruleaza(d: &Disc, pana: Pana, args: &[String]) -> (Option<i64>, Disc, usize, String) {
    cyber_user::pune(d.clone(), pana, args);
    let r = panic::catch_unwind(desface::porneste);
    let c = match r { Ok(c) => Some(c), Err(e) if e.is::<Taiat>() => None, Err(e) => panic::resume_unwind(e) };
    let (d, n, s) = cyber_user::ia();
    (c, d, n, s)
}
fn taieturi(d: &Disc, args: &[String]) -> Vec<Pana> {
    let n = ruleaza(d, Pana::Fara, args).2;
    let red = cyber_user::redenumiri();
    (0..n).map(Pana::Taiere).chain(red.into_iter().flat_map(|k| [Pana::TaiereIntre(k), Pana::TaiereGol(k)])).collect()
}
fn iesire(d: &Disc) -> BTreeMap<String, Vec<u8>> {
    d.fisiere().into_iter().filter(|(k, _)| k.starts_with("/gata/")).collect()
}

fn main() {
    panic::set_hook(Box::new(|i| if !i.payload().is::<Taiat>() { eprintln!("{i}") }));
    let t = std::env::args().nth(1).expect("dosarul cu legarea desfacuta");
    let mut d0 = Disc::default();
    incarca(&mut d0, Path::new(&format!("{t}/tests/disk/desface/desface/bun")), "/bun");
    let sume = fs::read_to_string(format!("{t}/tests/desface/SUME.txt")).unwrap();
    let mut rau = false;
    for r16_1 in [true, false] {
        d0.r16_1 = r16_1;
        for (exam, texte) in [("rationament", false), ("planificare", false), ("cod", false), ("context", true), ("context", false)] {
            let mut args: Vec<String> = ["desface", exam, &format!("/bun/{exam}"), "/gata"].map(String::from).into();
            if texte { args.extend(["--texte".into(), "/bun/texte.jsonl".into()]) }
            let (c, dupa, n, ecran) = ruleaza(&d0, Pana::Fara, &args);
            assert_eq!(c, Some(0), "{ecran}");
            let bun = iesire(&dupa);
            for (k, v) in &bun {
                let s = desface_examene::sha256::sha256_hex(v);
                assert!(sume.lines().any(|l| l.starts_with(&s) && l.ends_with(k.rsplit('/').next().unwrap())), "{k}: nu e suma lui Python");
            }
            // combinations; ended whole; ended with an empty file; refused for ever; helped by deleting what the message names; `.part` left; stranger's file hurt
            let (mut total, mut bune, mut goale, mut blocate, mut ajutate, mut part, mut strain) = (0, 0, 0, 0, 0, 0, 0);
            let mut prima = String::new();
            for p1 in taieturi(&d0, &args) {
                let d1 = ruleaza(&d0, p1, &args).1;
                for p2 in std::iter::once(Pana::Fara).chain(taieturi(&d1, &args)) {
                    let mut d = ruleaza(&d1, p2, &args).1;
                    d.pune("/strain", b"fisierul altcuiva");
                    total += 1;
                    let mut ajutor = 0;
                    let blocat = loop {
                        let (c, dupa, _, e) = ruleaza(&d, Pana::Fara, &args);
                        d = dupa;
                        if c == Some(0) { break false }
                        assert_eq!(c, Some(2), "{p1:?}, {p2:?}: {e}");
                        let i = iesire(&d);
                        if bun.keys().all(|k| i.get(k).is_some_and(|v| !v.is_empty())) { break false } // it says "exista deja" and they are all there
                        // the set is not complete: does the message say what to do?
                        match e.split("REFUZAT: ").nth(1).and_then(|m| m.split(' ').next()) {
                            Some(p) if e.contains("sterge-l si ruleaza din nou") && ajutor < 3 => { d.sterge(p); ajutor += 1 }
                            _ => break true,
                        }
                    };
                    let i = iesire(&d);
                    let intreg = bun.iter().all(|(k, v)| i.get(k) == Some(v));
                    blocate += blocat as u32;
                    ajutate += (ajutor > 0) as u32;
                    bune += (intreg && !blocat) as u32;
                    goale += i.iter().any(|(k, v)| v.is_empty() && !k.ends_with(".part")) as u32;
                    part += i.keys().any(|k| k.ends_with(".part")) as u32;
                    strain += (d.date("/strain") != Some(b"fisierul altcuiva")) as u32;
                    if (!intreg || blocat) && prima.is_empty() { prima = format!(" (prima: {p1:?}, {p2:?})") }
                }
            }
            println!("{exam}{} [remove {}] {n} schimbari pe disc; {total} combinatii: pana la capat toate fisierele = Python: {bune}{prima}; blocat (refuza mereu, setul nu e intreg): {blocate}, din toate cu un fisier gol sub numele bun: {goale}; dupa stergerea ceruta de mesaj: {ajutate}; un .part ramas langa fisierul intreg: {part}; fisierul altcuiva stricat: {strain}",
                if texte { " cu --texte" } else { "" }, if r16_1 { "cu R16-1" } else { "ca azi" });
            rau |= r16_1 && (bune != total || goale + blocate + strain > 0);
        }
    }
    std::process::exit(rau as i32);
}
