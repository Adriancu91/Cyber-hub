// Teste 0.5.0 (rețeta v0.5 §8e): alegerea „toate”, `S_SANATATE`, sita vocii. Totul pe date INVENTATE
// (`tests/proba/export-arbore-v05.json`, `lista-cuvinte-inventata.txt`, `texte-inventate.jsonl`); niciun rând real.
use extrage_adrian::*;
use std::collections::BTreeMap;

fn proba(nume: &str) -> String {
    std::fs::read_to_string(format!("{}/tests/proba/{}", env!("CARGO_MANIFEST_DIR"), nume)).unwrap()
}

fn exportul() -> Vec<Conversatie> {
    let j = pachet_kronos::json::citeste(&proba("export-arbore-v05.json")).unwrap();
    citeste_export_arbore(&j, &FormaArbore::default()).unwrap().0
}

fn lexicon() -> Lexicon {
    Lexicon::din_text(&proba("lista-cuvinte-inventata.txt"))
}

#[test]
fn sanatatea_merge_deoparte() {
    for t in [
        "Azi am fost la medic și nu am putut lucra deloc la planul nostru de mâine.",
        "Am luat niște pastile pentru durere și acum mă simt mai bine, continuăm.",
        "Mi-au ieșit analizele de sânge bune, așa că diseară mai lucrăm puțin.",
        "Am avut febră toată noaptea, de aceea nu am mai scris nimic ieri seară.",
        "Am o boală veche care mă mai oprește uneori din lucru, dar nu e grav.",
    ] {
        assert_eq!(judeca(t, &[]), Some("S_SANATATE"), "{}", t);
    }
    assert!(e_deoparte("S_SANATATE") && e_deoparte("D_VOCE") && !e_deoparte("S_BANI"));
    // nu prinde vorbirea obișnuită: „bolid”, „februarie”, „rețeta” bibliotecii, „analizez codul”
    for t in [
        "Un bolid trece pe stradă în fiecare dimineață, iar noi ne uităm la el din curte.",
        "În februarie vreau să terminăm prima parte a planului pentru Kronos și biblioteca.",
        "Rețeta nouă a bibliotecii merge pe laptop, apoi ne uităm împreună la numere.",
        "Analizez codul de azi și îți spun diseară ce am găsit în el, pe scurt.",
    ] {
        assert_eq!(judeca(t, &[]), None, "{}", t);
    }
    // datele private câștigă: o sumă de bani lângă sănătate iese afară, nu ajunge deoparte
    assert_eq!(judeca("Am dat 200 de lei la medic pentru consultație și nu mai am bani deloc.", &[]), Some("P_BANI"));
}

#[test]
fn semnele_de_transcriere_stricata() {
    for t in [
        "da da da da asta e tot ce am spus azi despre plan",
        "mergem acasă mergem acasă mergem acasă după ce terminăm",
        "aaaaaaa nu știu ce să zic despre asta acum",
        "un cuvântfoartelunglipitdintransciereacarenuseopreste aici",
        "am zis brrrt la sfârșitul propoziției despre plan",
    ] {
        assert!(transcriere_stricata(t), "{}", t);
    }
    for t in [
        "Vreau să facem astăzi pașii următori pentru bibliotecă și să verificăm fiecare text.",
        "Da, da, mergem mai departe cu planul, apoi ne odihnim puțin.",
        "Placa GPU și HTML sunt cuvinte scrise cu litere mari, nu sunt stricate.",
    ] {
        assert!(!transcriere_stricata(t), "{}", t);
    }
}

#[test]
fn lista_de_cuvinte_si_sita() {
    assert_eq!(forma_lexicon("„Ştiinţă,”").as_deref(), Some("știință")); // sedila → virgulă, litere mici, fără punctuație
    assert_eq!(forma_lexicon("într-o").as_deref(), Some("într-o"));
    assert_eq!(forma_lexicon("2026"), None);
    assert_eq!(forma_lexicon("a1b"), None);
    let mut n = BTreeMap::new();
    for r in proba("texte-inventate.jsonl").lines() {
        let j = pachet_kronos::json::citeste(r).unwrap();
        if let Some(pachet_kronos::json::Json::Text(t)) = j.cheie("text") {
            numara_forme(t, &mut n);
        }
    }
    assert_eq!(n.get("munte"), Some(&3));
    assert_eq!(n.get("la"), Some(&4));
    assert_eq!(n.get("vreau"), Some(&2));
    assert!(!n.contains_key("2026"));
    let lx = lexicon();
    assert!(lx.forme.contains("să") && lx.pliate.contains("sa") && !lx.forme.contains("sa"));
    // cuvintele cu „-”: întregi ori pe bucăți; cele de pe CUNOSCUTE și cele lăsate de Adrian se socotesc știute
    assert_eq!(lx.numara("Mi-ar plăcea să merg la munte", &[], false), (6, 6));
    assert_eq!(lx.numara("Kronos și Zorba", &[], false), (2, 3));
    assert_eq!(lx.numara("Kronos și Zorba", &[String::from("Zorba")], false), (3, 3));
    let s = |t: &str| sita_voce(t, &lx, &[]);
    assert_eq!(s("Vreau să facem astăzi pașii următori pentru bibliotecă și să verificăm fiecare text cu atenție."), "TRECE");
    assert_eq!(s("Da, mergem."), "SCURT");
    assert_eq!(s("I want to go to the mountain this winter if the weather is good."), "LIMBA");
    assert_eq!(s("Vreau vreau vreau vreau să facem pașii pentru bibliotecă astăzi și să verificăm."), "V_STRICAT");
    assert_eq!(s("Am vorbit despre xilofoane zburătoare și despre gramofoane cuantice din altă galaxie."), "V_NECUNOSCUTE");
    assert_eq!(s("Mi-ar placea sa merg la munte in vacanta de iarna daca vremea este buna."), "V_NECUNOSCUTE_TRECE_FARA_DIACRITICE");
}

