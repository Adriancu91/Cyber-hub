// Teste 0.7.0 (rețeta v0.8 §10): `D_FORMAT` (rapoartele altor sesiuni lipite de Adrian; nota centrului 30 dec 11:31) și
// canalele (Î86 = a, regula CC4). Totul pe date INVENTATE (`tests/proba/canale-v07/`, textele de mai jos); niciun rând real.
use extrage_adrian::*;

fn semne(t: &str) -> Vec<&'static str> {
    let b = semne_format(t);
    SEMNE_FORMAT.iter().enumerate().filter(|(i, _)| b & (1 << i) != 0).map(|(_, k)| *k).collect()
}

#[test]
fn semnele_de_formatare() {
    assert_eq!(semne("Am văzut că raftul are **multe texte** vechi și vreau să le citim împreună mâine."), vec!["F_INGROSARE"]);
    assert_eq!(semne("Pașii de azi:\n- raftul de povești\n- raftul de legi\n- proba de treizeci"), vec!["F_LISTA"]);
    assert_eq!(semne("Ordinea:\n1. poveștile\n2) proverbele\n3. legile vechi"), vec!["F_LISTA"]);
    assert_eq!(semne("## Starea de azi\nraftul are texte noi și vreau să le vedem împreună"), vec!["F_TITLU"]);
    assert_eq!(semne("Uite tabelul:\n| raft | cuvinte |\nși spune-mi ce crezi despre el"), vec!["F_TABEL"]);
    assert_eq!(semne("Rulează `cargo test` apoi `cargo build` și spune-mi ce iese la sfârșit."), vec!["F_COD_SCURT"]);
    assert_eq!(semne("Raftul e gata, MĂSURAT pe calculatorul de probă, și vreau să-l vedem."), vec!["F_RAPORT"]);
    assert_eq!(semne("Aștept centrul să spună dacă mergem mai departe cu raftul de legi vechi."), vec!["F_RAPORT"]);
    assert_eq!(semne("Întâi poveștile → apoi proverbele → apoi legile, în ordinea aceasta, te rog."), vec!["F_SAGEATA"]);
    // mai multe semne deodată
    assert_eq!(semne("## Raport\n- **unu** e gata\n- doi\n- trei"), vec!["F_INGROSARE", "F_LISTA", "F_TITLU"]);
    // vorbirea obișnuită nu e prinsă (pragurile: 3 rânduri de listă, 2 bucăți de cod, 2 săgeți)
    for t in [
        "Vreau ca biblioteca lui Kronos să aibă întâi poveștile vechi și proverbele, apoi restul.",
        "Două lucruri:\n- poveștile\n- proverbele\nrestul mai târziu, după ce vedem cum merge.",
        "Am calculat 2*3*4 și iese 24, iar 5**2 face 25, deci socoteala e bună până aici.",
        "Rulează `cargo test` și spune-mi ce iese, apoi mai vorbim despre ce urmează.",
        "Întâi poveștile → apoi restul, când avem timp și când e gata raftul de proverbe.",
        "#kronos e eticheta pe care o folosesc când scriu despre proiect pe telefon seara.",
        "Am scris 3.5 la sută din texte și 12.000 de cuvinte, nu e mult deocamdată pentru noi.",
        "Asta e măsurat de mine, nu socotit, așa că mă încred în cifra asta până la urmă.",
        "Pune o bară | între cuvinte dacă vrei, dar nu face tabel din ele, te rog frumos.",
        "** nimic îngroșat aici ** pentru că steluțele stau cu spații lângă ele în text.",
    ] {
        assert_eq!(semne_format(t), 0, "{}", t);
        assert!(!e_format(t), "{}", t);
    }
    assert!(e_deoparte("D_FORMAT"));
    assert!(MOTIVE.contains(&"D_FORMAT"));
}

fn conv(texte: &[&str]) -> Conversatie {
    let mut c = Conversatie { id: "conv-inventata-v07".into(), titlu: "Biblioteca lui Kronos".into(), data: "2026-12-02".into(), ..Default::default() };
    for (i, t) in texte.iter().enumerate() {
        c.oameni.push(MesajOm { text: (*t).into(), data: alloc_data(i), bucati_text: 1, ..Default::default() });
        c.poz_oameni.push(i);
    }
    c
}

fn alloc_data(i: usize) -> String {
    format!("2026-12-02T10:{:02}:00Z", i)
}

