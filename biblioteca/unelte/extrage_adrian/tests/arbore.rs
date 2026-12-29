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
