//! Testele uneltei `compara_chat`. Toate textele sunt inventate de sesiune (niciun text adevărat al lui Adrian sau
//! al lui Kronos). SIMULARE pe procesor.
use compara_chat::*;

const ORIGINAL: &str = "Întrebare: Ce culoare are cerul senin?\nRăspuns: Cerul senin este albastru.\n\
Întrebare: Câte zile are o săptămână?\nRăspuns: O săptămână are opt zile.\n\
Întrebare: Ce face apa la zero grade?\nRăspuns: Apa fierbe.\n\
\n\
Întrebare: Unde răsare soarele?\nRăspuns: Soarele răsare la răsărit.\n\
Întrebare: Câte picioare are un cal?\nRăspuns: Un cal are patru picioare.\n\
\n\
Întrebare: Ce este o masă?\nRăspuns: O masă masă masă.\n";

/// Exemplul de mână din PREDICTIE.md: 3 lăsate, 1 îndreptată, 1 scoasă cu totul, 1 scoasă prin răspuns gol, 1 adăugată.
const INDREPTAT: &str = "Întrebare: Ce culoare are cerul senin?\nRăspuns: Cerul senin este albastru.\n\
Întrebare: Câte zile are o săptămână?\nRăspuns: O săptămână are șapte zile.\n\
\n\
Întrebare: Unde răsare soarele?\nRăspuns: Soarele răsare la răsărit.\n\
Întrebare: Câte picioare are un cal?\nRăspuns: Un cal are patru picioare.\n\
\n\
Întrebare: Ce este o masă?\nRăspuns:\n\
\n\
Întrebare: Ce bea pisica?\nRăspuns: Pisica bea apă.\n";

fn feluri(r: &Rezultat) -> Vec<Fel> {
    r.soarta.iter().map(|s| s.fel).collect()
}

