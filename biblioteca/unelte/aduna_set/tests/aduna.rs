// Teste pe rânduri și texte inventate de noi (niciun text din surse). Valorile așteptate sunt socotite de mână;
// amprentele FNV-1a cu martorul Python din `tests/proba/martor_fnv.py`.
use aduna_set::*;

#[test]
fn randuri_de_verdict() {
    assert_eq!(rand_verdict("123#2 · 45 · PĂSTREZ · - · 0"), Some(("123#2".into(), 45, Verdict::Pastrez)));
    assert_eq!(rand_verdict("7#1 · 10 · SEMN · INTERN · 0"), Some(("7#1".into(), 10, Verdict::Semn("INTERN".into()))));
    assert_eq!(rand_verdict("7#1|10|scot|oameni|0"), Some(("7#1".into(), 10, Verdict::Scot("OAMENI".into()))));
    assert_eq!(rand_verdict("7#1\t1.234\tSEMN\tNUME\t0"), Some(("7#1".into(), 1234, Verdict::Semn("NUME".into()))));
    // codul ALTUL vine cu trei cuvinte: se ia doar primul
    assert_eq!(rand_verdict("9 · 3 · SCOT · ALTUL trei cuvinte aici · 0"), Some(("9".into(), 3, Verdict::Scot("ALTUL".into()))));
    assert_eq!(rand_verdict("x · abc · SCOT · GOL · 0"), None);
    assert_eq!(rand_verdict("x · 3 · POATE · GOL · 0"), None);
    assert_eq!(rand_verdict(""), None);
}

#[test]
fn randuri_de_jurnal() {
    let j = rand_jurnal("12#3 · 4 · si · și · diacritice").unwrap();
    assert_eq!((j.id.as_str(), j.loc, j.era.as_str(), j.e.as_str(), j.fel.as_str()), ("12#3", 4, "si", "și", "diacritice"));
    assert_eq!(rand_jurnal("12#3 · 4 · si · și"), None); // 4 câmpuri
    assert_eq!(rand_jurnal("12#3 · 0 · si · și · litera"), None); // locul începe de la 1
    assert_eq!(rand_jurnal("12#3 · 2 ·  · și · litera"), None); // „cum era” gol
}

fn ind(loc: usize, era: &str, e: &str) -> Indreptare {
    Indreptare { id: "t".into(), loc, era: era.into(), e: e.into(), fel: "litera".into() }
}

#[test]
fn indreptarile_se_pun_pe_locurile_citite() {
    let t = "Am fost la mare si am vazut  valurile.";
    let (o, n) = aplica(t, &[ind(6, "vazut", "văzut"), ind(5, "si", "și")]).unwrap_err_or_ok();
    // „si” e al 5-lea cuvânt, „vazut” al 7-lea: locul 6 e „am” → nepotrivire
    assert_eq!((o, n), (String::new(), usize::MAX));
    let (o, n) = aplica(t, &[ind(7, "vazut", "văzut"), ind(5, "si", "și")]).unwrap();
    assert_eq!(o, "Am fost la mare și am văzut  valurile."); // spațiul dublu rămâne: nu e treaba jurnalului
    assert_eq!(n, 2);
    // cuvânt repetat, scris ca două cuvinte la „cum era”
    assert_eq!(aplica("Este este bine.", &[ind(1, "Este este", "Este")]).unwrap(), ("Este bine.".into(), 2));
    // cuvânt scos de tot: pleacă și spațiul de după
    assert_eq!(aplica("a a b", &[ind(2, "a", "")]).unwrap(), ("a b".into(), 1));
    // cuvinte lipite: un cuvânt devine două
    assert_eq!(aplica("Vin cumai repede.", &[ind(2, "cumai", "cu mai")]).unwrap(), ("Vin cu mai repede.".into(), 1));
    assert_eq!(aplica("a b", &[ind(3, "c", "d")]), Err(Nepotrivire::Afara));
    assert_eq!(aplica("a b", &[ind(1, "x", "d")]), Err(Nepotrivire::Altceva));
    assert_eq!(aplica("a b c", &[ind(1, "a b", "ab"), ind(2, "b", "B")]), Err(Nepotrivire::Suprapuse));
    assert_eq!(aplica("fără nimic", &[]).unwrap(), ("fără nimic".into(), 0));
}

