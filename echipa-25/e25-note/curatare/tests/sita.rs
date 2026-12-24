//! §5: sita, față de martorul Python (`vectori/sita.jsonl.z`, de la `unelte/fa_vectori_sita.py`): raportul și rezumatul
//! identice la octet; cu `CURATARE_SITA=…` se poate da alt fișier (de ex. textele UD, nesalvate în hub).

use curatare::dubluri::citeste_docs;
use curatare::jurnal::{obiect_plat, Val};
use curatare::sita::sita;

fn sir(v: &[(String, Val)], k: &str) -> String {
    match v.iter().find(|(x, _)| x == k) {
        Some((_, Val::Sir(s))) => s.iter().collect(),
        _ => panic!("lipsește {}", k),
    }
}

#[test]
fn identic_cu_martorul() {
    let f = std::env::var("CURATARE_SITA")
        .unwrap_or_else(|_| String::from(concat!(env!("CARGO_MANIFEST_DIR"), "/vectori/sita.jsonl.z")));
    let z = std::fs::read(f).unwrap();
    let s = String::from_utf8(pdf_text_r4::inflate::flate(&z).unwrap()).unwrap();
    let (mut n, mut rau) = (0, 0);
    for r in s.split('\n').filter(|r| !r.is_empty()) {
        let v = obiect_plat(r).unwrap();
        let docs = citeste_docs(&sir(&v, "intrare")).unwrap();
        let (rap, rez) = sita(&docs, &sir(&v, "raft"));
        n += 1;
        if rap != sir(&v, "raport") || rez != sir(&v, "rezumat") {
            rau += 1;
            if rau <= 3 {
                for (a, b) in rap.split('\n').zip(sir(&v, "raport").split('\n')) {
                    if a != b {
                        eprintln!("colecția {}:\n crate:  {}\n martor: {}", n, a, b);
                    }
                }
                if rez != sir(&v, "rezumat") {
                    eprintln!(" rezumat crate: {}\n martor: {}", rez, sir(&v, "rezumat"));
                }
            }
        }
    }
    eprintln!("identice: {} din {}", n - rau, n);
    assert!(n >= 100 && rau == 0);
}

#[test]
fn reguli_pe_scurt() {
    let tab = curatare::limba::Tabel::nou();
    let j = |s: &str| curatare::sita::judeca(&tab, s, "ro");
    assert_eq!(j("").1, ["GOL"]);
    assert_eq!(j("unu doi trei").1, ["SCURT"]);
    let bun = "Dimineața am plecat devreme spre gară, fiindcă trenul spre Iași pleca la șapte. Bunica ne-a pus în traistă \
               pâine caldă, brânză și câteva mere din grădină. Pe drum am văzut o căruță încărcată cu lemne.";
    assert_eq!(j(bun).0, "trece");
    let m = format!("{} {}", bun, "[[x]] {{Format|a|b|c}} <ref>y</ref> &nbsp; ''z'' ".repeat(6));
    assert!(j(&m).1.contains(&"MARCAJ"));
    assert!(j(&format!("{} [[x]]", bun)).1.contains(&"MARCAJ_PUTIN"));
    assert!(j("Mere se poate referi la:\n* mere, fructe din grădină\n* Mere, sat din județul nostru\n* Mere, film vechi \
               despre o livadă\nMai multe cuvinte ca să treacă de pragul celor douăzeci și cinci de cuvinte ale sitei")
        .1
        .contains(&"SENSURI"));
    let en = "We left early in the morning because the train was due at seven. The old man fixed the fence and then sat \
              down to rest in the shade.";
    assert!(j(en).1.contains(&"LIMBA"));
    assert!(j(&bun[..bun.len() - 1]).1.contains(&"TAIAT"));
}
