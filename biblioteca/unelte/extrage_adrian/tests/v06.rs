// Teste 0.6.0 (rețeta v0.6 §9): forma „listă” confirmată pe structura exportului Claude (nota centrului 30 dec 08:31).
// Totul pe date INVENTATE (`tests/proba/export-lista-v06.json`); niciun rând real.
use extrage_adrian::*;

fn exportul() -> (Vec<Conversatie>, Vazut) {
    let t = std::fs::read_to_string(format!("{}/tests/proba/export-lista-v06.json", env!("CARGO_MANIFEST_DIR"))).unwrap();
    let j = pachet_kronos::json::citeste(&t).unwrap();
    citeste_export(&j, &Forma::default()).unwrap()
}

fn tip(vz: &Vazut, k: &str) -> usize {
    vz.tipuri.iter().find(|(x, _)| x == k).map(|x| x.1).unwrap_or(0)
}

#[test]
fn forma_lista_doar_textul_tastat() {
    let (c, vz) = exportul();
    assert_eq!((vz.conversatii, vz.mesaje, vz.mesaje_om, vz.mesaje_asistent, vz.mesaje_alt_vorbitor), (1, 7, 6, 1, 0));
    // tipurile la om, separat; cele de sus rămân toate bucățile (om + asistent), ca în structura Laboratorului
    assert_eq!(tip(&vz, "om:text"), 5);
    assert_eq!(tip(&vz, "om:injected_prompt_block"), 1);
    assert_eq!(tip(&vz, "om:image"), 1);
    assert_eq!(tip(&vz, "om:document"), 1);
    assert_eq!(tip(&vz, "om:tool_result"), 1);
    assert_eq!(tip(&vz, "om:text (ascuns)"), 1);
    assert_eq!(tip(&vz, "text"), 6);
    assert_eq!(tip(&vz, "thinking"), 1);
    assert_eq!(tip(&vz, "tool_result"), 2);
    let o = &c[0].oameni;
    // promptul injectat nu intră; textul tastat da
    assert!(o[0].text.starts_with("Vreau ca biblioteca") && !o[0].text.contains("INJECTAT"));
    assert_eq!((o[0].bucati_text, o[0].bucati_lasate), (1, 1));
    // bucata ascunsă nu se ia
    assert_eq!((o[3].text.as_str(), o[3].bucati_text, o[3].bucati_lasate), ("", 0, 1));
    // conținutul lipit (atașare) nu intră niciodată; doar se numără
    assert_eq!((o[4].text.as_str(), o[4].atasari), ("", 1));
    for m in o {
        assert!(!m.text.contains("REZUMAT") && !m.text.contains("LIPIT") && !m.text.contains("GANDIRE"));
    }
}

#[test]
fn semnele_de_sistem_merg_deoparte() {
    for t in [
        "Uite ce scrie <system-reminder>ceva</system-reminder> și spune-mi ce înseamnă pentru planul nostru.",
        "<task-notification>sarcina s-a terminat cu bine, inventat</task-notification> mai departe cu planul nostru",
        "[Request interrupted by user] hai să ne întoarcem la biblioteca lui Kronos și la planul ei.",
        "This session is being continued from a previous conversation that ran out of context, inventat aici.",
        "[SCHEDULED TASK - inventat] Ești sesiunea care face biblioteca, citește regulile și lucrează mai departe.",
    ] {
        assert!(e_sistem(t), "{}", t);
        assert_eq!(judeca(t, &[]), Some("D_SISTEM"), "{}", t);
    }
    assert!(e_deoparte("D_SISTEM"));
    // vorbirea obișnuită nu e prinsă (și nici parantezele unghiulare puse de om)
    for t in [
        "Vreau ca biblioteca lui Kronos să aibă întâi texte vechi în română, scrise de oameni.",
        "Scrie în fișier <nume> în loc de numele adevărat, ca să nu apară nimic personal în hub.",
        "Am văzut imaginea și îmi place cum arată, dar vreau textele mai mari pe pagina de pornire.",
    ] {
        assert!(!e_sistem(t), "{}", t);
    }
    // datele private câștigă înaintea semnelor de sistem
    assert_eq!(judeca("<system-reminder>x</system-reminder> intră pe https://exemplu.invalid acum și vezi ce scrie.", &[]), Some("P_RETEA"));
}

#[test]
fn rularea_pe_exportul_inventat() {
    let (c, _) = exportul();
    let r = ruleaza_cu(&c, &[], &[], &Optiuni { toate: false, lexicon: None, fara_format: false });
    assert_eq!(r.alegeri.len(), 1);
    assert!(r.alegeri[0].aleasa());
    let motive: Vec<Option<&str>> = r.mesaje.iter().map(|m| m.motiv).collect();
    assert_eq!(motive, vec![None, None, Some("D_SISTEM"), Some("FARA_TEXT"), Some("FARA_TEXT"), Some("FARA_TEXT")]);
    assert_eq!(r.mesaje[1].text, "Pune deoparte tot ce nu am tastat eu în fereastră, chiar dacă pare scris de mine la prima vedere.");
}

#[test]
fn alegerea_toate_pe_forma_lista() {
    // rețeta v0.7 §9f (Adrian 30 dec 08:57: „aceleași reguli ca la ChatGPT”): `--alegere toate` și la forma „listă”.
    // Aceeași conversație inventată, cu un titlu fără proiecte (un singur mesaj cu cuvânt-cheie: sub prag).
    let (c, _) = exportul();
    let mut c2 = c[0].clone();
    c2.titlu = "Planuri de vacanță la munte".into();
    assert_eq!(alege_cu(&c2, false), Alegere::Nealeasa);
    assert_eq!(alege_cu(&c2, true), Alegere::Toate);
    // regulile pe mesaj rămân aceleași: aceleași motive ca la conversația aleasă după titlu
    let a = ruleaza_cu(&c, &[], &[], &Optiuni { toate: false, lexicon: None, fara_format: false });
    let b = ruleaza_cu(&[c2.clone()], &[], &[], &Optiuni { toate: true, lexicon: None, fara_format: false });
    assert_eq!(b.alegeri, vec![Alegere::Toate]);
    let ma: Vec<Option<&str>> = a.mesaje.iter().map(|m| m.motiv).collect();
    let mb: Vec<Option<&str>> = b.mesaje.iter().map(|m| m.motiv).collect();
    assert_eq!(ma, mb);
    // `AFARA_TITLU` rămâne și la „toate”
    let mut c3 = c[0].clone();
    c3.titlu = "Factura firmei pe decembrie".into();
    assert_eq!(alege_cu(&c3, true), Alegere::AfaraTitlu);
}
