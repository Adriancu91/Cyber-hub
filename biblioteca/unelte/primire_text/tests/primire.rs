// Teste pe texte inventate de sesiunea `biblioteca` (27 dec 2026); niciun text din vreo sursă.
use primire_text::*;

#[test]
fn numele() {
    let n = citeste_nume("adrian-cinste-01.txt").unwrap();
    assert_eq!((n.cod.as_str(), n.tema.as_str(), n.numar.as_str()), ("adrian", "cinste", "01"));
    assert_eq!(citeste_nume("p03-prietenie-adevarata-7.txt").unwrap().tema, "prietenie-adevarata");
    for rau in ["adrian-cinste.txt", "Adrian-cinste-01.txt", "adrian-cinste-01.TXT", "adrian-ciste-01a.txt", "adrian--01.txt", "adrian-12-01.txt", "adrian-cinste-12345.txt", "adrian cinste 01.txt"] {
        assert!(citeste_nume(rau).is_none(), "{}", rau);
    }
}

#[test]
fn indreptarile_nu_ating_cuvintele() {
    let intra = "\u{FEFF}Titlu\r\n\r\n\r\n\r\n  Un gând ţinut   \r\n- pe listă\r\n## Titlu mic\r\nCu **apăsare** \u{1F600}\u{FE0F} și s\u{0326}i a\u{0306}\r\n— Dialog de carte.\r\n\r\n\r\n";
    let (t, ind) = indreapta(intra.as_bytes()).unwrap();
    assert_eq!(t, "Titlu\n\nUn gând ținut\npe listă\nTitlu mic\nCu apăsare  și și ă\n— Dialog de carte.\n");
    assert_eq!((ind.bom, ind.sedile, ind.combinate, ind.emoji, ind.nevazute), (1, 1, 2, 1, 1));
    assert_eq!(ind.marcaj, 4); // „- ”, „## ”, două „**”
    assert!(ind.cr >= 8);
    assert!(indreapta(b"Titlu\n\nun \x01 caracter").is_err());
    assert!(indreapta(&[0xC3, 0x28]).is_err());
}

#[test]
fn titlul_si_paragrafele() {
    assert!(titlu_corp("Titlu\nText lipit\n").is_none());
    assert!(titlu_corp("Titlu\n\n").is_none());
    let (t, c) = titlu_corp("Titlu\n\nUnu.\n\nDoi.\nTot doi.\n").unwrap();
    assert_eq!(t, "Titlu");
    assert_eq!(paragrafe(c), 2);
    let d = "Întrebare: Ce e?\nRăspuns: Asta.\n\nÎntrebare: Și?\n\nRăspuns: Singur.\n";
    assert_eq!(dialog(d), (1, 2));
}

#[test]
fn datele_despre_oameni() {
    let t = "Titlu\n\nM-a sunat la 0722 123 456 ieri.\nScrie-i la cineva@exemplu.ro.\nContul RO49AAAA1B31007593840000 e al lui.\nStă pe str. Florilor nr. 12.\nNimic aici, doar 2026.\n";
    let g = date_oameni(t);
    let r: Vec<usize> = g.iter().map(|x| x.rand).collect();
    assert_eq!(r, vec![3, 4, 5, 6]);
    assert!(date_oameni("Titlu\n\nLecția a doua, pagina 12, anul 1990.\n").is_empty());
}

#[test]
fn numele_oamenilor() {
    let t = "Despre Ion Popescu\n\nIeri a venit Ion Popescu la noi. Apoi am plecat. Kronos Învață.\nLa Marea Neagră e frumos.\n";
    let g = nume_oameni(t, &[]);
    let ce: Vec<&str> = g.iter().map(|x| x.ce.as_str()).collect();
    assert_eq!(ce, vec!["Ion Popescu", "Kronos Învață", "Marea Neagră"]); // titlul nu se caută; „La Marea” nu
    let lasate = vec![String::from("marea"), String::from("neagră")];
    assert_eq!(nume_oameni(t, &lasate).len(), 2);
    // punctuația dintre cuvinte rupe perechea; literele mari peste tot (ONU) nu sunt nume
    assert!(nume_oameni("T\n\nAm văzut Ion, Maria și ONU Azi.\n", &[]).is_empty());
}

#[test]
fn legaturi_diacritice_prescurtari() {
    assert_eq!(legaturi("T\n\nvezi https://exemplu.ro aici\n")[0].rand, 3);
    let fara = "ca sa fie clar ".repeat(30);
    assert!(fara_diacritice(&fara));
    let cu = "ca să fie clar și înțeles ".repeat(30);
    assert!(!fara_diacritice(&cu));
    assert_eq!(prescurtari("Asta e pt tine, dc nu?"), 2);
}

#[test]
fn validarea() {
    // V1 e fixă: aceeași cheie la fiecare rulare
    assert_eq!(cheie("adrian-cinste-01.txt"), cheie("adrian-cinste-01.txt"));
    let fis: Vec<(String, Vec<u64>)> = (0..40)
        .map(|i| {
            let n = format!("adrian-tema{}-01.txt", i);
            let t: Vec<String> = (0..12).map(|k| format!("c{}x{}", i, k)).collect();
            let t = t.join(" ");
            (n, sindrile(&t))
        })
        .collect();
    let loc = alege_validare(&fis, &[]);
    let v1 = fis.iter().filter(|(n, _)| la_validare(n)).count();
    assert_eq!(loc.iter().filter(|x| x.is_some()).count(), v1.max(1));
    // V2: lista veche rămâne la validare chiar dacă cheia spune altceva
    let neales = fis.iter().position(|(n, _)| !la_validare(n)).unwrap();
    let loc2 = alege_validare(&fis, &[fis[neales].0.clone()]);
    assert_eq!(loc2[neales], Some("V2_LISTA"));
    // V3: o variantă aproape la fel a unui text din validare merge și ea la validare
    let baza = "acesta este un text destul de lung ca să aibă multe șindrile de opt cuvinte una după alta fără grabă";
    let fis3 = vec![
        (String::from("adrian-a-01.txt"), sindrile(baza)),
        (String::from("adrian-a-02.txt"), sindrile(&format!("{} și încă puțin", baza))),
        (String::from("adrian-b-01.txt"), sindrile("cu totul alt text despre altceva decât primul și fără nimic comun aici")),
    ];
    let loc3 = alege_validare(&fis3, &[String::from("adrian-a-01.txt")]);
    assert_eq!(loc3, vec![Some("V2_LISTA"), Some("V3_APROPIAT"), None]);
    // V4: de la 10 fișiere, cel puțin unul; sub 10, poate fi zero
    let mici: Vec<(String, Vec<u64>)> = fis.iter().filter(|(n, _)| !la_validare(n)).take(9).cloned().collect();
    assert!(alege_validare(&mici, &[]).iter().all(|x| x.is_none()));
    let zece: Vec<(String, Vec<u64>)> = fis.iter().filter(|(n, _)| !la_validare(n)).take(10).cloned().collect();
    let l10 = alege_validare(&zece, &[]);
    assert_eq!(l10.iter().filter(|x| **x == Some("V4_MINIM")).count(), 1);
}

#[test]
fn amprenta_lasa() {
    assert_eq!(amprenta("abc").len(), 12);
    assert_ne!(amprenta("abc"), amprenta("abd"));
}
