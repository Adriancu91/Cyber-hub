//! Stand-in for the OS's user library, for the host only: the calls the three programs make, over a disk kept in memory,
//! with a fault put at a chosen call. Written by e25-integrator (team 25); it is NOT the OS's library: the names, the
//! argument types and "rename does not write over a name" are taken from how the bindings use them.
use std::cell::RefCell;
use std::collections::BTreeMap;

pub const E_NOT_FOUND: i64 = -2;
pub const E_IS_DIR: i64 = -21;
pub const E_EXISTS: i64 = -17;
pub const E_IO: i64 = -5;

/// What happens at the calls that change the disk (create, write, sync, remove, rename), counted from 0.
#[derive(Clone, Copy, PartialEq, Debug)]
pub enum Pana {
    Fara,
    /// the current stops at call k (a write leaves half): nothing after it happens
    Taiere(usize),
    /// call k alone gives a disk error
    Eroare(usize),
    /// call k and every one after it give a disk error
    EroareDeLa(usize),
}
pub struct Taiat;

#[derive(Clone, Default)]
pub struct Disc {
    pub fisiere: BTreeMap<String, Vec<u8>>,
    pub dosare: std::collections::BTreeSet<String>,
}
struct Stare {
    d: Disc,
    pana: Pana,
    n: usize,
    fd: BTreeMap<u64, (String, usize)>,
    urm: u64,
    args: Vec<&'static str>,
    ecran: String,
}
thread_local! {
    static S: RefCell<Stare> = RefCell::new(Stare { d: Disc::default(), pana: Pana::Fara, n: 0, fd: BTreeMap::new(), urm: 3, args: Vec::new(), ecran: String::new() });
}
pub fn pune(d: Disc, pana: Pana, args: &[String]) {
    S.with(|s| {
        *s.borrow_mut() = Stare { d, pana, n: 0, fd: BTreeMap::new(), urm: 3, args: args.iter().map(|a| &*Box::leak(a.clone().into_boxed_str())).collect(), ecran: String::new() }
    })
}
/// The disk, how many changing calls there were, the screen.
pub fn ia() -> (Disc, usize, String) {
    S.with(|s| { let s = s.borrow(); (s.d.clone(), s.n, s.ecran.clone()) })
}
/// Counts a changing call; Some(error) = it fails now. On a cut: `half` is done first, then the run ends.
fn pas(half: impl FnOnce(&mut Disc)) -> Option<i64> {
    let cut = S.with(|s| {
        let mut s = s.borrow_mut();
        let k = s.n;
        s.n += 1;
        match s.pana {
            Pana::Taiere(x) if x == k => { half(&mut s.d); Err(()) }
            Pana::Eroare(x) if x == k => Ok(Some(E_IO)),
            Pana::EroareDeLa(x) if k >= x => Ok(Some(E_IO)),
            _ => Ok(None),
        }
    });
    match cut { Ok(r) => r, Err(()) => std::panic::panic_any(Taiat) }
}
fn cu<T>(f: impl FnOnce(&mut Stare) -> T) -> T { S.with(|s| f(&mut s.borrow_mut())) }
fn norm(p: &str) -> String { format!("/{}", p.split('/').filter(|x| !x.is_empty() && *x != ".").collect::<Vec<_>>().join("/")) }

pub fn stat(p: &str) -> i64 {
    let p = norm(p);
    cu(|s| if let Some(f) = s.d.fisiere.get(&p) { f.len() as i64 } else if s.d.dosare.contains(&p) { E_IS_DIR } else { E_NOT_FOUND })
}
pub fn open(p: &str) -> i64 {
    let r = stat(p);
    if r < 0 { return r }
    cu(|s| { let f = s.urm; s.urm += 1; s.fd.insert(f, (norm(p), 0)); f as i64 })
}
pub trait Fd { fn n(self) -> u64; }
impl Fd for i64 { fn n(self) -> u64 { self as u64 } }
impl Fd for u64 { fn n(self) -> u64 { self } }
pub fn read(fd: impl Fd, b: &mut [u8]) -> i64 {
    let fd = fd.n();
    cu(|s| {
        let Some((p, at)) = s.fd.get_mut(&fd) else { return -9 };
        let f = &s.d.fisiere[p];
        let n = b.len().min(f.len() - *at);
        b[..n].copy_from_slice(&f[*at..*at + n]);
        *at += n;
        n as i64
    })
}
pub fn close(fd: impl Fd) -> i64 { let fd = fd.n(); cu(|s| { s.fd.remove(&fd); 0 }) }
pub fn create(p: &str, dir: bool) -> i64 {
    if let Some(e) = pas(|_| ()) { return e }
    if stat(p) != E_NOT_FOUND { return E_EXISTS }
    cu(|s| { if dir { s.d.dosare.insert(norm(p)); } else { s.d.fisiere.insert(norm(p), Vec::new()); } 0 })
}
pub fn write(fd: u64, b: &[u8]) -> i64 {
    let p = cu(|s| s.fd[&fd].0.clone());
    if let Some(e) = pas(|d| d.fisiere.get_mut(&p).unwrap().extend_from_slice(&b[..b.len() / 2])) { return e }
    cu(|s| { s.d.fisiere.get_mut(&p).unwrap().extend_from_slice(b); b.len() as i64 })
}
pub fn sync(_p: &str) -> i64 { pas(|_| ()).unwrap_or(0) }
pub fn remove(p: &str) -> i64 {
    if let Some(e) = pas(|_| ()) { return e }
    cu(|s| if s.d.fisiere.remove(&norm(p)).is_some() { 0 } else { E_NOT_FOUND })
}
pub fn rename(a: &str, b: &str) -> i64 {
    if let Some(e) = pas(|_| ()) { return e }
    if stat(a) < 0 { return stat(a) }
    if stat(b) != E_NOT_FOUND { return E_EXISTS }
    cu(|s| { let f = s.d.fisiere.remove(&norm(a)).unwrap(); s.d.fisiere.insert(norm(b), f); 0 })
}
pub struct Mem { pub uptime_ms: u64 }
pub fn mem_info() -> Option<Mem> { Some(Mem { uptime_ms: 0 }) }
pub fn error_text(e: i64) -> &'static str {
    match e { E_NOT_FOUND => "nu exista", E_IS_DIR => "e un dosar", E_EXISTS => "exista deja", _ => "eroare de disc" }
}
pub fn args() -> impl Iterator<Item = &'static str> { cu(|s| s.args.clone()).into_iter() }
pub fn scrie(t: &str) { cu(|s| s.ecran.push_str(t)) }
#[macro_export] macro_rules! print { ($($a:tt)*) => { $crate::scrie(&format!($($a)*)) } }
#[macro_export] macro_rules! println { ($($a:tt)*) => { { $crate::scrie(&format!($($a)*)); $crate::scrie("\n") } } }
#[macro_export] macro_rules! entry { ($f:ident) => { pub fn porneste() -> i64 { $f() } } }
#[macro_export] macro_rules! heap_mare { ($($a:tt)*) => {} }