#[test]
fn implicit_ca_inainte_doar_proiectele_si_vocea_deoparte() {
    let conv = exportul();
    let r = ruleaza(&conv, &[], &[]);
    let al: Vec<&str> = r.alegeri.iter().map(|a| a.nume()).collect();
    assert_eq!(al, ["ALEASA_TITLU", "NEALEASA", "AFARA_TITLU"]);
    let m: Vec<(Option<&str>, bool, Option<&str>)> = r.mesaje.iter().map(|m| (m.motiv, m.voce, m.sita)).collect();
    assert_eq!(
        m,
        [
            (None, false, None),
            (Some("S_SANATATE"), false, None),
            (Some("D_VOCE"), true, Some("OPRITA")),
            (Some("D_VOCE"), true, Some("OPRITA")),
        ]
    );
}

#[test]
fn toate_conversatiile_cu_sita_vocii() {
    let conv = exportul();
    let opt = Optiuni { toate: true, lexicon: Some(lexicon()), fara_format: false };
    let r = ruleaza_cu(&conv, &[], &[], &opt);
    let al: Vec<&str> = r.alegeri.iter().map(|a| a.nume()).collect();
    assert_eq!(al, ["ALEASA_TITLU", "ALEASA_TOATE", "AFARA_TITLU"]); // AFARA_TITLU rămâne
    let m: Vec<(Option<&str>, bool, Option<&str>)> = r.mesaje.iter().map(|m| (m.motiv, m.voce, m.sita)).collect();
    assert_eq!(
        m,
        [
            (None, false, None),                                     // a1 scris, luat
            (Some("S_SANATATE"), false, None),                       // a2 scris, despre sănătate → DEOPARTE
            (None, true, Some("TRECE")),                             // a3 dictat, trece sita → ieșirea vocii
            (Some("D_VOCE"), true, Some("V_STRICAT")),               // a4 dictat, repetiție → rămâne DEOPARTE
            (None, false, None),                                     // b1 scris, din afara proiectelor (ALEASA_TOATE)
            (Some("D_VOCE"), true, Some("V_NECUNOSCUTE_TRECE_FARA_DIACRITICE")), // b2
            (Some("D_VOCE"), true, Some("V_NECUNOSCUTE")),           // b3
            (Some("D_VOCE"), true, Some("SCURT")),                   // b4: dictat și scurt → rămâne DEOPARTE
        ]
    );
    // nimic din textul asistentului; textul dictat luat e cel din export, neschimbat
    for x in &r.mesaje {
        assert!(!x.text.contains("ASISTENT"), "{}", x.id);
    }
    assert_eq!(r.mesaje[2].text, "Vreau să facem astăzi pașii următori pentru bibliotecă și să verificăm fiecare text cu atenție.");
    // validarea ține conversațiile întregi, cu scris și dictat împreună
    for ci in 0..conv.len() {
        let v: Vec<bool> = r.mesaje.iter().filter(|m| m.conv == ci && m.motiv.is_none()).map(|m| m.validare.is_some()).collect();
        assert!(v.windows(2).all(|w| w[0] == w[1]), "conversația {} e ruptă la validare", ci);
    }
    // aceeași rulare fără listă de cuvinte: toate mesajele dictate rămân D_VOCE, scrisul la fel
    let r2 = ruleaza_cu(&conv, &[], &[], &Optiuni { toate: true, lexicon: None, fara_format: false });
    for (a, b) in r.mesaje.iter().zip(r2.mesaje.iter()) {
        if a.voce {
            assert_eq!((b.motiv, b.sita), (Some("D_VOCE"), Some("OPRITA")));
        } else {
            assert_eq!(a.motiv, b.motiv);
        }
    }
}
