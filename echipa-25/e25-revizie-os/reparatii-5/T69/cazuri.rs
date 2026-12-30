
// Cazurile T69 (scrise de e25-revizie-os). Asteptarea = ce ar trebui sa vada omul in fereastra.
fn main() {
    let cases: &[(&str, Option<&str>)] = &[
        // cele 12 ale lui P6-685 (trebuie sa ramana la fel)
        ("Ana are mere. Ion are pe", Some("Ana are mere.")),
        ("Ana are mere.", None),
        ("fara niciun punct aici", None),
        ("Vine? Da! Si apoi pleaca", Some("Vine? Da!")),
        ("Pretul e 1.5 lei si", None),
        ("El a spus \"Gata.\" Apoi a", Some("El a spus \"Gata.\"")),
        ("Asa (pe scurt.) si mai", Some("Asa (pe scurt.)")),
        ("Stai... ce e", Some("Stai...")),
        ("... si apoi", None),
        ("Prima linie.\nA doua linie fara", Some("Prima linie.")),
        ("Știu că e așa… Și totuși ț", Some("Știu că e așa…")),
        ("a.b.c fara capat", None),
        // noi: lista numerotata (un numar urmat de punct nu e sfarsit de propozitie)
        ("1. Deschizi fereastra si apoi apesi pe", None),
        ("Pasii sunt:\n1. Deschizi fereastra\n2. Apesi pe", None),
        ("Asa se face. 1. Deschizi fereastra si", Some("Asa se face.")),
        // noi: anul la capat de propozitie ramane sfarsit
        ("S-a intamplat in 2026. Apoi a", Some("S-a intamplat in 2026.")),
    ];
    let mut bad = 0;
    for (t, want) in cases {
        let got = cut_at_sentence(t);
        let ok = got.as_deref() == *want;
        if !ok { bad += 1; }
        println!("{} {:?} -> {:?} (asteptat {:?})", if ok { "OK    " } else { "GRESIT" }, t, got, want);
    }
    println!("T69: {} din {} gresite", bad, cases.len());
    std::process::exit(if bad == 0 { 0 } else { 1 });
}
