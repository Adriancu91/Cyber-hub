use cyber_telecomanda_legari::*;

fn text(log: &Log, now: u64) -> String {
    String::from_utf8(log.message(now)).unwrap()
}

/// The example of `PROTOCOL.md` §11, and the file it leaves.
#[test]
fn the_example_in_the_document() {
    let (mut log, mut file) = (Log::new(), String::new());
    file += &log.begin(1_000);
    file += &log.name("telefon").unwrap();
    file += &log.control(1_060, true).unwrap();
    file += &log.control(1_180, false).unwrap();
    file += &log.end(1_300, End::User).unwrap();
    for t in [2_000, 2_005, 2_009] {
        file += &log.refused(t).unwrap_or_default();
    }
    file += &log.begin(3_000);
    file += &log.name("calculator").unwrap();
    assert_eq!(text(&log, 3_030), "LEG 3030\ns 3000 30 0 acum calculator\nx 2000 2009 3\ns 1000 300 120 om telefon\n");
    assert_eq!(file, "+ 1000\nn telefon\nc 1060\nv 1180\n- om 1300\nx 2000 2000 1\nx 2005 2009 2\n+ 3000\nn calculator\n");
    // The power goes off, then the OS starts again.
    let again = Log::read(&file);
    assert_eq!(text(&again, 9_000), "LEG 9000\ns 3000 0 0 pana calculator\nx 2000 2009 3\ns 1000 300 120 om telefon\n");
}

#[test]
fn the_sign_follows_the_session() {
    let mut log = Log::new();
    assert_eq!(log.sign(5), None);
    log.begin(100);
    assert_eq!(log.sign(100), Some(Sign { control: false, text: "cineva privește".into() }));
    log.name("telefon");
    log.control(200, true);
    assert_eq!(log.sign(200 + 180), Some(Sign { control: true, text: "telefon are controlul de 3 min".into() }));
    log.control(400, false);
    assert_eq!(log.sign(100 + 3_720), Some(Sign { control: false, text: "telefon privește de 1 h 2 min".into() }));
    // A refused key meanwhile does not hide it.
    log.refused(500);
    assert!(log.sign(500).is_some());
    log.end(600, End::Stopped);
    assert_eq!(log.sign(600), None);
}

#[test]
fn a_name_shows_only_what_it_is() {
    assert_eq!(clean("  telefonul \t meu\n"), "telefonul meu");
    assert_eq!(clean("a\u{202e}b\u{200b}c\u{2066}\u{feff}\u{0}"), "abc");
    assert_eq!(clean("\u{200b} \u{3164}"), "");
    assert_eq!(clean(&"ț".repeat(90)).chars().count(), MAX_NAME);
    assert!(clean(&"ab ".repeat(90)).chars().count() <= MAX_NAME);
    let mut log = Log::new();
    log.begin(1);
    assert!(log.name("\u{202e}").is_none());
    assert!(log.name("unu").is_some());
    assert!(log.name("doi").is_none());
    assert!(text(&log, 1).ends_with(" unu\n"));
    // Nothing is written outside a session.
    log.end(2, End::Lost);
    assert!(log.name("x").is_none() && log.control(3, true).is_none() && log.end(3, End::User).is_none());
}

#[test]
fn many_wrong_keys_stay_small_and_push_no_session_out() {
    let (mut log, mut file) = (Log::new(), String::new());
    file += &log.begin(10);
    file += &log.end(20, End::User).unwrap();
    // Ten in a second, for an hour.
    for i in 0..36_000u64 {
        file += &log.refused(100 + i / 10).unwrap_or_default();
    }
    assert!(file.lines().count() <= 2 + 61, "{}", file.lines().count());
    assert_eq!(text(&log, 5_000), "LEG 5000\nx 100 3699 36000\ns 10 10 0 om \n");
    // One every two hours, for months: the session is still there.
    for i in 1..2_000u64 {
        log.refused(i * 7_200);
    }
    let t = text(&log, 0);
    assert_eq!(t.lines().filter(|l| l.starts_with('x')).count(), MAX_REFUSED);
    assert!(t.ends_with("s 10 10 0 om \n"));
    // What waited goes with the next line.
    let line = log.begin(99_999_999);
    assert!(line.ends_with("+ 99999999\n"));
}