trait Ajutor {
    fn unwrap_err_or_ok(self) -> (String, usize);
}
impl Ajutor for Result<(String, usize), Nepotrivire> {
    fn unwrap_err_or_ok(self) -> (String, usize) {
        match self {
            Ok(x) => x,
            Err(_) => (String::new(), usize::MAX),
        }
    }
}

#[test]
fn pragul_de_unu_la_suta() {
    assert!(!peste_unu_la_suta(1, 100));
    assert!(peste_unu_la_suta(2, 100));
    assert!(peste_unu_la_suta(1, 99));
    assert!(!peste_unu_la_suta(0, 0));
}

#[test]
fn amprenta_fnv1a() {
    assert_eq!(amprenta(0, "a"), 0xe604613a248ff1ac);
    assert_eq!(amprenta(20261225, "12#3"), 0x061430e9a61bc578);
    assert_ne!(amprenta(1, "12#3"), amprenta(2, "12#3"));
}

#[test]
fn partea_b_dupa_doza_fara_sarituri() {
    // A = 900 de cuvinte; în ordinea amprentei: 40 (intră), 30 (intră), 50 (120·100 > 10·1020 → se oprește)
    assert_eq!(alege_b(900, &[(3, 50), (1, 40), (2, 30)], 10), vec![1, 2]);
    // primul nu încape → nu se sare la cel mai scurt
    assert_eq!(alege_b(900, &[(1, 200), (2, 10)], 10), Vec::<usize>::new());
    assert_eq!(alege_b(900, &[(1, 10)], 0), Vec::<usize>::new());
    assert_eq!(alege_b(0, &[(1, 10)], 100), vec![0]);
}

#[test]
fn locul_fiecarui_text() {
    let s = |x: &str| Loc::Afara(x.into());
    assert_eq!(loc(true, Some(&Verdict::Pastrez), None), s("EXAMEN"));
    assert_eq!(loc(false, None, None), s("NECITIT"));
    assert_eq!(loc(false, Some(&Verdict::Pastrez), None), Loc::A);
    assert_eq!(loc(false, Some(&Verdict::Scot("URAT".into())), None), s("SCOT_URAT"));
    assert_eq!(loc(false, Some(&Verdict::Semn("INTERN".into())), Some("TRECE")), Loc::B);
    assert_eq!(loc(false, Some(&Verdict::Semn("INTERN".into())), Some("JARGON")), s("INTERN_SITA_JARGON"));
    assert_eq!(loc(false, Some(&Verdict::Semn("INTERN".into())), None), s("INTERN_FARA_SITA"));
    assert_eq!(loc(false, Some(&Verdict::Semn("NUME".into())), Some("TRECE")), s("NUME_DE_RECITIT"));
    assert_eq!(loc(false, Some(&Verdict::Semn("DELICAT".into())), Some("TRECE")), s("SEMN_DELICAT"));
}

#[test]
fn json_scris_si_citit_inapoi() {
    let mut o = String::new();
    json::scrie_sir(&mut o, "a\"b\\c\nd\u{1}ș");
    assert_eq!(o, "\"a\\\"b\\\\c\\nd\\u0001ș\"");
    assert_eq!(json::citeste(&o).unwrap(), json::Val::Sir("a\"b\\c\nd\u{1}ș".into()));
}

