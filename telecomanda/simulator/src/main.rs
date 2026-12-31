//! The stand-in OS: dials the relay (`laborator-tuf/releu/releu.py`), waits for a page, and plays a screen made by a
//! program through `telecomanda/PROTOCOL.md`. Everything on this machine; the key comes from a file made for the run.
//!
//!   os-de-proba --port P --cheie FILE [--scena tot|mouse|scris|derulare|fereastra|trasa|poza|liniste] [--ecran 1920x1080]
//!               [--scena kronos:DIR|intuneric:DIR|lumina:DIR]   the OS's own captures: see `capturi.rs`
//!               [--kib N --ms N]   a slow link: N KiB in a second and N ms, each way
//!               [--repede S]       the slow link becomes fast after S seconds
//!               [--plafon N]       at most N frames in a second, whatever the page asks (as while the GPU works)
//!               [--stie LIST]      the words of `SAL `, instead of all
//!               [--dosar DIR]      the folder of the files; [--copie FILE] = what Ctrl + C copies here
//!               [--memorie N]      its clipboard takes at most N bytes
//!               [--taste-azi]      its desktop knows only the keys of today's OS, and says which it does not (`NUT `)
//!               [--refuza WHY]     control is refused, with this reason
//!               [--jurnal FILE]    the list of the sessions is kept there from one start to the next
//!               [--semn]           the sign on the screen while a page is connected (blue: it looks, red: it has control)
//!               [--opreste S]      once: stopped from the computer after S seconds
//!               [--placa FILE]     the GPU at work, as the file says it: see `antrenare.rs`
//!               [--tremur N]       every row of the page late by 0 to N ms more, at random, still in order
//!               [--pica S] [--ingheata S] [--pierde N]   once: the link cut after S seconds; nothing sent any more after S
//!                                  seconds, the link still open; frame N lost on the way
//!               [--aparate FILE]   the list of the paired devices (`../imperechere`); each one's key opens a session too
//!               [--impereche [ADDRESS]] a code for a new device from the start (printed here, with the square to scan)
//!               [--tastatura FILE] what is pressed at the computer: a line for each key or command, see `perechi.rs`
//!               [--grabit N]       the life of the code goes N times faster
//!               [--lucru FILE]     what the OS works at, and so when control may be given: see `perechi.rs`
//!               [--avertizare]     control may be asked for while it works, with a warning first (`../avertizare`)
//!               [--rulare FILE]    the row of the list that runs: see `rulare.rs`; [--raport-lista FILE] the lines for its report
//!               [--cod FILE]       control asks for a code of the user's own too: see `cod.rs`
//!               [--vechi]          as today's OS: `CEC2`, no greeting with a version
//!               [--spune]          prints every row of the page, but the ones that only keep the session
//!               [--raport FILE]    one line of JSON for each session (numbers and the rows received, never the key)

mod antrenare;
mod cec2;
mod cod;
mod cripto;
mod dosar;
mod perechi;
mod rulare;
mod scena;

use cyber_telecomanda::Encoder;
use cyber_telecomanda_avertizare as warned;
use cyber_telecomanda_cod::{Door, Say};
use cyber_telecomanda_imperechere::{Keeper, Step};
use cyber_telecomanda_intrari::{ALT, CTRL, Event, Input, META, SHIFT, us_character};
use cyber_telecomanda_legari::{End, Log};
use cyber_telecomanda_plafon::Guard;
use cyber_telecomanda_schimb::Exchange;
use std::collections::VecDeque;
use std::io::{BufRead, BufReader, Read, Write};
use std::net::TcpStream;
use std::sync::Arc;
use std::sync::atomic::{AtomicUsize, Ordering::Relaxed};
use std::sync::mpsc::{RecvTimeoutError, Sender, channel};
use std::time::{Duration, Instant, SystemTime, UNIX_EPOCH};

type Res<T> = Result<T, Box<dyn std::error::Error>>;

struct Args {
    port: u16,
    key: Vec<u8>,
    scene: String,
    size: (usize, usize),
    kib: f64,
    fast_after: Option<f64>,
    delay: Duration,
    shake: u32,
    cap: u32,
    knows: String,
    folder: std::path::PathBuf,
    copy: Option<String>,
    memory: u32,
    few_keys: bool,
    refuse: Option<String>,
    tell: bool,
    old: bool,
    journal: Option<String>,
    sign: bool,
    stop: Option<f64>,
    board: Option<String>,
    cut: Option<f64>,
    freeze: Option<f64>,
    lose: Option<u32>,
    sizes: Vec<(f64, usize, usize)>,
    takes: Option<(usize, Duration)>,
    report: Option<String>,
    devices: Option<String>,
    pair: Option<String>,
    keyboard: Option<String>,
    hurry: u64,
    work: Option<String>,
    warn: bool,
    running: Option<String>,
    list_report: Option<String>,
    code: Option<String>,
}

