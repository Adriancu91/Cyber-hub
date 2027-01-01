// Probe for trecerea 84 (e25-revizie-os), host build, written by us. Two pieces of logic, isolated:
// (1) P6-735's day files: `shift_hours` is taken word for word from the OS file (ruleaza.sh cuts it out into shift.rs);
//     the choice of the corrected file is the OS's, written again here in the same steps (today: from the clock at the
//     moment of the decision; with RO84-1: next to the answer's own original).
// (2) the list on cc24ac5 / main: does a row that reads the package run after `antrenare punct-deoparte` said NU?
//     Today only `antrenare punct-nou` reads the flag (T54-1); with RO84-2 the row itself is held back.
mod cyber_user {
    #[derive(Clone, Copy, Debug, PartialEq, Eq)]
    pub struct DateTime { pub year: u16, pub month: u8, pub day: u8, pub hour: u8, pub minute: u8, pub second: u8 }
}
include!("shift.rs");

fn dt(year: u16, month: u8, day: u8, hour: u8, minute: u8) -> cyber_user::DateTime {
    cyber_user::DateTime { year, month, day, hour, minute, second: 0 }
}

// DayFiles::path (kronos.rs at 3e33d25): `<dir>/<AAAA-LL-ZZ>_<model>-original.txt` / `-indreptat.txt`.
fn path(dir: &str, model: &str, corrected: bool, t: Option<cyber_user::DateTime>) -> String {
    let day = t.map(|t| format!("{:04}-{:02}-{:02}", t.year, t.month, t.day)).unwrap_or_else(|| String::from("fara-data"));
    format!("{}/{}_{}-{}.txt", dir, day, model, if corrected { "indreptat" } else { "original" })
}
// Today: `act(Keep)` / `fixed()` call `day.add(Kind::Corrected, ..)`, which takes `local_now()` again.
fn corrected_today(dir: &str, model: &str, _orig: &str, now: cyber_user::DateTime) -> String {
    path(dir, model, true, Some(now))
}
// RO84-1: `add_beside(orig, ..)`: the name of the original with `-indreptat.txt`.
fn corrected_fixed(dir: &str, model: &str, orig: &str, now: cyber_user::DateTime) -> String {
    match orig.strip_suffix("-original.txt") {
        Some(stem) => format!("{}-indreptat.txt", stem),
        None => path(dir, model, true, Some(now)),
    }
}
// RO84-1: the day of the title of a new file, from its name (verifica.sh V2 wants the day of the name there).
fn title_day(p: &str) -> String {
    let name = p.rsplit('/').next().unwrap_or(p);
    match name.split('_').next() {
        Some(d) if d.len() == 10 && d != "fara-data" => String::from(d),
        _ => String::from("fara data"),
    }
}

// The list (auto.rs): the rows `antrenare punct-deoparte` (its first line) then a row reading the package.
struct List { aside_refused: bool, list_refused: bool }
fn reads_package(cmd: &str) -> bool {
    let mut w = cmd.split_whitespace();
    w.next().is_some_and(|f| f.starts_with("test-placa")) && w.any(|a| a == "--start-pachet" || a == "--ferestre-pachet")
}
fn after_aside(l: &mut List, first_line: &str) {
    l.aside_refused = first_line.contains(": NU:");
}
// Today: only LIST_REFUSED holds back such a row.
fn row_runs_today(l: &List, cmd: &str, _ckpt_there: bool) -> bool {
    !(reads_package(cmd) && l.list_refused)
}
// RO84-2: also ASIDE_REFUSED, while a checkpoint is on the disk.
fn row_runs_fixed(l: &List, cmd: &str, ckpt_there: bool) -> bool {
    !(reads_package(cmd) && (l.list_refused || (l.aside_refused && ckpt_there)))
}