#[test]
fn randurile_de_rezumat_si_jurnalele_goale() {
    use aduna_set::{e_jurnal_gol, e_rezumat, lasa_neindreptat};
    assert!(e_rezumat("REZUMAT · 82 texte · 40.120 cuvinte"));
    assert!(e_rezumat("Rezumat felie 3 | PĂSTREZ 10"));
    assert!(!e_rezumat("1#1 · 200 · PĂSTREZ · - · 0"));
    assert!(e_jurnal_gol("(nicio îndreptare)"));
    assert!(e_jurnal_gol("5#1 · (nicio îndreptare)"));
    assert!(e_jurnal_gol("Nicio indreptare."));
    assert!(!e_jurnal_gol("1#1 · 3 · sti · știi · diacritice"));
    assert!(!e_jurnal_gol("1#1 · 3 · nicio îndreptare"));
    // Î44 (b): o singură îndreptare, sub 100 de cuvinte
    assert!(lasa_neindreptat(1, 99));
    assert!(!lasa_neindreptat(1, 100));
    assert!(!lasa_neindreptat(2, 50));
}

#[test]
fn regula_gaurii_0_3_0() {
    // același fir: nicio gaură
    let d = deosebire(&["Întreb ceva?", "Răspuns."], &["Întreb ceva?", "Răspuns."]);
    assert!(!d.schimbat());
    assert_eq!(d, Deosebire::default());
    // cod pierdut la desfacerea veche: un text diferă
    let d = deosebire(&["Codul este:\nCe greșesc?", "Așa."], &["Codul este:\n```\nx\n```\nCe greșesc?", "Așa."]);
    assert_eq!((d.texte, d.alt_numar, d.goluri_ramase), (1, false, 0));
    // golul rămas în desfacerea plină se numără
    let d = deosebire(&["Am pus  aici."], &["Am pus […] aici, […]."]);
    assert_eq!((d.texte, d.goluri_ramase), (1, 2));
    // o replică în plus: alt număr de texte
    let d = deosebire(&["Q", "R1"], &["Q", "R1", "R2"]);
    assert!(d.schimbat() && d.alt_numar);
    assert_eq!(d.texte, 1);
    // regula 1b vine după EXAMEN și înaintea verdictului
    assert_eq!(loc_cu_gauri(true, true, Some(&Verdict::Pastrez), None), Loc::Afara("EXAMEN".into()));
    assert_eq!(loc_cu_gauri(false, true, Some(&Verdict::Pastrez), None), Loc::Afara("GAURA_DESFACERE".into()));
    assert_eq!(loc_cu_gauri(false, true, None, None), Loc::Afara("GAURA_DESFACERE".into()));
    assert_eq!(loc_cu_gauri(false, false, Some(&Verdict::Pastrez), None), Loc::A);
    assert_eq!(loc(false, Some(&Verdict::Pastrez), None), Loc::A);
}