fn args() -> Res<Args> {
    let all: Vec<String> = std::env::args().collect();
    let get = |name: &str| all.iter().position(|a| a == name).and_then(|i| all.get(i + 1)).cloned();
    let size = get("--ecran").unwrap_or("1920x1080".into());
    let (w, h) = size.split_once('x').ok_or("--ecran LxI")?;
    Ok(Args {
        port: get("--port").ok_or("lipseste --port")?.parse()?,
        key: std::fs::read(get("--cheie").ok_or("lipseste --cheie")?)?.trim_ascii().to_vec(),
        scene: get("--scena").unwrap_or("tot".into()),
        size: (w.parse()?, h.parse()?),
        kib: get("--kib").map_or(Ok(0.0), |v| v.parse())?,
        fast_after: get("--repede").map(|v| v.parse()).transpose()?,
        cap: get("--plafon").map_or(Ok(30), |v| v.parse())?,
        knows: get("--stie").unwrap_or("mouse,dreapta,rotita,text,taste,copiere,fisiere,legari,placa,termina".into()),
        folder: get("--dosar").unwrap_or(".".into()).into(),
        copy: get("--copie"),
        memory: get("--memorie").map_or(Ok(u32::MAX), |v| v.parse())?,
        few_keys: all.iter().any(|a| a == "--taste-azi"),
        refuse: get("--refuza"),
        delay: Duration::from_millis(get("--ms").map_or(Ok(0), |v| v.parse())?),
        shake: get("--tremur").map_or(Ok(0), |v| v.parse())?,
        cut: get("--pica").map(|v| v.parse()).transpose()?,
        freeze: get("--ingheata").map(|v| v.parse()).transpose()?,
        lose: get("--pierde").map(|v| v.parse()).transpose()?,
        // `--marimi 3:1280x720,6:2560x1440`: the screen has another size from that second on.
        sizes: get("--marimi").map_or(Ok(vec![]), |v| {
            let one = |p: &str| {
                let (at, size) = p.split_once(':')?;
                let (w, h) = size.split_once('x')?;
                Some((at.parse().ok()?, w.parse().ok()?, h.parse().ok()?))
            };
            v.split(',').map(|p| one(p).ok_or("--marimi S:LxI,...")).collect::<Result<_, _>>()
        })?,
        // `--ia-taste 300:2.5`: the program in the OS takes 300 keys, then none for 2.5 seconds, then all.
        takes: get("--ia-taste").map(|v| {
            let (keys, pause) = v.split_once(':').ok_or("--ia-taste N:S")?;
            Ok::<_, Box<dyn std::error::Error>>((keys.parse()?, Duration::from_secs_f64(pause.parse()?)))
        }).transpose()?,
        tell: all.iter().any(|a| a == "--spune"),
        old: all.iter().any(|a| a == "--vechi"),
        report: get("--raport"),
        journal: get("--jurnal"),
        sign: all.iter().any(|a| a == "--semn"),
        stop: get("--opreste").map(|v| v.parse()).transpose()?,
        board: get("--placa"),
        devices: get("--aparate"),
        pair: all.iter().position(|a| a == "--impereche").map(|i| all.get(i + 1).filter(|v| !v.starts_with("--")).cloned().unwrap_or_default()),
        keyboard: get("--tastatura"),
        hurry: get("--grabit").map_or(Ok(1), |v| v.parse())?,
        work: get("--lucru"),
        warn: all.iter().any(|a| a == "--avertizare"),
        running: get("--rulare"),
        list_report: get("--raport-lista"),
        code: get("--cod"),
    })
}

/// The OS's queue of keys, and a program that stops taking them for a while. As in the OS (`echipa-25/e25-integrator`,
/// `telecomanda/intrari`): a full queue is waited for one second, then the row stops where it is.
struct Keys {
    left: usize,
    pause: Duration,
    since: Option<Instant>,
    waiting: usize,
}

impl Keys {
    const QUEUE: usize = 60;

    fn new(takes: Option<(usize, Duration)>) -> Keys {
        let (left, pause) = takes.unwrap_or((usize::MAX, Duration::ZERO));
        Keys { left, pause, since: None, waiting: 0 }
    }

    /// Is there room for one more?
    fn push(&mut self) -> bool {
        if self.left > 0 {
            self.left -= 1;
            return true;
        }
        let since = *self.since.get_or_insert_with(Instant::now);
        if self.waiting == Self::QUEUE {
            std::thread::sleep(self.pause.saturating_sub(since.elapsed()).min(Duration::from_secs(1)));
        }
        if since.elapsed() >= self.pause {
            self.left = usize::MAX;
            return true;
        }
        let room = self.waiting < Self::QUEUE;
        self.waiting += usize::from(room);
        room
    }
}

fn random<const N: usize>() -> Res<[u8; N]> {
    let mut b = [0; N];
    std::fs::File::open("/dev/urandom")?.read_exact(&mut b)?;
    Ok(b)
}

/// Waits at the relay until a page joins.
fn wait_for_page(port: u16) -> Res<BufReader<TcpStream>> {
    let mut s = TcpStream::connect(("127.0.0.1", port))?;
    s.set_nodelay(true)?;
    s.write_all(b"GET /os HTTP/1.1\r\nHost: releu.test\r\nUpgrade: cyber-releu/1\r\nConnection: Upgrade\r\n\r\n")?;
    let mut r = BufReader::new(s);
    let mut line = String::new();
    loop {
        line.clear();
        if r.read_line(&mut line)? == 0 {
            return Err("releul a inchis".into());
        }
        match line.trim() {
            "ping" => r.get_mut().write_all(b"pong\n")?,
            "PERECHE" => return Ok(r),
            l if l.starts_with("HTTP/1.1 4") => return Err(l.to_string().into()),
            _ => {}
        }
    }
}

/// The link in one direction: when the last byte of each packet comes out at its end.
struct Link {
    free: Instant,
    kib: f64,
    fast: Option<Instant>,
}

