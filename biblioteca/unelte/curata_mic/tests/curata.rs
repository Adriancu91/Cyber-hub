//! Teste pe rânduri inventate de noi (niciun text din surse).
use curata_mic::*;

fn pag<'a>(titlu: &'a str, text: &'a str, wt: &'a str, rev: &'a str) -> Pagina<'a> {
    Pagina { id: "1", titlu, text, wt, revizie: rev }
}

#[test]
fn titluri_si_nivel() {
    let t = titluri("== Intră ==\n=== Cu trenul ===\n====\n= Unu =\n==''Gras''==");
    assert_eq!(t, vec![("Intră".into(), 2), ("Cu trenul".into(), 3), ("Gras".into(), 2)]);
}

#[test]
fn categorii_toate_formele() {
    let c = categorii("x [[Categorie:Orașe din Mare|O]] [[ categorie : Munți ]] [[Category:Ape]] [[Fișier:a.jpg]]");
    assert_eq!(c, vec!["Orașe din Mare".to_string(), "Munți".into(), "Ape".into()]);
}

#[test]
fn curata_coada_titluri_goale_si_trimiteri() {
    let wt = "== Despre ==\n== De dormit ==\n=== Buget redus ===\n== Link-uri ==\n[[Categorie:Țara X]]\n{{PAGENAME}}";
    let text = "[…] este un oraș inventat.\n\nDespre\nUn rând cu text adevărat despre oraș.\n\nDe dormit\nBuget redus\n\nLink-uri\n Situl orașului\n\nŢara X\nshared:Category:Oraşul X";
    let (t, n) = curata(Proiect::Calatorii, text, wt, "Orășelul");
    assert_eq!(t, "Orășelul este un oraș inventat.\n\nDespre\nUn rând cu text adevărat despre oraș.");
    assert_eq!(n.get("pagename"), Some(&1));
    assert_eq!(n.get("categorie"), Some(&1));
    assert_eq!(n.get("interwiki"), Some(&1));
    assert_eq!(n.get("sectiune_trimiteri"), Some(&1));
    assert_eq!(n.get("titlu_gol"), Some(&2));
}

#[test]
fn etichete_goale_doar_fara_text_sub_ele() {
    let wt = "== Contact ==\n== Alt titlu ==";
    let (t, _) = curata(Proiect::Calatorii, "Contact\n Adresă:\n Tel.:\n\nAlt titlu\nText:\nceva scris aici", wt, "X");
    assert_eq!(t, "Alt titlu\nText:\nceva scris aici");
}

#[test]
fn semnaturi_si_resturi() {
    assert!(semnatura("Cineva 24 Iun 2005 23:17 (UTC)"));
    assert!(semnatura("text 3 mai. 2011 04:57 (UTC)"));
    assert!(!semnatura("24 iun 2005 23:17 UTC"));
    let (t, n) = curata(Proiect::Carti, "Un rând bun.\n[Imagine:a.jpg|thumb]]\n[…]\nCarte]\n...vezi toate cărțile\n← Înapoi | Înainte →", "", "X");
    assert_eq!(t, "Un rând bun.");
    assert_eq!(n.values().sum::<u64>(), 5);
}

#[test]
fn data_stirii() {
    assert_eq!(data_stire("{{publicare}}\n{{byline|dată=[[3 mai]] 2005|loc=X}}Text"), Some(("3 mai 2005".into(), true)));
    assert_eq!(data_stire("'''12 iunie 2010''' ''Oraș'' — Text"), Some(("12 iunie 2010".into(), false)));
    assert_eq!(data_stire("'''Titlu îngroșat''' și atât"), None);
}

#[test]
fn contacte() {
    assert!(are_email("scrieți la nume.prenume@exemplu.ro azi"));
    assert!(!are_email("a @ b"));
    assert!(are_telefon("tel. 0721-123.456"));
    assert!(are_telefon("(0256) nu, dar 0256 204550"));
    assert!(!are_telefon("anul 2010 și 10.000 de lei"));
}

#[test]
fn judecata_carti_si_stiri() {
    let mut n = Numar::new();
    let lung = "Acesta este un rând destul de lung ca să treacă de pragul celor șase cuvinte. ".repeat(6);
    assert_eq!(judeca(Proiect::Carti, &pag("Carte/Capitol", &lung, "", "2020-01-01T00:00:00Z"), &mut n).map(|_| ()), Ok(()));
    assert_eq!(judeca(Proiect::Carti, &pag("Carte", &lung, "", "2023-01-01T00:00:00Z"), &mut n), Err("REVIZIE_DUPA_2022"));
    assert_eq!(judeca(Proiect::Carti, &pag("Popescu vs. Țara", &lung, "", ""), &mut n), Err("GRUP_I17"));
    assert_eq!(judeca(Proiect::Carti, &pag("Manual", &lung, "despre custodia comună", ""), &mut n), Err("GRUP_I17"));
    assert_eq!(judeca(Proiect::Carti, &pag("LaTeX/Tabele", &lung, "", ""), &mut n), Err("COD_PIERDUT"));
    assert_eq!(judeca(Proiect::Carti, &pag("Carte", "Prea scurt.", "", ""), &mut n), Err("SCURT"));
    let en = "This is the text of the page and it is in English for the test. ".repeat(6);
    assert_eq!(judeca(Proiect::Carti, &pag("Carte", &en, "", ""), &mut n), Err("ALTA_LIMBA"));
    let wt = "{{byline|dată=1 mai 2006}}";
    let t = judeca(Proiect::Stiri, &pag("Știre", &format!("[…]{}", lung), wt, ""), &mut n).unwrap();
    assert!(t.starts_with("1 mai 2006\n\nAcesta este"));
    assert_eq!(judeca(Proiect::Stiri, &pag("Știre", &lung, "fără dată", ""), &mut n), Err("FARA_DATA"));
    assert_eq!(judeca(Proiect::Stiri, &pag("Știre", &lung, "{{byline|dată=1 mai 2006}} {{setimes|x}}", ""), &mut n), Err("PRELUARE_SETIMES"));
    let c = format!("{} Contact: 0721 123 456", lung);
    assert_eq!(judeca(Proiect::Stiri, &pag("Știre", &c, wt, ""), &mut n), Err("CONTACT"));
}

#[test]
fn revizii_din_xml() {
    let mut r = Revizii::nou();
    for l in ["  <page>", "    <title>A</title>", "    <ns>0</ns>", "    <id>7</id>", "    <revision>", "      <id>99</id>",
              "      <timestamp>2021-05-06T07:08:09Z</timestamp>", "    </revision>", "  </page>"] {
        r.rand(l);
    }
    assert_eq!(r.date.get("7").map(|s| s.as_str()), Some("2021-05-06T07:08:09Z"));
}