#[test]
fn d_format_doar_scoate_mesaje() {
    let raport = "Am primit raportul de azi:\n## Starea\n- raftul de povești are texte noi\n- raftul de legi așteaptă\n- proba a trecut bine";
    let c = conv(&[
        "Vreau ca biblioteca lui Kronos să aibă întâi poveștile vechi și proverbele, apoi restul.",
        raport,
        // date private câștigă (afară, nu deoparte)
        "## Pașii\n- intră pe https://exemplu.invalid\n- citește pagina\n- scrie-mi ce ai găsit acolo",
        // scurt câștigă (afară)
        "Gata, **da**.",
        // aceeași formă de două ori: amândouă D_FORMAT (nu DUBLURA)
        raport,
        "Bine, acum vreau să vedem și discuțiile, dar doar cele scrise de oameni, nu de programe.",
    ]);
    let cu = ruleaza_cu(&[c.clone()], &[], &[], &Optiuni { toate: true, lexicon: None, fara_format: false });
    let fara = ruleaza_cu(&[c], &[], &[], &Optiuni { toate: true, lexicon: None, fara_format: true });
    let m_cu: Vec<Option<&str>> = cu.mesaje.iter().map(|m| m.motiv).collect();
    let m_fara: Vec<Option<&str>> = fara.mesaje.iter().map(|m| m.motiv).collect();
    assert_eq!(m_cu, vec![None, Some("D_FORMAT"), Some("P_RETEA"), Some("SCURT"), Some("D_FORMAT"), None]);
    assert_eq!(m_fara, vec![None, None, Some("P_RETEA"), Some("SCURT"), Some("DUBLURA"), None]);
    // regula doar scoate: fiecare mesaj luat cu regula e luat și fără ea, cu același text și același loc (învățare / validare)
    for (a, b) in cu.mesaje.iter().zip(fara.mesaje.iter()) {
        assert_eq!((&a.id, &a.text), (&b.id, &b.text));
        if a.motiv.is_none() {
            assert!(b.motiv.is_none());
            assert_eq!(a.validare, b.validare);
        }
        if a.motiv != b.motiv {
            assert_eq!(a.motiv, Some("D_FORMAT"));
        }
    }
    assert_eq!(cu.mesaje[1].format, semne_format(raport));
}

fn citeste(n: &str) -> pachet_kronos::json::Json {
    let t = std::fs::read_to_string(format!("{}/tests/proba/canale-v07/{}", env!("CARGO_MANIFEST_DIR"), n)).unwrap();
    pachet_kronos::json::citeste(&t).unwrap()
}

#[test]
fn canalele_doar_mesajele_proprietarului() {
    let (m, c, b, r) = (citeste("messages.json"), citeste("channels.json"), citeste("memberships.json"), citeste("routines.json"));
    let (conv, vz, vc) = citeste_canale(&m, &c, &b, Some(&r)).unwrap();
    assert_eq!((vc.canale, vc.fire, vc.conturi_owner, vc.mesaje, vc.cu_cont, vc.cu_agent, vc.fara_autor, vc.rutine), (2, 3, 1, 14, 11, 2, 1, 1));
    let exc: Vec<(&str, usize)> = vc.excluse.clone();
    assert_eq!(exc, vec![("C_ALT_CONT", 1), ("C_AGENT", 1), ("C_NOTICE", 0), ("C_ATASARI", 1), ("C_FARA_TEXT", 1), ("C_RUTINA", 1)]);
    assert_eq!((vz.conversatii, vz.mesaje, vz.mesaje_om, vz.mesaje_asistent, vz.mesaje_alt_vorbitor, vz.atasari), (3, 14, 6, 2, 6, 1));
    // închiderea: om + excluse = mesajele cu autor cont
    assert_eq!(vz.mesaje_om + exc.iter().map(|x| x.1).sum::<usize>(), vc.cu_cont);
    // firul, titlul = numele canalului, ordinea după dată
    let f1 = conv.iter().find(|x| x.id == "f1").unwrap();
    assert_eq!(f1.titlu, "Kronos lucru");
    assert_eq!(f1.oameni.len(), 4);
    assert!(f1.oameni[0].text.starts_with("Vreau ca biblioteca"));
    assert!(f1.oameni[1].text.starts_with("Bine, acum"));
    assert_eq!(f1.asistent.len(), 1); // anunțul fără text nu intră
    assert!(f1.poz_oameni[0] < f1.asistent[0].0 && f1.asistent[0].0 < f1.poz_oameni[2]);
    // nimic din agent, din alt cont, din rutină sau din atașare nu e la om
    for x in &conv {
        for o in &x.oameni {
            assert!(!o.text.contains("ASISTENT INVENTAT") && !o.text.contains("alt om") && !o.text.contains("captură"));
            assert!(!o.text.contains("Ești sesiunea inventată") && !o.text.contains("agent deodată"));
        }
    }
    // regulile pe mesaj: D_COPIAT (față de agentul din canal), D_SISTEM, D_FORMAT; „Diverse” doar cu alegerea „toate”
    let r1 = ruleaza_cu(&conv, &[], &[], &Optiuni { toate: true, lexicon: None, fara_format: false });
    let mut motive: Vec<Option<&str>> = r1.mesaje.iter().map(|m| m.motiv).collect();
    motive.sort();
    assert_eq!(motive, vec![None, None, None, Some("D_COPIAT"), Some("D_FORMAT"), Some("D_SISTEM")]);
    let r2 = ruleaza_cu(&conv, &[], &[], &Optiuni { toate: false, lexicon: None, fara_format: false });
    assert_eq!(r2.mesaje.iter().filter(|m| m.motiv.is_none()).count(), 2);
    // fără routines.json, mesajul identic cu promptul rutinei ajunge la om (de aceea comanda o dă mereu)
    let (_, vz2, vc2) = citeste_canale(&m, &c, &b, None).unwrap();
    assert_eq!((vz2.mesaje_om, vc2.rutine), (7, 0));
}