impl Link {
    fn new(a: &Args, start: Instant) -> Link {
        Link { free: start, kib: a.kib, fast: a.fast_after.map(|s| start + Duration::from_secs_f64(s)) }
    }
    fn pass(&mut self, at: Instant, bytes: usize) -> Instant {
        let slow = self.kib > 0.0 && self.fast.is_none_or(|f| at < f);
        self.free = self.free.max(at) + Duration::from_secs_f64(if slow { bytes as f64 / (self.kib * 1024.0) } else { 0.0 });
        self.free
    }
}

/// The way out: records closed here, sent by a thread that plays the slow link.
struct Out {
    way: cripto::Way,
    to: Sender<(Instant, Vec<u8>)>,
    waiting: Arc<AtomicUsize>,
    frozen: bool,
}

impl Out {
    fn new(way: cripto::Way, mut s: TcpStream, mut link: Link, delay: Duration) -> Out {
        let (to, from) = channel::<(Instant, Vec<u8>)>();
        let waiting = Arc::new(AtomicUsize::new(0));
        let left = waiting.clone();
        std::thread::spawn(move || {
            for (at, bytes) in from {
                std::thread::sleep((link.pass(at, bytes.len()) + delay).saturating_duration_since(Instant::now()));
                left.fetch_sub(bytes.len(), Relaxed);
                if s.write_all(&bytes).is_err() {
                    break;
                }
            }
            let _ = s.shutdown(std::net::Shutdown::Both);
        });
        Out { way, to, waiting, frozen: false }
    }
    fn message(&mut self, body: &[u8]) {
        let mut all = (body.len() as u32).to_le_bytes().to_vec();
        all.extend_from_slice(body);
        for p in all.chunks(4096) {
            let r = self.way.seal(p);
            self.waiting.fetch_add(r.len(), Relaxed);
            if !self.frozen {
                let _ = self.to.send((Instant::now(), r));
            }
        }
    }
    fn text(&mut self, t: &str) {
        self.message(format!("TXT {t}").as_bytes());
    }
}

#[derive(Default)]
struct Numbers {
    frames: usize,
    bytes: usize,
    first: usize,
    ms: Vec<f64>,
    rows: Vec<String>,
    /// Every word a row of the page began with, whatever came of it.
    words: std::collections::BTreeMap<String, usize>,
    /// What the desktop did with them, and what was written in it.
    facts: Vec<String>,
    typed: String,
}

/// Seconds since 1970, as the list of the sessions wants them.
fn clock() -> u64 {
    SystemTime::now().duration_since(UNIX_EPOCH).map_or(0, |d| d.as_secs())
}

/// The list of the sessions, its file, and the sign on the screen.
struct Journal {
    log: Log,
    file: Option<String>,
    said: String,
}

impl Journal {
    fn open(file: Option<String>) -> Journal {
        let old = file.as_ref().and_then(|f| std::fs::read(f).ok()).unwrap_or_default();
        Journal { log: Log::read(&String::from_utf8_lossy(&old)), file, said: String::new() }
    }
    fn add(&mut self, lines: Option<String>) {
        if let (Some(f), Some(l)) = (&self.file, lines) {
            let _ = std::fs::OpenOptions::new().create(true).append(true).open(f).and_then(|mut f| f.write_all(l.as_bytes()));
        }
        if self.log.long() && let Some(f) = &self.file {
            let new = format!("{f}.nou");
            let _ = std::fs::write(&new, self.log.whole()).and_then(|()| std::fs::rename(&new, f));
        }
        self.sign();
    }
    /// The colour of the sign now; says it on the terminal when it changes.
    fn sign(&mut self) -> Option<u32> {
        let sign = self.log.sign(clock());
        let text = sign.as_ref().map_or("(nimic)", |s| &s.text);
        if text != self.said {
            println!("os-de-proba: semn: {text}");
            self.said = text.into();
        }
        sign.map(|s| if s.control { 0xD0432F } else { 0x2F7BE8 })
    }
}

/// The GPU's work, and what it lets the remote control do; both live longer than a session.
struct Board {
    guard: Guard,
    training: Option<antrenare::Training>,
}

