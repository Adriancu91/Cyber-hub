// Teste pe un export INVENTAT în forma „arbore” (30 dec 2026; `tests/proba/export-arbore.json`); niciun rând real.
use extrage_adrian::*;

fn ruleaza_proba() -> (Vec<Conversatie>, Vazut, Rulare) {
    let t = std::fs::read_to_string(concat!(env!("CARGO_MANIFEST_DIR"), "/tests/proba/export-arbore.json")).unwrap();
    let j = pachet_kronos::json::citeste(&t).unwrap();
    let (conv, vz) = citeste_export_arbore(&j, &FormaArbore::default()).unwrap();
    let r = ruleaza(&conv, &[], &[]);
    (conv, vz, r)
}

#[test]
fn arborele_inventat_de_la_capat_la_capat() {
    let (conv, vz, r) = ruleaza_proba();
    // rădăcina fără mesaj nu e mesaj; fiecare nod o singură dată, și cele de pe ramurile părăsite (a1b, u3b)
    assert_eq!((vz.conversatii, vz.mesaje, vz.mesaje_om, vz.mesaje_asistent, vz.mesaje_alt_vorbitor, vz.atasari), (2, 12, 7, 3, 2, 1));
    assert_eq!(conv[0].id, "arbore-inventat-1");
    assert_eq!(conv[1].id, "arbore-inventat-2"); // fără `conversation_id`: se ia `id`
    let al: Vec<&str> = r.alegeri.iter().map(|a| a.nume()).collect();
    assert_eq!(al, ["ALEASA_TITLU", "AFARA_TITLU"]);
    let motive: Vec<Option<&str>> = r.mesaje.iter().map(|m| m.motiv).collect();
    assert_eq!(
        motive,
        [
            Some("FARA_TEXT"), // u0: context ascuns, pus de program (alt tip de conținut)
            None,              // u1: mesaj bun
            Some("D_COPIAT"),  // u2: lipit din răspunsul de dinainte al asistentului
            None,              // u3: imaginea lăsată, textul luat
            Some("D_VOCE"),    // u4: transcriere de voce → DEOPARTE, nu la învățare
            None,              // u3b: rescris pe altă ramură — tot vorbele lui, luat o dată
        ]
    );
    // ordinea: în adâncime, copiii în ordinea din export (u3 și ramura lui înaintea lui u3b)
    let poz: Vec<usize> = conv[0].poz_oameni.clone();
    assert!(poz.windows(2).all(|w| w[0] < w[1]));
    // R1: nimic de la asistent sau de la unealtă; R5: doar albul de la capete tăiat
    for x in &r.mesaje {
        assert!(!x.text.contains("ASISTENT") && !x.text.contains("UNEALTA") && !x.text.contains("INSTRUCTIUNI"), "{}", x.id);
    }
    assert_eq!(r.mesaje[1].text, "Vreau să facem planul pentru Kronos așa încât să învețe întâi limba și apoi raționamentul.");
    assert!(r.mesaje[3].text.starts_with("Uite poza cu placa"));
    // tipurile văzute (la om și la asistent; uneltele nu se desfac): și părțile-obiect, după tip; mesajul ascuns însemnat
    let tipuri: Vec<&str> = vz.tipuri.iter().map(|(k, _)| k.as_str()).collect();
    for t in ["(ascuns)", "multimodal_text", "parte:audio_asset_pointer", "parte:audio_transcription", "parte:image_asset_pointer", "text", "user_editable_context"] {
        assert!(tipuri.contains(&t), "{} lipsește din {:?}", t, tipuri);
    }
}

#[test]
fn forma_arbore_din_fisier_si_datele() {
    let mut f = FormaArbore::default();
    citeste_forma_arbore("# comentariu\nnoduri=noduri\nrol = cine\ntipuri_text=text, altul\n", &mut f).unwrap();
    assert_eq!((f.noduri.as_str(), f.rol.as_str()), ("noduri", "cine"));
    assert_eq!(f.tipuri_text, ["text", "altul"]);
    assert!(citeste_forma_arbore("necunoscut=1\n", &mut f).is_err());
    // datele numerice se sortează ca text (lățime fixă)
    let a = data_sortabila(Some(&pachet_kronos::json::Json::Real(999.5)));
    let b = data_sortabila(Some(&pachet_kronos::json::Json::Int(1700000000)));
    assert!(a < b && a.len() == b.len());
    assert_eq!(data_sortabila(None), "");
}

