//! Unealtă de lucru: o pagină de discuții (wikitext pe intrarea standard) → firele, cu desfacerea veche și cu cea plină.
use std::io::Read;
fn main() {
    let mut s = String::new();
    std::io::stdin().read_to_string(&mut s).unwrap();
    let plin = Some(pachet_kronos::plin::Optiuni { formule: pachet_kronos::plin::Formule::Latex, cod: true });
    for d in [None, plin] {
        let o = pachet_kronos::discutii::Optiuni { desfacere: d, ..Default::default() };
        let (f, _) = pachet_kronos::discutii::fire_cu(&s, &o);
        for x in f {
            for r in x.raspunsuri.iter() {
                println!("{:?}", r.text);
            }
            println!("Q {:?}", x.intrebare);
        }
        println!("=====");
    }
}