fn session(a: &Args, first: bool, journal: &mut Journal, board: &mut Board, desk: &perechi::Shared, end: &mut End, mut r: BufReader<TcpStream>) -> Res<Numbers> {
    let mut s = r.get_ref().try_clone()?;
    let raw = s.try_clone()?;
    s.set_read_timeout(Some(Duration::from_secs(15)))?;
    let secret: [u8; 32] = random()?;
    let hello = [&cripto::x25519(&secret, &cripto::BASE)[..], &random::<16>()?].concat();
    s.write_all(&[b"CYBER-ECRAN 1\n", &hello[..]].concat())?;
    let mut page = [0; 48];
    r.read_exact(&mut page)?;
    let mut sealed = move || -> Res<([u8; 2], Vec<u8>)> {
        let mut len = [0; 2];
        r.read_exact(&mut len)?;
        let mut body = vec![0; u16::from_be_bytes(len) as usize];
        r.read_exact(&mut body)?;
        Ok((len, body))
    };
    // Whose key is it? The one from the file, the devices', the pairing's.
    let auth = sealed();
    let mut found = None;
    if let Ok((len, body)) = &auth {
        for (who, key) in [(perechi::Whose::Old, a.key.clone())].into_iter().chain(perechi::keys(desk)) {
            let ways = cripto::session(&key, &secret, &hello, &page);
            let (from, to) = (ways.0.key, ways.1.key);
            let (mut from_page, to_page) = ways;
            if from_page.open(*len, body).is_some_and(|p| p == b"AUTH") && perechi::good(desk, who, &from, &to) {
                found = Some((who, from_page, to_page));
                break;
            }
        }
    }
    let Some((who, mut from_page, to_page)) = found else {
        s.write_all(b"GRESIT\n")?;
        perechi::missed(desk);
        let line = journal.log.refused(clock());
        journal.add(line);
        return Err("cheie gresita".into());
    };
    let mut record = move || -> Res<Vec<u8>> {
        let (len, body) = sealed()?;
        from_page.open(len, &body).ok_or("record stricat".into())
    };
    s.set_read_timeout(None)?;
    let (tx, rx) = channel::<(Instant, String)>();
    let (delay, shake) = (a.delay, a.shake);
    let mut dice = u32::from_le_bytes(random()?);
    let start = Instant::now();
    let mut up = Link::new(a, start);
    std::thread::spawn(move || {
        let mut text = Vec::new();
        let mut at = Instant::now();
        while let Ok(p) = record() {
            text.extend_from_slice(&p);
            let here = up.pass(Instant::now(), p.len() + 18);
            while let Some(i) = text.iter().position(|&b| b == b'\n') {
                let line: Vec<u8> = text.drain(..=i).collect();
                dice = dice.wrapping_mul(1_664_525).wrapping_add(1_013_904_223);
                at = at.max(here + delay + Duration::from_millis(u64::from((dice >> 8) % (shake + 1))));
                let _ = tx.send((at, String::from_utf8_lossy(&line[..i]).into_owned()));
            }
        }
    });

    let mut out = Out::new(to_page, s, Link::new(a, start), delay);
    if let perechi::Whose::Pairing = who {
        return Ok(perechi::session(desk, &mut out, &rx));
    }
    out.text("OK: OS-ul de proba (ecranul e facut de un program)");
    let line = journal.log.begin(clock());
    journal.add(Some(line));
    // A paired device is called as it was when it was paired, whatever the page says now.
    if let Some(name) = perechi::name(desk, who) {
        let line = journal.log.name(&name);
        journal.add(line);
    }
    let mut keeper: Option<Keeper> = None;
    let (mut w, mut h) = a.size;
    let mut sizes = a.sizes.iter().filter(|_| first);
    let mut size_next = sizes.next();
    let mut keys = Keys::new(a.takes);
    let mut scene = scena::Scene::new(&a.scene, w, h);
    let mut enc = Encoder::new(w, h).map_err(|e| format!("{e:?}"))?;
    let (mut old, mut old_number) = (Vec::new(), 0u32);
    let mut steps = 0;
    let mut lines: VecDeque<(Instant, String)> = VecDeque::new();
    let mut n = Numbers::default();
    // The page speaks the new frame; view only for the whole session; may use mouse and keys now.
    let (mut new, mut locked, mut control) = (false, false, false);
    let (mut sent, mut acked) = (0u32, 0u32);
    let mut hands = Input::new(w as u16, h as u16);
    let mut events = Vec::new();
    let (mut exchange, mut folder, mut answers) = (Exchange::new(), dosar::Folder::new(a.folder.clone(), a.memory), Vec::new());
    // Where the user has just clicked or written: there the next frames begin.
    let mut look: Option<(Instant, usize, usize)> = None;
    let (mut period, mut budget) = (Duration::from_secs_f64(1.0 / f64::from(a.cap.min(15))), 65536);
    let mut said = None;
    if let Some(t) = &board.training {
        t.tell(&mut board.guard);
        board.guard.ask();
    }
    let mut next = start;
    let mut heard = start;
    let past = |limit: Option<f64>| first && limit.is_some_and(|s| start.elapsed().as_secs_f64() > s);
    let mut running = rulare::Running::new(a.running.clone());
    let mut guard = warned::Guard::new(a.warn);
    // The page can ask for the control code; nothing else than the warning stood against the control it asked for.
    let (mut door, mut knows_code, mut go) = (Door::default(), false, false);
    let seconds = || rulare::EARLIER + perechi::seconds(desk);
    let report = |g: &mut warned::Guard| for l in g.lines() {
        println!("os-de-proba: raport: {l}");
        if let Some(f) = &a.list_report {
            let _ = std::fs::OpenOptions::new().create(true).append(true).open(f).and_then(|mut f| writeln!(f, "{l}"));
        }
    };
    // What is written in the stand-in terminal since the last `Enter`.
    let mut command = String::new();
    let password = format!("{:06}", u32::from_le_bytes(random()?) % 1_000_000);
    'session: loop {
        let next_wake = if exchange.ready() { Instant::now() } else { next };
        let wake = lines.front().map_or(next_wake, |l| l.0.min(next_wake)).max(Instant::now() + Duration::from_micros(200));
        match rx.recv_timeout(wake.saturating_duration_since(Instant::now()).min(Duration::from_millis(20))) {
            Ok(l) => lines.push_back(l),
            Err(RecvTimeoutError::Timeout) => {}
            Err(RecvTimeoutError::Disconnected) => break,
        }
        running.look(seconds());
        // Taken back by the OS: the same for every reason.
        let mut taken: Option<String> = None;
        match guard.step(seconds(), &running.work) {
            warned::Step::Stay => {}
            warned::Step::Say(m) => out.message(m.as_bytes()),
            warned::Step::Warn(m) => {
                hands.release(&mut events);
                for e in events.drain(..) {
                    scene.hand(&e, &mut n.facts, &mut n.typed);
                }
                exchange.release(&mut folder);
                out.message(m.as_bytes());
            }
            warned::Step::End(why) => taken = Some(why.into()),
        }
        while taken.is_none() && lines.front().is_some_and(|l| l.0 <= Instant::now()) {
            let line = lines.pop_front().unwrap().1;
            heard = Instant::now();
            let mut f = line.split(' ');
            let word = f.next().unwrap_or("");
            *n.words.entry(word.into()).or_default() += 1;
            // Every row but the ones that keep the session, as it comes: for the proof of the hidden page.
            if a.tell && !matches!(word, "viu" | "primit" | "ritm") {
                println!("os-de-proba: rand {}", if word == "cod" { "cod ..." } else { &line }.chars().take(60).collect::<String>());
            }
            let rest = &line[line.len().min(word.len() + 1)..];
            // Not asked for again below: the same lock holds the clock and the code.
            let (seconds_now, mut password_next) = (seconds(), false);
            let mut num = || f.next().and_then(|v| v.parse::<i64>().ok()).unwrap_or(0);
            match word {
                "salut" if !a.old && rest.starts_with("1 cec3") => {
                    (new, locked) = (true, rest.ends_with(" doar-vedere"));
                    out.message(format!("SAL 1 cec3 {}{}", a.knows, [(a.warn, ",avertizare"), (a.code.is_some(), ",cod")].map(|w| if w.0 { w.1 } else { "" }).concat()).as_bytes());
                    out.message(b"MOD vedere");
                    enc.reset();
                    said = None;
                }
                // Never more than was sent: after a change of size the numbers start again, and the answer to an old frame may
                // still be on its way.
                "primit" if new => acked = acked.max((num() as u32).min(sent)),
                "ritm" if new => {
                    period = Duration::from_secs_f64(1.0 / num().clamp(1, i64::from(a.cap.min(30))) as f64);
                    budget = num().max(0) as usize;
                }
                "cadru-intreg" => {
                    enc.reset();
                    old.clear();
                }
                // A picture now, although the frames are stopped while the GPU works.
                "poza" if new && a.knows.contains("placa") => {
                    enc.reset();
                    board.guard.ask();
                }
                "nume" if new => {
                    let line = journal.log.name(rest);
                    journal.add(line);
                }
                "legari" if new => out.message(&journal.log.message(clock())),
                "viu" if new => out.message(format!("VIU {rest}").as_bytes()),
                "verifica" => {
                    let (number, sum) = if new { enc.sent() } else { (old_number, cyber_telecomanda::screen_hash(&old, w, h)) };
                    out.message(&[&b"HSH "[..], &number.to_le_bytes(), &sum.to_le_bytes()].concat());
                }
                "control" if locked => out.text("REFUZAT: sesiunea e doar pentru privit"),
                "control" if perechi::may(desk, who, &a.work).is_err() => {
                    out.text(&format!("CONTROL REFUZAT: {}", perechi::may(desk, who, &a.work).unwrap_err()));
                }
                "control" if a.refuse.is_some() => out.text(&format!("CONTROL REFUZAT: {}", a.refuse.as_deref().unwrap_or(""))),
                "control" if !control => match guard.ask(seconds(), &running.work, new && rest.split(' ').any(|w| w == "avertizare")) {
                    warned::Ask::Go => (go, knows_code) = (true, new && rest.split(' ').any(|w| w == "cod")),
                    warned::Ask::Warn(m) => {
                        knows_code = rest.split(' ').any(|w| w == "cod");
                        out.message(m.as_bytes());
                    }
                    warned::Ask::Refuse(why) => out.text(&format!("CONTROL REFUZAT: {why}")),
                },
                "control" => out.text("CONTROL OK"),
                "stiu" | "da" | "nu" if new && a.warn && !locked => match guard.answer(seconds(), &line, &running.work) {
                    warned::Answer::Nothing => {}
                    warned::Answer::Go => go = true,
                    warned::Answer::Warn(m) => out.message(m.as_bytes()),
                    warned::Answer::End(why) => taken = Some(why.into()),
                    warned::Answer::Do(warned::Held::Key { code, modifiers }) => {
                        for down in [true, false] {
                            events.push(Event::Key { code: code.clone(), down, again: false, modifiers });
                        }
                    }
                    warned::Answer::Do(warned::Held::Command(c)) => n.facts.push(format!("comanda {c}")),
                },
                "cod" if new && a.code.is_some() && !locked && !control => {
                    let said = desk.lock().unwrap().code.look(&mut door, seconds_now, rest);
                    match said {
                        Say::Go => password_next = true,
                        Say::Ask(m) => out.message(m.as_bytes()),
                        Say::Refuse(why) => out.text(&format!("CONTROL REFUZAT: {why}")),
                    }
                }
                "parola" if !locked && rest == password && let Err(why) = {
                    let desk = desk.lock().unwrap();
                    door.begin(seconds_now, &desk.code.kept)
                } => {
                    out.text(&format!("CONTROL REFUZAT: {why}"));
                }
                "parola" if !locked && rest == password && let Err(why) = guard.begin(seconds(), &running.work) => {
                    out.text(&format!("CONTROL REFUZAT: {why}"));
                }
                "parola" if !locked && rest == password => {
                    control = true;
                    keeper = a.work.as_ref().map(|_| Keeper::new(perechi::seconds(desk)));
                    let line = journal.log.control(clock(), true);
                    journal.add(line);
                    out.text("CONTROL OK");
                    if new { out.message(b"MOD control") }
                }
                "parola" => out.text("REFUZAT: parola gresita"),
                // The files begun go on until their end, but for them there is no control any more.
                "vedere" if new && rest == "termina" && a.knows.contains("termina") => {
                    guard.end(seconds(), "vedere");
                    exchange.finish(control);
                    if control {
                        control = false;
                        println!("os-de-proba: vedere termina la {:.1} s", start.elapsed().as_secs_f64());
                        let line = journal.log.control(clock(), false);
                        journal.add(line);
                    }
                    hands.release(&mut events);
                    out.text("VEDERE: controlul e oprit, fisierele incepute se termina");
                    out.message(b"MOD vedere");
                }
                "vedere" => {
                    guard.end(seconds(), "vedere");
                    control = false;
                    let line = journal.log.control(clock(), false);
                    journal.add(line);
                    hands.release(&mut events);
                    exchange.release(&mut folder);
                    out.text("VEDERE: controlul e oprit");
                    if new { out.message(b"MOD vedere") }
                }
                "m" | "r" | "k" | "t" | "sus" | "atingere" | "text" | "tasta" if !control => out.text("REFUZAT: fara control"),
                "pune" | "ia" if new && !guard.files() && rest.split(' ').nth(1) == Some("fisier") => {
                    out.message(format!("NUA {} placa lucreaza: fisierele asteapta", rest.split(' ').next().unwrap_or("")).as_bytes());
                }
                w if new && Exchange::knows(w) => {
                    if !exchange.allows(w, control) {
                        out.text("REFUZAT: fara control");
                    } else if exchange.row(&line, &mut folder, &mut answers).is_err() {
                        n.facts.push(format!("refuzat {:?}", &line[..line.len().min(60)]));
                        out.text("REFUZAT: rand gresit");
                    }
                    answers.drain(..).for_each(|m| out.message(&m));
                }
                "m" | "r" | "k" | "t" | "sus" | "atingere" | "text" | "tasta"
                    if match guard.row(seconds(), &line, &running.work) {
                        warned::Gate::Do => false,
                        warned::Gate::Drop => {
                            n.facts.push(format!("oprit {word}"));
                            true
                        }
                        warned::Gate::Ask(m) => {
                            out.message(m.as_bytes());
                            true
                        }
                        warned::Gate::Refuse(why) => {
                            out.text(&format!("REFUZAT: {why}"));
                            true
                        }
                    } => {}
                "m" | "r" | "k" | "t" | "sus" if new => {
                    n.rows.push(line.clone());
                    if let Err(e) = hands.row(&line, &mut events) {
                        n.facts.push(format!("refuzat {e:?}"));
                        out.text("REFUZAT: rand gresit");
                    }
                }
                "atingere" => {
                    n.rows.push(line.clone());
                    scene.click(num().max(0) as usize, num().max(0) as usize);
                }
                "text" => {
                    n.rows.push(line.clone());
                    rest.chars().for_each(|c| scene.write(c));
                }
                "tasta" => n.rows.push(line.clone()),
                "stare" => out.text(&format!("STARE: OS de proba, merge de {} s, scena {}", start.elapsed().as_secs(), a.scene)),
                "reporneste" if control && running.work != warned::Work::Free => out.text("REFUZAT: placa lucreaza; opreste intai rularea"),
                "opreste-antrenarea" if control && a.running.is_some() => match guard.command(seconds(), word, &running.work) {
                    warned::Gate::Do => n.facts.push("comanda opreste-antrenarea".into()),
                    warned::Gate::Ask(m) => out.message(m.as_bytes()),
                    _ => {}
                },
                "opreste-antrenarea" if control => out.text("ANTRENARE: nu ruleaza nimic (OS de proba)"),
                "reporneste" if control => out.text("REPORNESC: OS-ul de proba inchide sesiunea"),
                "gata" => {
                    *end = End::User;
                    break 'session;
                }
                _ => out.text("REFUZAT: rand necunoscut"),
            }
            if std::mem::take(&mut go) {
                match door.ask(seconds_now, &desk.lock().unwrap().code.kept, knows_code) {
                    Say::Go => password_next = true,
                    Say::Ask(m) => out.message(m.as_bytes()),
                    Say::Refuse(why) => out.text(&format!("CONTROL REFUZAT: {why}")),
                }
            }
            if password_next {
                println!("os-de-proba: parola {password}");
                out.text("CONTROL: scrie parola de pe ecranul OS-ului (aici, din terminal)");
            }
            if let (Some(k), false) = (&mut keeper, matches!(word, "viu" | "primit" | "ritm")) {
                k.input(perechi::seconds(desk));
            }
            for mut e in events.drain(..) {
                let full = match &mut e {
                    Event::Text(t) => {
                        let all = t.chars().count();
                        *t = t.chars().take_while(|_| keys.push()).collect();
                        t.chars().count() < all
                    }
                    Event::Key { code, down: true, .. } if !matches!(code.as_str(), "ShiftLeft" | "ShiftRight" | "ControlLeft" | "ControlRight") => !keys.push(),
                    _ => false,
                };
                if full {
                    n.facts.push("plina".into());
                    out.text("REFUZAT: coada tastaturii e plina");
                    if !matches!(&e, Event::Text(t) if !t.is_empty()) {
                        continue;
                    }
                }
                if let Event::Key { code, down, again, modifiers } = &e
                    && a.few_keys
                    && !known_today(code, *modifiers)
                {
                    if *down && !again {
                        n.facts.push(format!("nestiuta {code} {modifiers}"));
                        out.message(format!("NUT {} {code} {modifiers}", hands.last()).as_bytes());
                    }
                    continue;
                }
                scene.hand(&e, &mut n.facts, &mut n.typed);
                match &e {
                    Event::Text(t) => command.push_str(t),
                    Event::Key { code, down: true, modifiers, .. } if modifiers & CTRL == 0 && a.running.is_some() => match code.as_str() {
                        "Enter" => {
                            let line = std::mem::take(&mut command);
                            let gate = if rulare::stops(&line) { guard.command(seconds(), &line, &running.work) } else { warned::Gate::Do };
                            match gate {
                                warned::Gate::Do => n.facts.push(format!("comanda {line}")),
                                warned::Gate::Ask(m) => out.message(m.as_bytes()),
                                _ => {}
                            }
                        }
                        "Backspace" => drop(command.pop()),
                        _ => command.extend(us_character(code, modifiers & SHIFT != 0)),
                    },
                    Event::Key { code, down: true, modifiers: CTRL, .. } if code == "KeyC" => {
                        // The program copies; the page hears that there is something new, not what.
                        folder.clip = a.copy.as_ref().and_then(|f| std::fs::read_to_string(f).ok()).unwrap_or_default();
                        if a.knows.contains("copiere") {
                            out.message(b"COP ");
                        }
                    }
                    Event::Key { code, down: true, modifiers: CTRL, .. } if code == "KeyV" => {
                        n.facts.push(format!("lipit {}", folder.clip.len()));
                        n.typed.push_str(&folder.clip);
                    }
                    _ => {}
                }
                if matches!(e, Event::Button { down: true, .. } | Event::Key { down: true, .. } | Event::Text(_)) {
                    let (x, y) = scene.eye(!matches!(e, Event::Button { .. }));
                    look = Some((Instant::now(), x, y));
                }
            }
        }
        if let Some(why) = taken {
            control = false;
            let line = journal.log.control(clock(), false);
            journal.add(line);
            guard.end(seconds(), &why);
            hands.release(&mut events);
            for e in events.drain(..) {
                scene.hand(&e, &mut n.facts, &mut n.typed);
            }
            exchange.release(&mut folder);
            out.text(&format!("CONTROL OPRIT: {why}"));
            if new { out.message(b"MOD vedere") }
        }
        report(&mut guard);
        if exchange.ready() && let Some(m) = exchange.next(&mut folder) {
            out.message(&m);
        }
        let now = Instant::now();
        if let Some(&(_, nw, nh)) = size_next.filter(|s| start.elapsed().as_secs_f64() > s.0) {
            size_next = sizes.next();
            (w, h) = (nw, nh);
            println!("os-de-proba: ecranul are {w} x {h}");
            hands.release(&mut events);
            for e in events.drain(..) {
                scene.hand(&e, &mut n.facts, &mut n.typed);
            }
            n.facts.push(format!("marime {w} {h}"));
            scene = scena::Scene::new(&a.scene, w, h);
            enc = Encoder::new(w, h).map_err(|e| format!("{e:?}"))?;
            hands = Input::new(w as u16, h as u16);
            (sent, acked) = (0, 0);
            (old, look) = (Vec::new(), None);
        }
        if past(a.cut) {
            println!("os-de-proba: tai legatura");
            raw.shutdown(std::net::Shutdown::Both)?;
            break;
        }
        if past(a.stop) {
            // The page must not come back by itself.
            out.text("OPRIT: de la calculator");
            *end = End::Stopped;
            break;
        }
        if perechi::gone(desk, who) {
            out.text("OPRIT: aparatul a fost scos");
            *end = End::Stopped;
            break;
        }
        if let (Some(k), true) = (&mut keeper, control || exchange.finishing()) {
            let w = perechi::work(&a.work);
            match k.step(perechi::seconds(desk), w.left > 0, w.free.is_none()) {
                Step::Stay => {}
                Step::Notice(s) => out.text(&format!("CONTROLUL SE INCHEIE in {s} s: porneste lucrul pe placa")),
                Step::NoLonger => out.text("controlul ramane: lucrul pe placa nu mai porneste"),
                Step::End(why) => {
                    guard.end(seconds(), why);
                    control = false;
                    let line = journal.log.control(clock(), false);
                    journal.add(line);
                    hands.release(&mut events);
                    for e in events.drain(..) {
                        scene.hand(&e, &mut n.facts, &mut n.typed);
                    }
                    exchange.release(&mut folder);
                    out.text(&format!("CONTROL OPRIT: {why}"));
                    if new { out.message(b"MOD vedere") }
                }
            }
        }
        if new && heard.elapsed() > Duration::from_secs(30) {
            println!("os-de-proba: 30 s fara niciun rand, inchid sesiunea");
            break;
        }
        if let Some(t) = &board.training {
            t.tell(&mut board.guard);
            let state = board.guard.state();
            if said != Some(state) && new && a.knows.contains("placa") {
                said = Some(state);
                out.message(&state.message());
                println!("os-de-proba: placa: {state:?} {:?}", board.guard.verdict());
            }
        }
        // An OS that knows the new greeting waits one second for it before it falls back to `CEC2`.
        if now < next || !new && !a.old && start.elapsed() < Duration::from_secs(1) {
            continue;
        }
        out.frozen = past(a.freeze);
        // The brake: two frames not yet confirmed, or (today's OS) what the network holds.
        if new && sent.wrapping_sub(acked) >= 2 || !new && out.waiting.load(Relaxed) > 65536 {
            next = now + Duration::from_millis(1);
            continue;
        }
        if !board.guard.start(antrenare::now()) {
            next = now + Duration::from_millis(1);
            continue;
        }
        while steps < (start.elapsed().as_secs_f64() * f64::from(scena::STEPS)) as u32 {
            scene.advance();
            steps += 1;
        }
        let moved = scene.draw();
        if a.sign && let Some(color) = journal.sign() {
            for r in 0..16 {
                scene.picture[r * w + w / 2 - 80..][..160].fill(color);
            }
        }
        let t = Instant::now();
        let mut buf = Vec::new();
        let mut more = false;
        if new {
            if let Some((_, x, y)) = look.filter(|l| l.0.elapsed() < Duration::from_millis(300)) {
                enc.look_at(x, y);
            }
            let made = enc.frame(&scene.picture, w, moved.as_slice(), hands.last(), budget, &mut buf).map_err(|e| format!("{e:?}"))?;
            more = made.is_some_and(|s| s.more);
            sent = enc.number();
        } else if let Some(b) = cec2::frame(&old, &scene.picture, w, h, old_number + 1) {
            old_number += 1;
            old.clone_from(&scene.picture);
            buf = b;
        }
        if !buf.is_empty() {
            n.ms.push(t.elapsed().as_secs_f64() * 1e3);
            n.frames += 1;
            n.bytes += buf.len();
            if n.frames == 1 {
                n.first = buf.len();
            }
            if first && a.lose == Some(sent) {
                println!("os-de-proba: pierd cadrul {sent}");
            } else {
                out.message(&buf);
            }
        }
        board.guard.done(antrenare::now(), !buf.is_empty(), more);
        if let (Some(t), false) = (&board.training, buf.is_empty()) {
            t.frame();
        }
        next = now + period;
    }
    // However the session ended, nothing stays down.
    guard.end(seconds(), "legatura s-a incheiat");
    report(&mut guard);
    n.facts.push(format!("sfarsit: tinute {}", hands.keys().len() + hands.buttons().count_ones() as usize));
    hands.release(&mut events);
    for e in events.drain(..) {
        scene.hand(&e, &mut n.facts, &mut n.typed);
    }
    exchange.release(&mut folder);
    if let Some(f) = &a.report {
        std::fs::write(format!("{f}.copiat"), &folder.clip)?;
        std::fs::write(format!("{f}.scris"), &n.typed)?;
    }
    n.facts.push(format!("ramase {}", hands.keys().len() + hands.buttons().count_ones() as usize));
    Ok(n)
}

