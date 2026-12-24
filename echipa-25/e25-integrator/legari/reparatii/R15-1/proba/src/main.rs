//! R15-1 on the host: the three programs as they are in the bindings (`vechi`) and repaired (`nou`), over the stand-in disk.
//! 1. every case of the bindings' scenarios, no fault: exit code, files, screen = Python's (asteptat.json);
//! 2. two runs in a row, each with one fault at every changing call: is a whole copy of the output always left?
//! 3. after the two, a run without faults must give the right file and leave no `.part` / `.vechi`.
mod vechi { pub mod construieste_r4; pub mod note_examene; pub mod note_r4; }
mod nou { pub mod construieste_r4; pub mod note_examene; pub mod note_r4; }
use cyber_user::{Disc, Pana, Taiat};
use note_r4::json::{self, V};
use note_r4::sha256::sha256_hex;
use std::{collections::BTreeMap, fs, panic, path::Path};

type Prog = fn() -> i64;
fn incarca(d: &mut Disc, real: &Path, at: &str) {
    d.dosare.insert(at.into());
    for e in fs::read_dir(real).unwrap() {
        let e = e.unwrap();
        let p = format!("{}/{}", at, e.file_name().to_str().unwrap());
        if e.path().is_dir() { incarca(d, &e.path(), &p) } else { d.fisiere.insert(p, fs::read(e.path()).unwrap()); }
    }
}
/// Exit code (None = the current stopped), the disk after, the changing calls, the screen.
fn ruleaza(p: Prog, d: &Disc, pana: Pana, args: &[String]) -> (Option<i64>, Disc, usize, String) {
    cyber_user::pune(d.clone(), pana, args);
    let r = panic::catch_unwind(p);
    let c = match r { Ok(c) => Some(c), Err(e) if e.is::<Taiat>() => None, Err(e) => panic::resume_unwind(e) };
    let (d, n, s) = cyber_user::ia();
    (c, d, n, s)
}
fn text<'a>(v: &'a V, k: &str) -> Option<&'a str> {
    match v.cheie(k) { Ok(V::Text(t)) => Some(t), _ => None }
}
fn cazuri(t: &str, nume: &str, dos: &str, prog: Prog) -> (usize, usize) {
    let mut d = Disc::default();
    incarca(&mut d, Path::new(&format!("{t}/tests/disk/{nume}/{dos}")), &format!("/disk/{dos}"));
    let want = json::citeste(&fs::read(format!("{t}/tests/{nume}/asteptat.json")).unwrap()).ok().unwrap();
    let list = String::from_utf8(d.fisiere[&format!("/disk/{dos}/cazuri.txt")].clone()).unwrap();
    let (mut n, mut bad) = (0, 0);
    for l in list.lines().filter(|l| !l.is_empty()) {
        let f: Vec<String> = l.split('\t').map(String::from).collect();
        let w = want.cheie(&f[0]).ok().unwrap();
        let mut args = vec![nume.to_string()];
        args.extend_from_slice(&f[2..]);
        let (cod, dupa, _, ecran) = ruleaza(prog, &d, Pana::Fara, &args);
        let base = format!("/disk/{dos}/{}/", f[0]);
        let ecran = ecran.replace(&base, "").replace("caractere, 0 s\n", "caractere, # s\n");
        let astept = format!("{}{}", text(w, "ecran").unwrap(), text(w, "mesaj").map_or(String::new(), |m| format!("{m}\n")));
        let noi: BTreeMap<&String, &Vec<u8>> = dupa.fisiere.iter().filter(|(k, _)| !d.fisiere.contains_key(*k)).collect();
        let bun = if let Ok(s @ V::Obiect(o)) = w.cheie("sume") {
            noi.len() == o.len() && noi.iter().all(|(k, v)| text(s, &k[base.len()..]) == Some(sha256_hex(v).as_str()))
        } else {
            match text(w, "fisier") {
                None => noi.is_empty(),
                Some(t) => noi.len() == 1 && noi.iter().all(|(k, v)| k[base.len()..] == *text(w, "iesire").unwrap() && String::from_utf8_lossy(v).replace(&base, "") == t),
            }
        };
        n += 1;
        if cod != Some(f[1].parse().unwrap()) || ecran != astept || !bun { bad += 1; println!("  {}\n  {nume} {}: diferit (cod {:?}, ecran {}, fisiere {})", ecran, f[0], cod, ecran == astept, bun); }
    }
    (n, bad)
}
/// Two faulted runs in a row over a disk where the watched file is there, whole, with an older content.
fn pene(t: &str, nume: &str, dos: &str, prog: Prog, caz: &str, iesire: &str) -> (usize, usize, usize, String) {
    let mut d = Disc::default();
    incarca(&mut d, Path::new(&format!("{t}/tests/disk/{nume}/{dos}")), &format!("/disk/{dos}"));
    let list = String::from_utf8(d.fisiere[&format!("/disk/{dos}/cazuri.txt")].clone()).unwrap();
    let l = list.lines().find(|l| l.split('\t').next() == Some(caz)).unwrap();
    let mut args = vec![nume.to_string()];
    args.extend(l.split('\t').skip(2).map(String::from));
    let x = format!("/disk/{dos}/{caz}/{iesire}");
    let (part, old) = (format!("{x}.part"), format!("{x}.vechi"));
    let (c, bun, _, _) = ruleaza(prog, &d, Pana::Fara, &args);
    assert_eq!(c, Some(0));
    let nou = bun.fisiere[&x].clone();
    let vechi = b"continutul dinainte, intreg".to_vec();
    let mut d0 = bun.clone();
    d0.fisiere.insert(x.clone(), vechi.clone());
    let intreg = |d: &Disc| [&x, &part, &old].iter().any(|p| d.fisiere.get(*p).is_some_and(|v| *v == nou || *v == vechi));
    let feluri: [fn(usize) -> Pana; 3] = [Pana::Taiere, Pana::Eroare, Pana::EroareDeLa];
    let (mut total, mut fara, mut nerefacut, mut prima) = (0, 0, 0, String::new());
    let n1 = ruleaza(prog, &d0, Pana::Fara, &args).2;
    for f1 in feluri { for k1 in 0..n1 {
        let (_, d1, _, _) = ruleaza(prog, &d0, f1(k1), &args);
        let n2 = ruleaza(prog, &d1, Pana::Fara, &args).2;
        for f2 in feluri { for k2 in 0..n2 {
            let (_, d2, _, _) = ruleaza(prog, &d1, f2(k2), &args);
            total += 1;
            if !intreg(&d1) || !intreg(&d2) {
                fara += 1;
                if prima.is_empty() { prima = format!("rularea 1 {:?}, rularea 2 {:?}", f1(k1), f2(k2)); }
            }
            let (c3, d3, _, _) = ruleaza(prog, &d2, Pana::Fara, &args);
            if c3 != Some(0) || d3.fisiere != bun.fisiere { nerefacut += 1; }
        } }
    } }
    (total, fara, nerefacut, prima)
}
fn main() {
    panic::set_hook(Box::new(|i| if !i.payload().is::<Taiat>() { eprintln!("{i}") }));
    let t = std::env::args().nth(1).expect("dosarul cu legarile desfacute");
    let p: [(&str, &str, Prog, Prog, &str, &str); 3] = [
        ("note-r4", "nr4", vechi::note_r4::porneste, nou::note_r4::porneste, "nota-002-bun", "nota.json"),
        ("note-examene", "ne", vechi::note_examene::porneste, nou::note_examene::porneste, "rat-016", "nota.json"),
        ("construieste-r4", "cr4", vechi::construieste_r4::porneste, nou::construieste_r4::porneste, "B2424-0000", "SHA256SUMS"),
    ];
    let repede = std::env::args().nth(2).is_some(); // without the two-fault part of construieste-r4 (~8 minutes)
    for (nume, dos, v, n, caz, ies) in p {
        for (cum, prog) in [("vechi", v), ("nou", n)] {
            let (c, bad) = cazuri(&t, nume, dos, prog);
            println!("{nume} [{cum}] fara pene: {} / {c} = Python", c - bad);
            if repede && nume == "construieste-r4" { continue }
            let (total, fara, neref, prima) = pene(&t, nume, dos, prog, caz, ies);
            println!("{nume} [{cum}] doua pene la rand ({caz}, {ies}): {total} combinatii, fara nicio copie intreaga: {fara}{}; nerefacute la a treia rulare: {neref}", if prima.is_empty() { String::new() } else { format!(" (prima: {prima})") });
        }
    }
}