#[test]
fn t01_sha256_valorile_din_standard() {
    assert_eq!(sha256_hex(b""), "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855");
    assert_eq!(sha256_hex(b"abc"), "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
    assert_eq!(
        sha256_hex(b"abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq"),
        "248d6a61d20638b8e5c026930c3e6039a33ce45964ff2167f6ecedd419db06c1"
    );
}

#[test]
fn t02_fisier_fara_nicio_schimbare() {
    let i = ruleaza(ORIGINAL, ORIGINAL);
    let n = &i.rezultat.numere;
    assert_eq!((n.lasate, n.indreptate, n.scoase, n.adaugate, n.mutate), (6, 0, 0, 0, 0));
    assert_eq!(n.rata_la_mie(), Some(0));
    assert_eq!(i.kronos_primit.lines().count(), 6);
    assert_eq!(i.adrian_scris, "");
    assert!(i.numaratori_json.contains("\"rata_greselilor\": {\"greseli\": 0, \"din\": 6, \"la_mie\": 0}"));
}

#[test]
fn t03_exemplul_de_mana() {
    let i = ruleaza(ORIGINAL, INDREPTAT);
    let n = &i.rezultat.numere;
    assert_eq!(
        feluri(&i.rezultat),
        vec![Fel::Lasata, Fel::Indreptata, Fel::Scoasa, Fel::Lasata, Fel::Lasata, Fel::ScoasaRaspunsGol]
    );
    assert_eq!((n.lasate, n.indreptate, n.scoase, n.scoase_raspuns_gol, n.adaugate), (3, 1, 2, 1, 1));
    assert_eq!((n.greseli(), n.din(), n.rata_la_mie()), (3, 6, Some(500)));
    assert_eq!(n.mutate, 0);
    assert_eq!(i.rezultat.adaugate, vec![6]);
    // răspunsul îndreptat: 5 cuvinte vechi, 5 noi, 4 păstrate
    let s = &i.rezultat.soarta[1];
    assert_eq!((s.cuvinte_vechi, s.cuvinte_noi, s.cuvinte_pastrate), (5, 5, 4));
    assert!(i.raport.contains("= 3 / 6 = 500 la mie"));
    assert!(i.raport.contains("perechea 3: scoasă\n"));
    assert!(i.raport.contains("perechea 6: scoasă (răspuns lăsat gol)"));
}

#[test]
fn t04_pereche_mutata() {
    // prima pereche mutată la sfârșit: nimic altceva nu se schimbă
    let mutat = "Întrebare: Câte zile are o săptămână?\nRăspuns: O săptămână are opt zile.\n\
Întrebare: Ce face apa la zero grade?\nRăspuns: Apa fierbe.\n\
Întrebare: Unde răsare soarele?\nRăspuns: Soarele răsare la răsărit.\n\
Întrebare: Câte picioare are un cal?\nRăspuns: Un cal are patru picioare.\n\
Întrebare: Ce este o masă?\nRăspuns: O masă masă masă.\n\
Întrebare: Ce culoare are cerul senin?\nRăspuns: Cerul senin este albastru.\n";
    let i = ruleaza(ORIGINAL, mutat);
    let n = &i.rezultat.numere;
    assert_eq!((n.lasate, n.indreptate, n.scoase, n.adaugate, n.mutate), (6, 0, 0, 0, 1));
    assert_eq!(i.rezultat.soarta[0].nr_indreptat, Some(6));
    assert!(i.raport.contains("perechea 1: lăsată; în fișierul tău e perechea 6"));
}

#[test]
fn t05_doua_perechi_mutate_si_una_indreptata() {
    let a = "Întrebare: unu?\nRăspuns: a\nÎntrebare: doi?\nRăspuns: b\nÎntrebare: trei?\nRăspuns: c\nÎntrebare: patru?\nRăspuns: d\n";
    let b = "Întrebare: patru?\nRăspuns: d\nÎntrebare: trei?\nRăspuns: c schimbat\nÎntrebare: unu?\nRăspuns: a\nÎntrebare: doi?\nRăspuns: b\n";
    let n = ruleaza(a, b).rezultat.numere;
    assert_eq!((n.lasate, n.indreptate, n.scoase, n.adaugate, n.mutate), (3, 1, 0, 0, 2));
}

#[test]
fn t06_intrebare_usor_schimbata() {
    // 6 cuvinte, unul schimbat: 1 × 4 ≤ 6 → aceeași pereche (P2)
    let a = "Întrebare: Ce culoare are cerul senin vara?\nRăspuns: Albastru deschis.\n";
    let b = "Întrebare: Ce culoare are cerul senin iarna?\nRăspuns: Albastru deschis.\n";
    let i = ruleaza(a, b);
    let n = &i.rezultat.numere;
    assert_eq!((n.lasate, n.scoase, n.adaugate, n.intrebari_usor_schimbate), (1, 0, 0, 1));
    assert!(i.rezultat.soarta[0].intrebare_usor_schimbata);
    assert!(i.raport.contains("întrebarea ușor schimbată"));
    // doar literă mare și punctuație, întrebare scurtă: depărtare 0 → aceeași pereche
    let n = ruleaza("Întrebare: Ce este apa?\nRăspuns: Un lichid.\n", "Întrebare: ce este apa\nRăspuns: Un lichid.\n").rezultat.numere;
    assert_eq!((n.lasate, n.intrebari_usor_schimbate), (1, 1));
}

#[test]
fn t07_intrebare_schimbata_mult_nu_se_potriveste() {
    // 5 cuvinte, 3 schimbate: 3 × 4 > 5 → scoasă + adăugată
    let a = "Întrebare: Câte zile are o săptămână?\nRăspuns: Șapte.\n";
    let b = "Întrebare: Câte luni are un an?\nRăspuns: Douăsprezece.\n";
    let n = ruleaza(a, b).rezultat.numere;
    assert_eq!((n.lasate, n.indreptate, n.scoase, n.adaugate, n.intrebari_usor_schimbate), (0, 0, 1, 1, 0));
    assert_eq!(n.rata_la_mie(), Some(1000));
    // întrebare scurtă (3 cuvinte) cu un cuvânt schimbat: nu se potrivește
    let n = ruleaza("Întrebare: Ce este apa?\nRăspuns: Un lichid.\n", "Întrebare: Ce este focul?\nRăspuns: O ardere.\n").rezultat.numere;
    assert_eq!((n.scoase, n.adaugate), (1, 1));
}

#[test]
fn t08_raspuns_gol() {
    // 1: Kronos n-a răspuns, Adrian scrie → îndreptată; 2: amândouă goale → scoasă (gol);
    // 3: Adrian șterge răspunsul → scoasă (gol); nouă fără răspuns → nu intră nicăieri
    let a = "Întrebare: prima?\nRăspuns:\nÎntrebare: a doua?\nÎntrebare: a treia?\nRăspuns: ceva greșit\n";
    let b = "Întrebare: prima?\nRăspuns: un răspuns bun\nÎntrebare: a doua?\nRăspuns:   \nÎntrebare: a treia?\nÎntrebare: a patra?\n";
    let i = ruleaza(a, b);
    let n = &i.rezultat.numere;
    assert_eq!(feluri(&i.rezultat), vec![Fel::Indreptata, Fel::ScoasaRaspunsGol, Fel::ScoasaRaspunsGol]);
    assert_eq!((n.lasate, n.indreptate, n.scoase, n.scoase_raspuns_gol, n.adaugate, n.adaugate_fara_raspuns), (0, 1, 2, 2, 0, 1));
    assert_eq!((n.cuvinte_vechi, n.cuvinte_noi, n.cuvinte_pastrate), (0, 3, 0));
    assert_eq!(i.adrian_scris.lines().count(), 1);
    assert_eq!(i.kronos_primit, "");
    assert_eq!(i.rezultat.adaugate_fara_raspuns, vec![4]);
}

#[test]
fn t09_diacritice_cu_sedila() {
    // ş ţ (sedilă) în original, ș ț (virgulă) în fișierul îndreptat: aceeași întrebare, același răspuns
    let a = "Întrebare: Ce face peştele în baltă şi ce ţine?\nRăspuns: Peştele înoată şi ţine apa. Ştie Ţara.\n";
    let b = "Întrebare: Ce face peștele în baltă și ce ține?\nRăspuns: Peștele înoată și ține apa. Știe Țara.\n";
    let i = ruleaza(a, b);
    let n = &i.rezultat.numere;
    assert_eq!((n.lasate, n.indreptate, n.scoase, n.adaugate, n.intrebari_usor_schimbate), (1, 0, 0, 0, 0));
    assert_eq!(normalizeaza("ş ţ Ş Ţ"), "ș ț Ș Ț");
    // la ieșire textul e cu virgulă
    assert!(i.kronos_primit.contains("Peștele înoată și ține apa. Știe Țara."));
}

#[test]
fn t10_fisier_gol() {
    let i = ruleaza("", "");
    let n = &i.rezultat.numere;
    assert_eq!((n.lasate, n.indreptate, n.scoase, n.adaugate, n.din()), (0, 0, 0, 0, 0));
    assert_eq!(n.rata_la_mie(), None);
    assert!(i.numaratori_json.contains("\"la_mie\": null"));
    assert!(i.raport.contains("nu se poate socoti"));
    // originalul gol, fișierul îndreptat cu perechi: toate adăugate, rata tot nu se socotește
    let n = ruleaza("\n\n", ORIGINAL).rezultat.numere;
    assert_eq!((n.adaugate, n.rata_la_mie()), (6, None));
    // fișierul îndreptat gol: toate scoase
    let n = ruleaza(ORIGINAL, "").rezultat.numere;
    assert_eq!((n.scoase, n.scoase_raspuns_gol, n.rata_la_mie()), (6, 0, Some(1000)));
}

#[test]
fn t11_spatii_bom_si_randuri_de_windows() {
    let a = "Întrebare: Ce este un râu?\nRăspuns: O apă care curge.\n";
    let b = "\u{feff}Întrebare:   Ce este\tun  râu?  \r\nRăspuns: O apă\u{a0}care   curge.\r\n";
    let n = ruleaza(a, b).rezultat.numere;
    assert_eq!((n.lasate, n.indreptate, n.intrebari_usor_schimbate), (1, 0, 0));
}

#[test]
fn t12_aceeasi_intrebare_de_doua_ori() {
    let a = "Întrebare: Cât e ceasul?\nRăspuns: Este trei.\n\nÎntrebare: Cât e ceasul?\nRăspuns: Este patru.\n";
    let b = "Întrebare: Cât e ceasul?\nRăspuns: Este trei.\n\nÎntrebare: Cât e ceasul?\nRăspuns: Este cinci fix.\n";
    let i = ruleaza(a, b);
    assert_eq!(feluri(&i.rezultat), vec![Fel::Lasata, Fel::Indreptata]);
    assert_eq!(i.rezultat.soarta[1].nr_indreptat, Some(2));
    assert_eq!(i.rezultat.numere.mutate, 0);
}

#[test]
fn t13_cat_s_a_schimbat_raspunsul_in_cuvinte() {
    let a = "Întrebare: Numără.\nRăspuns: unu doi trei patru cinci\n";
    let b = "Întrebare: Numără.\nRăspuns: unu trei șase cinci șapte\n";
    let i = ruleaza(a, b);
    let s = &i.rezultat.soarta[0];
    assert_eq!((s.cuvinte_vechi, s.cuvinte_noi, s.cuvinte_pastrate), (5, 5, 3));
    assert!(i.raport.contains("îndreptată — 5 cuvinte vechi, 5 noi; 3 păstrate, 2 scoase, 2 adăugate"));
    assert!(i.numaratori_json.contains("\"cuvinte_raspunsuri_indreptate\": {\"vechi\": 5, \"noi\": 5, \"pastrate\": 3, \"scoase\": 2, \"adaugate\": 2}"));
    assert_eq!(sir_comun(&["a", "b", "c"], &["c", "b", "a"]), 1);
    assert_eq!(departare(&["a", "b", "c"], &["a", "x", "c", "d"]), 2);
    assert_eq!(departare::<&str>(&[], &["a"]), 1);
}

#[test]
fn t14_etichete_si_doua_fisiere_jsonl() {
    let i = ruleaza(ORIGINAL, INDREPTAT);
    assert_eq!(i.kronos_primit.lines().count(), 3);
    assert_eq!(i.adrian_scris.lines().count(), 2);
    for rand in i.kronos_primit.lines() {
        assert!(rand.starts_with("{\"eticheta\":\"răspuns al lui Kronos, primit de Adrian\",\"fel\":\"lasat\","));
        assert!(rand.ends_with("\"}"));
    }
    let scrise: Vec<&str> = i.adrian_scris.lines().collect();
    assert_eq!(
        scrise[0],
        "{\"eticheta\":\"răspuns scris de Adrian\",\"fel\":\"indreptat\",\"nr_original\":2,\"nr_indreptat\":2,\"discutie\":1,\"intrebare\":\"Câte zile are o săptămână?\",\"raspuns\":\"O săptămână are șapte zile.\"}"
    );
    assert_eq!(
        scrise[1],
        "{\"eticheta\":\"răspuns scris de Adrian\",\"fel\":\"adaugat\",\"nr_original\":null,\"nr_indreptat\":6,\"discutie\":4,\"intrebare\":\"Ce bea pisica?\",\"raspuns\":\"Pisica bea apă.\"}"
    );
    // răspunsul greșit al lui Kronos nu ajunge în niciun fișier de ieșire
    assert!(!i.kronos_primit.contains("opt zile") && !i.adrian_scris.contains("opt zile"));
    assert!(!i.kronos_primit.contains("fierbe") && !i.adrian_scris.contains("fierbe"));
}

#[test]
fn t15_raportul_si_numaratorile_nu_copiaza_textul() {
    let i = ruleaza(ORIGINAL, INDREPTAT);
    for cuvant in ["cerul", "albastru", "săptămână", "pisica", "Pisica", "soarele", "masă", "cal", "zile", "fierbe"] {
        assert!(!i.raport.contains(cuvant), "raportul are cuvântul {}", cuvant);
        assert!(!i.numaratori_json.contains(cuvant), "numărătorile au cuvântul {}", cuvant);
    }
    // în numărători: sumele fișierelor de intrare și de ieșire
    assert!(i.numaratori_json.contains(&sha256_hex(ORIGINAL.as_bytes())));
    assert!(i.numaratori_json.contains(&sha256_hex(INDREPTAT.as_bytes())));
    assert!(i.numaratori_json.contains(&sha256_hex(i.kronos_primit.as_bytes())));
    assert!(i.numaratori_json.contains(&sha256_hex(i.adrian_scris.as_bytes())));
    // aceeași intrare → aceeași ieșire, la octet
    assert_eq!(i, ruleaza(ORIGINAL, INDREPTAT));
}

#[test]
fn t16_titlu_raspuns_fara_intrebare_si_mai_multe_randuri() {
    let t = "Discuție de probă\n\nRăspuns: fără întrebare deasupra\nÎntrebare: Cum se face\nceaiul?\nRăspuns: Se fierbe apa.\nApoi se pune planta.\n";
    let c = citeste(t);
    assert_eq!((c.randuri_in_afara, c.raspunsuri_fara_intrebare, c.perechi.len(), c.discutii), (1, 1, 1, 1));
    assert_eq!(c.perechi[0].intrebare, "Cum se face ceaiul?");
    assert_eq!(c.perechi[0].raspuns, "Se fierbe apa. Apoi se pune planta.");
    let i = ruleaza(t, t);
    assert_eq!(i.rezultat.numere.lasate, 1);
    assert!(i.raport.contains("1 rânduri în afara perechilor, 1 răspunsuri fără întrebare"));
}

#[test]
fn t17_fara_diacritice_la_inceput_de_rand_si_discutii() {
    let c = citeste("Intrebare: unu?\nRaspuns: da\n\n\nIntrebare: doi?\nRaspuns: nu\nIntrebare: trei?\nRaspuns: poate\n");
    assert_eq!((c.perechi.len(), c.discutii), (3, 2));
    assert_eq!((c.perechi[0].discutie, c.perechi[1].discutie, c.perechi[2].discutie), (1, 2, 2));
    assert_eq!(ruleaza(ORIGINAL, INDREPTAT).numaratori_json.matches("\"discutii\": ").count(), 2);
    assert_eq!(citeste(ORIGINAL).discutii, 3);
    assert_eq!(citeste(INDREPTAT).discutii, 4);
}

#[test]
fn t18_ghilimele_si_bare_in_jsonl() {
    let t = "Întrebare: Ce a zis?\nRăspuns: A zis \"da\" și a scris C:\\dosar.\n";
    let i = ruleaza(t, t);
    assert!(i.kronos_primit.contains("\"raspuns\":\"A zis \\\"da\\\" și a scris C:\\\\dosar.\"}"));
    let mut o = String::new();
    scrie_sir(&mut o, "a\u{1}b");
    assert_eq!(o, "\"a\\u0001b\"");
}

#[test]
fn t19_programul_scrie_cele_patru_fisiere() {
    let d = std::env::temp_dir().join(format!("compara_chat_test_{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&d);
    std::fs::create_dir_all(&d).unwrap();
    let (a, b, gol, stricat) = (d.join("original.txt"), d.join("indreptat.txt"), d.join("gol.txt"), d.join("stricat.txt"));
    std::fs::write(&a, ORIGINAL).unwrap();
    std::fs::write(&b, INDREPTAT).unwrap();
    std::fs::write(&gol, "").unwrap();
    std::fs::write(&stricat, [0xffu8, 0xfe, 0x41]).unwrap();
    let rulare = |x: &std::path::Path, y: &std::path::Path, iesire: &str| {
        std::process::Command::new(env!("CARGO_BIN_EXE_compara_chat"))
            .args(["--original", x.to_str().unwrap(), "--indreptat", y.to_str().unwrap(), "--iesire", d.join(iesire).to_str().unwrap()])
            .output()
            .unwrap()
    };
    let r1 = rulare(&a, &b, "iesire1");
    assert!(r1.status.success());
    assert!(String::from_utf8_lossy(&r1.stdout).contains("3 / 6 = 500 la mie"));
    let r2 = rulare(&a, &b, "iesire2");
    assert!(r2.status.success());
    let asteptat = ruleaza(ORIGINAL, INDREPTAT);
    for (nume, text) in [
        ("numaratori.json", &asteptat.numaratori_json),
        ("raport.txt", &asteptat.raport),
        ("kronos-primit.jsonl", &asteptat.kronos_primit),
        ("adrian-scris.jsonl", &asteptat.adrian_scris),
    ] {
        let f1 = std::fs::read(d.join("iesire1").join(nume)).unwrap();
        let f2 = std::fs::read(d.join("iesire2").join(nume)).unwrap();
        assert_eq!(f1, f2, "{} diferă între două rulări", nume);
        assert_eq!(f1, text.as_bytes());
    }
    // două fișiere goale: cod 0
    assert!(rulare(&gol, &gol, "iesire3").status.success());
    // fișier lipsă și fișier care nu e UTF-8: cod 1, fără ieșire scrisă
    assert_eq!(rulare(&a, &d.join("nu-exista.txt"), "iesire4").status.code(), Some(1));
    assert_eq!(rulare(&stricat, &b, "iesire5").status.code(), Some(1));
    assert!(!d.join("iesire4").exists() && !d.join("iesire5").exists());
    let _ = std::fs::remove_dir_all(&d);
}

#[test]
fn t20_inceput_de_rand_cu_litera_mica_sau_spatiu_inaintea_celor_doua_puncte() {
    // o pereche nouă scrisă „întrebare :” nu trebuie lipită de răspunsul de deasupra
    let a = "Întrebare: Ce este un râu?\nRăspuns: O apă care curge.\n";
    let b = "Întrebare: Ce este un râu?\nRăspuns: O apă care curge.\nîntrebare : Ce este un lac?\nRASPUNS: O apă care stă.\n";
    let i = ruleaza(a, b);
    let n = &i.rezultat.numere;
    assert_eq!((n.lasate, n.indreptate, n.scoase, n.adaugate), (1, 0, 0, 1));
    assert!(i.adrian_scris.contains("\"intrebare\":\"Ce este un lac?\",\"raspuns\":\"O apă care stă.\""));
    // un rând care doar începe cu cuvântul, fără două puncte, continuă răspunsul
    let c = citeste("Întrebare: Ce urmează?\nRăspuns: Urmează un\nrăspuns mai lung.\n");
    assert_eq!((c.perechi.len(), c.perechi[0].raspuns.as_str()), (1, "Urmează un răspuns mai lung."));
}

// ---------------------------------------------------------------- CK1 (0.2.0, sesiunea biblioteca, 28 dec 2026)

/// Întrebarea schimbată mult (nu se mai potrivește nici „aproape”), dar răspunsul e tot cel al lui Kronos:
/// felul și rata rămân ca în 0.1.0 (scoasă + adăugată), dar perechea merge cu eticheta lui Kronos.
#[test]
fn t21_ck1_raspunsul_lui_kronos_sub_o_intrebare_noua() {
    let orig = "Întrebare: Ce culoare are cerul ziua senină?\nRăspuns: Albastru.\n\
Întrebare: Ce animal latră?\nRăspuns: Pisica.\n";
    let ind = "Întrebare: Ce culoare are cerul într-o zi senină?\nRăspuns: Albastru.\n\
Întrebare: Ce mănâncă iepurele?\nRăspuns: Morcovi.\n";
    let i = ruleaza(orig, ind);
    let n = &i.rezultat.numere;
    assert_eq!((n.lasate, n.indreptate, n.scoase, n.adaugate), (0, 0, 2, 2));
    assert_eq!(n.adaugate_cu_raspuns_din_chat, 1);
    assert_eq!(i.rezultat.adaugate_cu_raspuns_din_chat, vec![(1, 1)]);
    assert_eq!(n.rata_la_mie(), Some(1000)); // rata nu se schimbă
    assert_eq!(
        i.kronos_primit,
        "{\"eticheta\":\"răspuns al lui Kronos, primit de Adrian\",\"fel\":\"adaugat_raspuns_din_chat\",\"nr_original\":1,\"nr_indreptat\":1,\"discutie\":1,\"intrebare\":\"Ce culoare are cerul într-o zi senină?\",\"raspuns\":\"Albastru.\"}\n"
    );
    assert_eq!(i.adrian_scris.lines().count(), 1);
    assert!(i.adrian_scris.contains("Morcovi"));
    assert!(!i.adrian_scris.contains("Albastru"));
    assert!(i.numaratori_json.contains("\"adaugate_cu_raspuns_din_chat\": 1,"));
    assert!(i.numaratori_json.contains("\"adaugate_cu_raspuns_din_chat_nr_indreptat\": [1],"));
    assert!(i.raport.contains("din care cu răspunsul lui Kronos dintr-o pereche scoasă"));
    assert!(!i.raport.contains("Albastru"));
}

/// Un răspuns scos se folosește o singură dată; răspunsul unei perechi potrivite (lăsate sau cu răspuns gol)
/// nu e „scos” și nu mută nicio pereche adăugată la Kronos. Exemplul vechi (0.1.0) nu se schimbă.
#[test]
fn t22_ck1_o_singura_data_si_doar_din_cele_scoase() {
    let orig = "Întrebare: Unu?\nRăspuns: Da.\nÎntrebare: Doi?\nRăspuns: Nu.\nÎntrebare: Trei?\nRăspuns: Poate.\n";
    let ind = "Întrebare: Unu?\nRăspuns: Da.\nÎntrebare: Trei?\nRăspuns:\n\
Întrebare: Patru noi?\nRăspuns: Nu.\nÎntrebare: Cinci noi?\nRăspuns: Nu.\nÎntrebare: Șase noi?\nRăspuns: Da.\nÎntrebare: Șapte?\nRăspuns: Poate.\n";
    let i = ruleaza(orig, ind);
    let n = &i.rezultat.numere;
    assert_eq!((n.lasate, n.scoase, n.scoase_raspuns_gol, n.adaugate), (1, 2, 1, 4));
    // doar „Doi?” e scoasă cu totul: răspunsul ei („Nu.”) trece o dată, la prima pereche adăugată care îl are
    assert_eq!(i.rezultat.adaugate_cu_raspuns_din_chat, vec![(3, 2)]);
    // 0.3.0, CK3 (paza etichetei, `FORMA.md`): „Cinci noi?” (Nu.), „Șase noi?” (Da., răspunsul perechii lăsate) și
    // „Șapte?” (Poate., răspunsul perechii scoase prin răspuns gol) poartă întocmai răspunsuri ale lui Kronos →
    // merg la kronos-primit (în 0.2.0 ieșeau, greșit, „scrise de Adrian”). CK1 rămâne doar (3, 2).
    assert_eq!(i.rezultat.paza_etichetei, vec![4, 5, 6]);
    assert_eq!(n.paza_etichetei, 3);
    assert_eq!(i.kronos_primit.lines().count(), 5); // „Unu?” lăsată + „Patru noi?” (CK1) + cele trei de la CK3
    assert_eq!(i.adrian_scris.lines().count(), 0);
    let vechi = ruleaza(ORIGINAL, INDREPTAT);
    assert_eq!(vechi.rezultat.numere.adaugate_cu_raspuns_din_chat, 0);
    assert_eq!(vechi.adrian_scris.lines().count(), 2);
}

// ---------------------------------------------------------------- 0.3.0 (C-220): forma ferestrei din OS, CK2, CK3, RH, C

#[test]
fn t23_ck2_aceeasi_intrebare_prima_scoasa_a_doua_lasata() {
    // Cazul spus de OS (`RASPUNS-A.md`): fișierul îndreptat al ferestrei are doar perechea lăsată (a doua).
    let orig = "Întrebare: Cât e ceasul?\nRăspuns: E ora mare.\nÎntrebare: Cât e ceasul?\nRăspuns: E ora zece.\n";
    let ind = "Întrebare: Cât e ceasul?\nRăspuns: E ora zece.\n";
    let i = ruleaza(orig, ind);
    assert_eq!(feluri(&i.rezultat), vec![Fel::Scoasa, Fel::Lasata]);
    assert_eq!(i.rezultat.soarta[1].nr_indreptat, Some(1));
    assert_eq!(i.adrian_scris.lines().count(), 0); // în 0.2.0: 1 rând, răspunsul lui Kronos cu eticheta lui Adrian
    assert_eq!(i.kronos_primit.lines().count(), 1);
    // fără răspuns egal, rămâne „prima cu prima”
    let ind2 = "Întrebare: Cât e ceasul?\nRăspuns: Nu știu încă.\n";
    let i2 = ruleaza(orig, ind2);
    assert_eq!(feluri(&i2.rezultat), vec![Fel::Indreptata, Fel::Scoasa]);
}

#[test]
fn t24_ck3_indreptat_cu_raspunsul_altei_perechi() {
    let orig = "Întrebare: Unu?\nRăspuns: Alfa.\nÎntrebare: Doi?\nRăspuns: Beta.\n";
    let ind = "Întrebare: Unu?\nRăspuns: Beta.\nÎntrebare: Doi?\nRăspuns: Beta.\n";
    let i = ruleaza(orig, ind);
    assert_eq!(feluri(&i.rezultat), vec![Fel::Indreptata, Fel::Lasata]); // felul și rata nu se schimbă
    assert_eq!(i.rezultat.numere.rata_la_mie(), Some(500));
    assert_eq!(i.rezultat.paza_etichetei, vec![1]);
    assert_eq!(i.adrian_scris.lines().count(), 0);
    assert_eq!(i.kronos_primit.lines().count(), 2);
    assert!(i.kronos_primit.contains("\"fel\":\"indreptat_raspuns_din_chat\""));
    assert!(i.kronos_primit.lines().all(|l| l.contains(ETICHETA_KRONOS)));
}

#[test]
fn t25_rh_scoate_ca_raspuns_gol_si_nehotarate() {
    let orig = "Întrebare: A?\nRăspuns: Unu.\nÎntrebare: B?\nRăspuns: Doi.\nÎntrebare: C?\nRăspuns: Trei.\nÎntrebare: D?\nRăspuns: Patru.\n";
    // A lăsată, B „scoate” (răspuns gol), C neatinsă (lipsă), D îndreptată
    let ind = "Întrebare: A?\nRăspuns: Unu.\nÎntrebare: B?\nRăspuns:\nÎntrebare: D?\nRăspuns: Patru mere.\n";
    let i = ruleaza(orig, ind);
    let n = &i.rezultat.numere;
    assert_eq!((n.lasate, n.indreptate, n.scoase, n.scoase_raspuns_gol), (1, 1, 2, 1));
    assert_eq!(n.rata_la_mie(), Some(750));
    assert_eq!(n.rata_hotarate_la_mie(), Some(666));
    assert!(i.numaratori_json.contains("\"lipsa_din_indreptat\": 1,"));
    assert!(i.numaratori_json.contains("\"rata_pe_hotarate\": {\"greseli\": 2, \"din\": 3, \"la_mie\": 666},"));
    assert_eq!(ruleaza("", "").rezultat.numere.rata_hotarate_la_mie(), None);
}

/// Proba de mână în forma ferestrei (titlul, linia goală dintre discuții, răspuns pe două rânduri; fișierul îndreptat
/// doar cu perechile hotărâte). Aceleași fișiere ca în `retete/chat-kronos/RETETA.md` §6.
const FEREASTRA_ORIGINAL: &str = "Discuții cu Kronos · 2027-01-02 · de la 10:15 · model model_513_pas_193803_1a2b3c4d · originalul, scris de fereastra\n\
Întrebare: Ce culoare are cerul ziua?\nRăspuns: Cerul este verde și se învârte încet.\n\
Întrebare: Câte picioare are un câine?\nRăspuns: Un câine are trei picioare și o coadă.\n\
\n\
Întrebare: Cum se numește capitala României?\nRăspuns: Capitala este Bucureștiul,\nun oraș mare de pe Dâmbovița.\n\
Întrebare: Câte picioare are un câine?\nRăspuns: Are patru picioare.\n\
Întrebare: Ce faci azi?\nRăspuns: Azi fac azi fac azi fac.\n";
const FEREASTRA_INDREPTAT: &str = "Discuții cu Kronos · 2027-01-02 · de la 10:15 · model model_513_pas_193803_1a2b3c4d · indreptat de Adrian\n\
Întrebare: Ce culoare are cerul ziua?\nRăspuns: Ziua, cerul senin este albastru.\n\
Întrebare: Cum se numește capitala României?\nRăspuns: Capitala este Bucureștiul,\nun oraș mare de pe Dâmbovița.\n\
Întrebare: Câte picioare are un câine?\nRăspuns: Are patru picioare.\n";

#[test]
fn t26_proba_de_mana_in_forma_ferestrei() {
    let i = ruleaza(FEREASTRA_ORIGINAL, FEREASTRA_INDREPTAT);
    let r = &i.rezultat;
    let n = &r.numere;
    assert_eq!(feluri(r), vec![Fel::Indreptata, Fel::Scoasa, Fel::Lasata, Fel::Lasata, Fel::Scoasa]);
    assert_eq!((n.lasate, n.indreptate, n.scoase, n.scoase_raspuns_gol, n.adaugate), (2, 1, 2, 0, 0));
    assert_eq!((n.rata_la_mie(), n.rata_hotarate_la_mie(), n.mutate, n.paza_etichetei), (Some(600), Some(333), 0, 0));
    assert_eq!((n.cuvinte_vechi, n.cuvinte_noi, n.cuvinte_pastrate), (7, 5, 1));
    assert!(i.numaratori_json.contains(
        "\"cuvinte_raft\": {\"intrebari\": 15, \"raspunsuri_adrian_scris\": 5, \"raspunsuri_kronos_primit\": 12, \
\"kronos_pastrate_in_indreptate\": 1, \"ale_lui_adrian\": 19, \"ale_lui_kronos_neschimbate\": 13},"
    ));
    assert_eq!((i.kronos_primit.lines().count(), i.adrian_scris.lines().count()), (2, 1));
    // titlul ferestrei: un rând în afara perechilor, în fiecare fișier
    assert!(i.raport.contains("De văzut în discuția scoasă din chat: 1 rânduri în afara perechilor"));
    // raportul nu are niciun cuvânt din discuție
    for w in ["Bucureștiul", "albastru", "câine", "Kronos ·", "1a2b3c4d"] {
        assert!(!i.raport.contains(w) && !i.numaratori_json.contains(w), "{}", w);
    }
}