/// The keys that the OS's keyboard driver has today (`echipa-25/e25-integrator/legari/telecomanda/RASPUNSURI.md`, number 2).
fn known_today(code: &str, modifiers: u8) -> bool {
    match code {
        "ShiftLeft" | "ShiftRight" | "ControlLeft" | "ControlRight" => true,
        _ if modifiers & (ALT | META) != 0 => false,
        _ if modifiers & CTRL != 0 => modifiers == CTRL && code.starts_with("Key"),
        "ArrowLeft" | "ArrowRight" | "ArrowUp" | "ArrowDown" | "Home" | "End" => modifiers & SHIFT == 0,
        "Enter" | "Backspace" | "Tab" | "Escape" | "Delete" | "F1" => true,
        _ => us_character(code, false).is_some(),
    }
}

/// The inside of a JSON string.
fn json(s: &str) -> String {
    s.chars().map(|c| if c < ' ' || c == '"' || c == '\\' { format!("\\u{:04x}", c as u32) } else { c.into() }).collect()
}

fn main() -> Res<()> {
    let a = args()?;
    println!("os-de-proba: pornit, scena {}, {} x {}{}", a.scene, a.size.0, a.size.1, if a.old { ", ca OS-ul de azi" } else { "" });
    let mut journal = Journal::open(a.journal.clone());
    let mut board = Board { guard: Guard::new(), training: a.board.clone().map(antrenare::Training::start) };
    let desk = perechi::start(&a);
    for turn in 0.. {
        let r = match wait_for_page(a.port) {
            Ok(r) => r,
            Err(e) => {
                println!("os-de-proba: {e}; sun din nou");
                std::thread::sleep(Duration::from_millis(500));
                continue;
            }
        };
        let mut end = End::Lost;
        let done = session(&a, turn == 0, &mut journal, &mut board, &desk, &mut end, r);
        let line = journal.log.end(clock(), end);
        journal.add(line);
        match done {
            Ok(mut n) => {
                n.ms.sort_by(f64::total_cmp);
                let line = format!(
                    "{{\"scena\":\"{}\",\"cadre\":{},\"octeti\":{},\"primul\":{},\"codor_ms\":{:.2},\"randuri\":{:?},\"cuvinte\":{:?},\"fapte\":{:?},\"text\":\"{}\"}}",
                    a.scene, n.frames, n.bytes, n.first, n.ms.get(n.ms.len() / 2).unwrap_or(&0.0), n.rows, n.words, n.facts, json(&n.typed)
                );
                println!("os-de-proba: sesiune gata, {} cadre, {} octeti", n.frames, n.bytes);
                if let Some(f) = &a.report {
                    writeln!(std::fs::OpenOptions::new().create(true).append(true).open(f)?, "{line}")?;
                }
            }
            Err(e) => println!("os-de-proba: sesiune oprita: {e}"),
        }
        std::thread::sleep(Duration::from_millis(300));
    }
    Ok(())
}