#[test]
fn textele_unui_fir() {
    let v = json::citeste(r#"{"id": "1#2", "intrebare": "Q?", "raspunsuri": [{"text": "a", "adancime": 1}, {"text": "b"}]}"#).unwrap();
    assert_eq!(texte_fir(&v), Some(vec!["Q?", "a", "b"]));
    let v = json::citeste(r#"{"id": "1#2", "intrebare": "Q?"}"#).unwrap();
    assert_eq!(texte_fir(&v), None);
    let v = json::citeste(r#"{"id": "1#2", "intrebare": "Q?", "raspunsuri": [{"nu_text": 1}]}"#).unwrap();
    assert_eq!(texte_fir(&v), None);
}

#[test]
fn oameni_scoate_si_din_partea_a() {
    // texte inventate; adresele sunt din spațiile rezervate pentru documentație (RFC 5737, „exemplu”)
    assert_eq!(cu_oameni(Loc::A, "Scrieți-mi la ana.test@exemplu.ro vă rog."), Loc::Afara(String::from("OAMENI_EMAIL")));
    assert_eq!(cu_oameni(Loc::A, "Cum a spus 192.0.2.15 mai sus, așa e."), Loc::Afara(String::from("OAMENI_IP")));
    assert_eq!(cu_oameni(Loc::B, "Sunați la 0722 123 456."), Loc::Afara(String::from("OAMENI_TELEFON")));
    assert_eq!(cu_oameni(Loc::A, "Râul are 40 de kilometri din 1990."), Loc::A);
    assert_eq!(cu_oameni(Loc::Afara(String::from("EXAMEN")), "x@y.ro"), Loc::Afara(String::from("EXAMEN")));
}

#[test]
fn oameni_0_5_0_felurile_si_ce_nu_e_om() {
    use aduna_set::fel_oameni as f;
    // ce e om (adrese din spațiile rezervate pentru documentație; numere inventate)
    assert_eq!(f("Scrieți-mi la ana.test@exemplu.ro vă rog."), Some("EMAIL"));
    assert_eq!(f("@192.0.2.15: ne arătați sursa?"), Some("IP"));
    assert_eq!(f("un utilizator anonim(198.51.100.7), eu(203.0.113.9) nu am spus"), Some("IP"));
    assert_eq!(f("vezi https://ro.wikipedia.org/wiki/Special:Contribu%C8%9Bii/192.0.2.15 aici"), Some("IP"));
    assert_eq!(f("Cum a spus 2001:db8:85a3:0:0:8a2e:370:7334 mai sus"), Some("IP"));
    assert_eq!(f("@~2026-12345-67: după ton, par aceeași persoană"), Some("CONT_TEMPORAR"));
    assert_eq!(f("Sunați la 0722 123 456."), Some("TELEFON"));
    assert_eq!(f("tf. 0700000001, mulțumesc"), Some("TELEFON"));
    assert_eq!(f("din străinătate: +40 700 000 001"), Some("TELEFON"));
    assert_eq!(f("pagina lui: https://ro.wikipedia.org/wiki/Utilizator:Ana_Test"), Some("PAGINA_UTILIZATOR"));
    assert_eq!(f("(https://ro.wikipedia.org/w/index.php?title=Discu%C8%9Bie_utilizator:Ana_Test&action=edit)"), Some("PAGINA_UTILIZATOR"));
    assert_eq!(f("https://en.wikipedia.org/wiki/User_talk:Example"), Some("PAGINA_UTILIZATOR"));
    // 0.5.1, după proba de încercare din 26 dec (§9e)
    assert_eq!(f("Conex: https://commons.wikimedia.org/w/index.php?title=Commons:Noticeboard/User_problems&oldid=1#User:Exemplu_Test"), Some("PAGINA_UTILIZATOR"));
    // conturile de pe alte site-uri nu se ghicesc după formă (pe probe: mai ales instituții)
    assert_eq!(f("poza: http://www.flickr.com/photos/exemplutest/1234567890/"), None);
    assert_eq!(f("https://commons.wikimedia.org/w/index.php?title=Commons:Noticeboard/User_problems&oldid=1"), None);
    assert_eq!(f("site-ul https://www.facebook.com/ și https://box.com/fișier"), None);
    // ce NU e om (de felul celor care semnau degeaba „9+ cifre” pe proba de 270 de fire)
    assert_eq!(f("ISBN 978-9975-67-159-0, Chișinău, 2007"), None);
    assert_eq!(f("ISBN: 0309100658 4, National Academies Press"), None);
    assert_eq!(f("un factor de exact 9.192.631.770 perioade"), None);
    assert_eq!(f("incluși în perioada 1920-1950/1960 și apoi 1990 1991 1992 1993"), None);
    assert_eq!(f("peste râul Cașin (46.123456789, 26.987654321)."), None);
    assert_eq!(f("vezi http://www.exemplu.ro/viewtopic.php?f=1&t=0283390123 și en:Special:Diff/1234567890."), None);
    assert_eq!(f("valoarea e 0.000000001 secunde"), None);
    assert_eq!(f("Format:Cafenea și Wikipedia:Oracol/Arhivă/2015"), None);
    assert_eq!(f("versiunea 1.2.3 din 12:30:45"), None);
    assert_eq!(f("https://ro.wikipedia.org/wiki/Wikipedia:Oracol"), None);
    assert_eq!(f("[utilizator] are dreptate"), None);
    // cu_oameni dă felul în cod
    assert_eq!(cu_oameni(Loc::A, "Sunați la 0722 123 456."), Loc::Afara(String::from("OAMENI_TELEFON")));
}