// ---------------------------------------------------------------- 0.3.0: forma confirmată de Laborator (30 dec 01:17)

fn citeste_fisier(nume: &str) -> (Vec<Conversatie>, Vazut) {
    let t = std::fs::read_to_string(format!("{}/tests/proba/{}", env!("CARGO_MANIFEST_DIR"), nume)).unwrap();
    let j = pachet_kronos::json::citeste(&t).unwrap();
    citeste_export_arbore(&j, &FormaArbore::default()).unwrap()
}

#[test]
fn fara_lista_de_copii_ordinea_vine_din_parinte() {
    // același arbore inventat, fără câmpul `children` și cu nodurile în ordine inversă în export
    let (conv, vz) = citeste_fisier("export-arbore-fara-copii.json");
    let (conv0, vz0, _) = ruleaza_proba();
    assert_eq!((vz.conversatii, vz.mesaje, vz.mesaje_om, vz.mesaje_asistent, vz.mesaje_alt_vorbitor), (2, 12, 7, 3, 2));
    assert_eq!(vz.copii_din_parinte, 13); // toate nodurile (12 + 1)
    assert_eq!(vz0.copii_din_parinte, 0); // exportul cu `children`: nimic găsit după părinte
    // fiecare nod o singură dată; frații în ordinea din export (aici inversă): u3b înaintea lui u3
    let r = ruleaza(&conv, &[], &[]);
    let motive: Vec<Option<&str>> = r.mesaje.iter().filter(|m| m.conv == 0).map(|m| m.motiv).collect();
    assert_eq!(motive, [Some("FARA_TEXT"), None, Some("D_COPIAT"), None, None, Some("D_VOCE")]);
    assert!(conv[0].poz_oameni.windows(2).all(|w| w[0] < w[1]));
    // aceleași texte ale omului ca în exportul cu `children`
    let mut a: Vec<&str> = conv[0].oameni.iter().map(|m| m.text.as_str()).collect();
    let mut b: Vec<&str> = conv0[0].oameni.iter().map(|m| m.text.as_str()).collect();
    a.sort();
    b.sort();
    assert_eq!(a, b);
}

#[test]
fn exportul_in_doua_fisiere_si_conversatia_repetata() {
    let (mut conv, mut vz) = (Vec::new(), Vazut::default());
    let mut ids = std::collections::BTreeSet::new();
    for n in ["export-arbore-parte-1.json", "export-arbore-parte-2.json"] {
        let (c, v) = citeste_fisier(n);
        uneste(&mut conv, &mut vz, c, v, &mut ids);
    }
    // în fișiere: 3 conversații (una repetată în al doilea), luate 2
    assert_eq!((vz.fisiere, vz.conversatii, vz.conversatii_repetate, conv.len()), (2, 3, 1, 2));
    let (_, _, r0) = ruleaza_proba();
    let r = ruleaza(&conv, &[], &[]);
    let m0: Vec<(String, Option<&str>)> = r0.mesaje.iter().map(|m| (m.id.clone(), m.motiv)).collect();
    let m1: Vec<(String, Option<&str>)> = r.mesaje.iter().map(|m| (m.id.clone(), m.motiv)).collect();
    assert_eq!(m0, m1); // la fel ca exportul într-un singur fișier
    let tip = |k: &str| vz.tipuri.iter().find(|(x, _)| x == k).map(|(_, n)| *n);
    // tipurile se adună pe fișiere (conversația repetată e numărată în fișierul ei): întreg + încă o dată prima conversație
    let (_, vz_tot, _) = ruleaza_proba();
    let (_, vz_1) = citeste_fisier("export-arbore-parte-1.json");
    let n = |v: &Vazut, k: &str| v.tipuri.iter().find(|(x, _)| x == k).map(|(_, n)| *n).unwrap_or(0);
    assert_eq!(tip("om:text"), Some(n(&vz_tot, "om:text") + n(&vz_1, "om:text")));
    assert_eq!(vz.mesaje_om, vz_tot.mesaje_om + vz_1.mesaje_om);
}

