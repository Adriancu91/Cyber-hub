//! Unealtă de lucru (plin v13): două ieșiri `desface --plin` ale aceleiași arhive → articolele în care dublările „X X”
//! (`pachet_kronos::semne`) au crescut, cu rândurile noi care le au. Doar pentru citit în sesiune; nimic în hub.
use pachet_kronos::json::{self, Json};
use std::io::BufRead;
fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    let ra = std::io::BufReader::new(std::fs::File::open(&a[0]).unwrap());
    let rb = std::io::BufReader::new(std::fs::File::open(&a[1]).unwrap());
    for (la, lb) in ra.lines().zip(rb.lines()) {
        let (la, lb) = (la.unwrap(), lb.unwrap());
        if la == lb {
            continue;
        }
        let (va, vb) = (json::citeste(&la).unwrap(), json::citeste(&lb).unwrap());
        let (Some(Json::Text(ta)), Some(Json::Text(tb))) = (va.cheie("text"), vb.cheie("text")) else { continue };
        let (sa, sb) = (pachet_kronos::semne::semne(ta), pachet_kronos::semne::semne(tb));
        if sb.dublari > sa.dublari {
            let Some(Json::Text(t)) = vb.cheie("title") else { continue };
            println!("== {} (+{})", t, sb.dublari - sa.dublari);
            let vechi: std::collections::HashSet<&str> = ta.split('\n').collect();
            for r in tb.split('\n') {
                if !vechi.contains(r) && pachet_kronos::semne::semne(r).dublari > 0 {
                    println!("   {}", r.chars().take(200).collect::<String>());
                }
            }
        }
    }
}