fn main() {
    let mut bad = 0;
    let mut check = |name: &str, ok: bool| {
        println!("{} {}", if ok { "TRECE" } else { "PICA " }, name);
        if !ok { bad += 1; }
    };
    let zone = 2; // Romania in winter (Setari); the clock keeps UTC
    // (1) shift_hours, the OS's own.
    check("shift_hours: 31 dec 23:30 UTC +2 = 1 ian 01:30 anul urmator", shift_hours(dt(2026, 12, 31, 23, 30), zone) == dt(2027, 1, 1, 1, 30));
    check("shift_hours: 1 mar 00:30 -2 = 29 feb (2028, bisect)", shift_hours(dt(2028, 3, 1, 0, 30), -2) == dt(2028, 2, 29, 22, 30));
    check("shift_hours: 1 mar 00:30 -2 = 28 feb (2027)", shift_hours(dt(2027, 3, 1, 0, 30), -2) == dt(2027, 2, 28, 22, 30));
    // An answer at 23:58 local (21:58 UTC), "lasa" at 00:02 local (22:02 UTC).
    let (dir, model) = ("/usb/kronos/discutii", "model_513_pas_193803_7dd7f930");
    let asked = shift_hours(dt(2027, 1, 1, 21, 58), zone);
    let decided = shift_hours(dt(2027, 1, 1, 22, 2), zone);
    let orig = path(dir, model, false, Some(asked));
    let pair_of = |p: &str| p.replacen("-indreptat.txt", "-original.txt", 1);
    check(&format!("originalul la 23:58 e al zilei 2027-01-01: {}", orig), orig.ends_with("2027-01-01_model_513_pas_193803_7dd7f930-original.txt"));
    let today = corrected_today(dir, model, &orig, decided);
    check(&format!("AZI: hotararea de la 00:02 merge langa originalul ei (are {})", today), pair_of(&today) == orig);
    let fixed = corrected_fixed(dir, model, &orig, decided);
    check(&format!("RO84-1: hotararea de la 00:02 merge langa originalul ei ({})", fixed), pair_of(&fixed) == orig);
    check("RO84-1: titlul fisierului indreptat are ziua din nume (2027-01-01)", title_day(&fixed) == "2027-01-01");
    let same_day = corrected_fixed(dir, model, &path(dir, model, false, Some(shift_hours(dt(2027, 1, 1, 10, 0), zone))), shift_hours(dt(2027, 1, 1, 10, 5), zone));
    check("RO84-1: in aceeasi zi numele e ca azi", same_day == corrected_today(dir, model, "", shift_hours(dt(2027, 1, 1, 10, 5), zone)));
    let no_clock = path(dir, model, false, None);
    check("RO84-1: fara ceas: fara-data, titlul `fara data`, ca azi", corrected_fixed(dir, model, &no_clock, decided).contains("/fara-data_") && title_day(&corrected_fixed(dir, model, &no_clock, decided)) == "fara data");
    // (2) the list of the night after: no `punct-nou`; punct-deoparte said NU (a `.nou` left by a cut copy).
    let row = "test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 240000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit --garda-scara --garda-creste 250";
    let mut l = List { aside_refused: false, list_refused: false };
    after_aside(&mut l, "antrenare punct-deoparte: NU: a ramas /disk/antrenare/deoparte/punct-513-pas193803.ck.nou de la o copie taiata; nu-l sterg (il poate sterge doar omul); nimic scris");
    check("AZI: dupa punct-deoparte NU, randul lung NU ruleaza (punct.ck e pe disc)", !row_runs_today(&l, row, true));
    check("RO84-2: dupa punct-deoparte NU, randul lung NU ruleaza (punct.ck e pe disc)", !row_runs_fixed(&l, row, true));
    let mut none = List { aside_refused: false, list_refused: false };
    after_aside(&mut none, "antrenare punct-deoparte: NU: niciun punct de copiat (fisier lipsa); nimic scris");
    check("RO84-2: fara punct pe disc, randul ruleaza ca azi", row_runs_fixed(&none, row, false) && row_runs_today(&none, row, false));
    for first in [
        "antrenare punct-deoparte: GATA: /disk/antrenare/punct-513/punct.ck (pasul 193803) copiat ...",
        "antrenare punct-deoparte: /disk/antrenare/punct-513/punct.ck e deja deoparte la ... (pasul 193803, sha256 b3f9..., aceeasi suma); nimic scris",
    ] {
        let mut ok = List { aside_refused: false, list_refused: false };
        after_aside(&mut ok, first);
        check(&format!("RO84-2: copia buna nu opreste nimic ({}...)", &first[..40]), row_runs_fixed(&ok, row, true));
    }
    check("RO84-2: un rand care nu citeste pachetul (antrenare punct-513) ruleaza", row_runs_fixed(&l, "antrenare punct-513", true));
    println!("{} picate", bad);
}
