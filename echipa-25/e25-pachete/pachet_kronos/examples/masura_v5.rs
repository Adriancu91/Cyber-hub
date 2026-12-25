//! Unealtă de măsură (plin v5, nota centrului 25 dec 17:17): `desface --wikitext arhiva > w.jsonl`, apoi
//! `cargo run --release --example masura_v5 -- w.jsonl` → numărătorile pieselor de tabel, ale refuzurilor, ale
//! rândurilor de marcaj scoase și ale steagurilor scrise ca țară (doar numere, pe ieșire JSON).
use pachet_kronos::json::{self, Json};
use std::io::BufRead;
fn main() {
    let f = std::env::args().nth(1).expect("w.jsonl");
    let r = std::io::BufReader::new(std::fs::File::open(&f).unwrap());
    let (mut art, mut cu_piese, mut piese, mut refuz, mut resturi, mut cu_resturi, mut steaguri, mut cu_steaguri, mut tabele) =
        (0u64, 0u64, 0u64, 0u64, 0u64, 0u64, 0u64, 0u64, 0u64);
    for l in r.lines() {
        let l = l.unwrap();
        let v = json::citeste(&l).unwrap();
        let Some(Json::Text(t)) = v.cheie("text") else { continue };
        let d = pachet_kronos::plin::desface_plin(t);
        art += 1;
        if d.piese_tabel > 0 {
            cu_piese += 1;
            piese += d.piese_tabel as u64;
        }
        refuz += d.piese_refuzate as u64;
        resturi += d.resturi_tabel as u64;
        cu_resturi += (d.resturi_tabel > 0) as u64;
        steaguri += d.steaguri as u64;
        cu_steaguri += (d.steaguri > 0) as u64;
        tabele += d.tabele as u64;
    }
    println!(
        "{{\"articole\": {}, \"articole_cu_piese_puse\": {}, \"piese_puse\": {}, \"articole_cu_piese_refuzate\": {}, \"randuri_marcaj_scoase\": {}, \"articole_cu_randuri_marcaj_scoase\": {}, \"steaguri_scrise_ca_tara\": {}, \"articole_cu_steaguri\": {}, \"tabele_desfacute\": {}}}",
        art, cu_piese, piese, refuz, resturi, cu_resturi, steaguri, cu_steaguri, tabele
    );
}