#[test]
fn tipurile_omului_separat_si_vocea_fara_text() {
    let (_, vz, _) = ruleaza_proba();
    let tipuri: Vec<&str> = vz.tipuri.iter().map(|(k, _)| k.as_str()).collect();
    for t in ["om:text", "om:multimodal_text", "om:user_editable_context"] {
        assert!(tipuri.contains(&t), "{} lipsește din {:?}", t, tipuri);
    }
    // tipurile pe care Laboratorul le-a văzut la asistent nu ajung la om: aici nu sunt `om:thoughts` / `om:reasoning_recap`
    assert!(!tipuri.iter().any(|t| *t == "om:thoughts" || *t == "om:reasoning_recap"));
    // o transcriere de voce fără câmpul `text` (alt nume de câmp): numărată, mesajul fără text
    let j = pachet_kronos::json::citeste(
        r#"[{"conversation_id": "voce-inventat", "title": "Kronos", "create_time": 1.0, "mapping": {
            "r": {"id": "r", "message": null, "parent": null},
            "u": {"id": "u", "parent": "r", "message": {"author": {"role": "user"}, "create_time": 2.0,
                  "content": {"content_type": "multimodal_text", "parts": [{"content_type": "audio_transcription", "scris": "x"},
                  {"content_type": "real_time_user_audio_video_asset_pointer"}]}}},
            "a": {"id": "a", "parent": "u", "message": {"author": {"role": "assistant"}, "create_time": 3.0,
                  "content": {"content_type": "reasoning_recap", "content": "inventat"}}}}}]"#,
    )
    .unwrap();
    let (conv, vz) = citeste_export_arbore(&j, &FormaArbore::default()).unwrap();
    let tip = |k: &str| vz.tipuri.iter().find(|(x, _)| x == k).map(|(_, n)| *n);
    // 0.4.0: câmpul lipsă se numește „(fără câmp)” (în 0.3.0, „(fără text)”, la fel ca o transcriere goală)
    assert_eq!(tip("parte:audio_transcription (fără câmp)"), Some(1));
    assert_eq!(tip("parte:audio_transcription (fără text)"), None);
    assert_eq!(tip("parte:audio_transcription (gol)"), None);
    assert_eq!(tip("parte:real_time_user_audio_video_asset_pointer"), Some(1));
    assert_eq!(tip("reasoning_recap"), Some(1));
    assert_eq!(vz.copii_din_parinte, 3);
    assert!(conv[0].oameni[0].text.is_empty() && !conv[0].oameni[0].voce);
    let r = ruleaza(&conv, &[], &[]);
    assert_eq!(r.mesaje[0].motiv, Some("FARA_TEXT"));
}

// ---------------------------------------------------------------- 0.4.0: transcrierea goală (M-89, P5 din rețeta v0.3 §8c)

#[test]
fn transcrierea_goala_se_numara_altfel_decat_campul_lipsa() {
    // inventat: o transcriere cu câmpul `text` gol (ca singura văzută de Laborator în M-89) și una fără câmp
    let j = pachet_kronos::json::citeste(
        r#"[{"conversation_id": "voce-goala", "title": "Kronos", "create_time": 1.0, "mapping": {
            "r": {"id": "r", "message": null, "parent": null},
            "u": {"id": "u", "parent": "r", "message": {"author": {"role": "user"}, "create_time": 2.0,
                  "content": {"content_type": "multimodal_text", "parts": [{"content_type": "audio_transcription", "text": "", "direction": "in"}]}}},
            "v": {"id": "v", "parent": "u", "message": {"author": {"role": "user"}, "create_time": 3.0,
                  "content": {"content_type": "multimodal_text", "parts": [{"content_type": "audio_transcription", "text": "   "},
                  "Planul pentru Kronos îl scriem mâine dimineață, după ce vine proba de pe placă."]}}}}}]"#,
    )
    .unwrap();
    let (conv, vz) = citeste_export_arbore(&j, &FormaArbore::default()).unwrap();
    let tip = |k: &str| vz.tipuri.iter().find(|(x, _)| x == k).map(|(_, n)| *n);
    assert_eq!(tip("parte:audio_transcription (gol)"), Some(2));
    assert_eq!(tip("parte:audio_transcription (fără câmp)"), None);
    assert_eq!(tip("parte:audio_transcription"), Some(2));
    // o transcriere goală nu aduce nimic: mesajul doar cu ea e fără text, iar cel cu text scris nu e însemnat „voce”
    assert!(conv[0].oameni[0].text.is_empty() && !conv[0].oameni[0].voce);
    assert!(conv[0].oameni[1].text.starts_with("Planul pentru Kronos") && !conv[0].oameni[1].voce);
    let r = ruleaza(&conv, &[], &[]);
    assert_eq!(r.mesaje[0].motiv, Some("FARA_TEXT"));
    assert_eq!(r.mesaje[1].motiv, None);
}
