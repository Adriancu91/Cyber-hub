//! Unealtă de lucru (plin v7): wikitext pe intrarea standard → ce face `pune_piese` (câte piese, refuzat) pe ieșirea de erori,
//! textul cu piesele puse pe ieșire. `cargo run --release --example piese_un < articol.wikitext`
use std::io::Read;
fn main() {
    let mut s = String::new();
    std::io::stdin().read_to_string(&mut s).unwrap();
    let (o, p) = pachet_kronos::plin_piese::pune_piese(&s);
    eprintln!("{:?}", p);
    print!("{}", o);
}