#[test]
fn the_list_and_the_file_have_an_end() {
    let (mut log, mut file) = (Log::new(), String::new());
    for i in 0..500u64 {
        file += &log.begin(i * 100);
        file += &log.name(&format!("a {i}")).unwrap();
        file += &log.end(i * 100 + 50, End::Lost).unwrap();
        if log.long() {
            let before = text(&log, 7);
            file = log.whole();
            assert!(!log.long());
            assert_eq!(text(&Log::read(&file), 7), before);
        }
        assert!(file.lines().count() <= 4 * (MAX_SESSIONS + MAX_REFUSED) + 3);
    }
    assert_eq!(text(&log, 7).lines().count(), 1 + MAX_SESSIONS);
    assert_eq!(text(&Log::read(&file), 7), text(&log, 7));
}

/// Written again in the middle of a session: nothing is lost but what the control before the last one lasted.
#[test]
fn whole_during_a_session() {
    let mut log = Log::new();
    log.begin(100);
    log.name("telefon");
    log.control(110, true);
    let mut file = log.whole();
    file += &log.end(140, End::User).unwrap();
    assert_eq!(text(&Log::read(&file), 200), "LEG 200\ns 100 40 30 om telefon\n");
}

fn next(seed: &mut u64) -> u64 {
    *seed ^= *seed << 13;
    *seed ^= *seed >> 7;
    *seed ^= *seed << 17;
    *seed
}

/// Any bytes as a file, any calls in any order, any time: no panic, everything bounded, every answer well formed.
#[test]
fn a_million_broken_lines() {
    let mut s = 0x5EED_u64;
    let kinds = ["+", "n", "c", "v", "-", "s", "x", "", "zz", "- om", "- pana", "- acum"];
    let bits = ["7", "18446744073709551615", "-1", "0", "om", "cazut", "a\u{202e}b", "ț", "", " ", "99999999999999999999999", "1700000000"];
    let mut lines = 0;
    while lines < 1_000_000 {
        let mut file = String::new();
        for _ in 0..next(&mut s) % 2_000 {
            file += kinds[next(&mut s) as usize % kinds.len()];
            for _ in 0..next(&mut s) % 6 {
                file.push(' ');
                file += bits[next(&mut s) as usize % bits.len()];
            }
            if !next(&mut s).is_multiple_of(50) {
                file.push('\n');
            }
            lines += 1;
        }
        let mut log = Log::read(&file);
        for _ in 0..50 {
            let now = [0, 5, u64::MAX, 1_700_000_000, next(&mut s)][next(&mut s) as usize % 5];
            let line = match next(&mut s) % 6 {
                0 => Some(log.begin(now)),
                1 => log.name(bits[next(&mut s) as usize % bits.len()]),
                2 => log.control(now, next(&mut s).is_multiple_of(2)),
                3 => log.end(now, End::Stopped),
                4 => log.refused(now),
                _ => Some(log.whole()).filter(|w| !w.is_empty()),
            };
            assert!(line.is_none_or(|l| l.ends_with('\n')));
            let sign = log.sign(now);
            assert!(sign.is_none_or(|x| x.text.chars().count() < MAX_NAME + 60));
            let m = text(&log, now);
            assert!(m.lines().count() <= 1 + MAX_SESSIONS + MAX_REFUSED);
            for l in m.lines().skip(1) {
                let f: Vec<&str> = l.splitn(6, ' ').collect();
                assert!(f[1].parse::<u64>().is_ok() && f[2].parse::<u64>().is_ok() && f[3].parse::<u64>().is_ok(), "{l}");
                assert!(f[0] == "x" && f.len() == 4 || f[0] == "s" && f.len() == 6 && clean(f[5]) == f[5], "{l}");
            }
        }
        let now = 1;
        let before = text(&Log::read(&log.whole()), now);
        assert_eq!(text(&Log::read(&log.whole()), now), before);
    }
}

/// The file cut at any byte: all but the last line stays.
#[test]
fn cut_at_any_byte() {
    let (mut log, mut file) = (Log::new(), String::new());
    for i in 0..5u64 {
        file += &log.begin(1_000 * i);
        file += &log.name("țară").unwrap();
        file += &log.control(1_000 * i + 5, true).unwrap();
        file += &log.end(1_000 * i + 9, End::User).unwrap();
        file += &log.refused(1_000 * i + 500).unwrap_or_default();
    }
    for cut in 0..file.len() {
        let half = String::from_utf8_lossy(&file.as_bytes()[..cut]);
        let whole = &half[..half.rfind('\n').map_or(0, |i| i + 1)];
        let mut log = Log::read(&half);
        assert_eq!(text(&log, 1), text(&Log::read(whole), 1));
        // What comes after the power is back is not glued to the half line.
        let (from, end) = (log.begin(9_000), log.end(9_001, End::User).unwrap());
        assert_eq!(text(&Log::read(&format!("{half}{from}{end}")), 1), text(&log, 1));
    }
}
