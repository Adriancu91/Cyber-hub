// Teste pe texte și exporturi INVENTATE de sesiunea `biblioteca` (29 dec 2026); niciun rând din vreo conversație reală.
use extrage_adrian::*;

const LUNG: &str = "Vreau să facem planul pentru Kronos așa încât să învețe întâi limba și apoi raționamentul, pas cu pas.";

#[test]
fn regulile_private() {
    let l: Vec<String> = Vec::new();
    assert_eq!(judeca("Am pus cheia ghp4f7Kx9QmZ2rT8vB1nL6sD3wY5 pe laptop și merge acum bine.", &l), Some("P_CHEIE"));
    assert_eq!(judeca("Îți spun parola de la router ca să intri și tu pe el mâine.", &l), Some("P_CHEIE"));
    assert_eq!(judeca("Intră pe https://exemplu.invalid/pagina și spune-mi ce vezi acolo acum.", &l), Some("P_RETEA"));
    assert_eq!(judeca("Laptopul e la 192.0.2.17:8080 în rețeaua de acasă, de acolo pornește.", &l), Some("P_RETEA"));
    assert_eq!(judeca("Placa are adresa 00:1A:2B:3C:4D:5E și nu o mai găsește deloc azi.", &l), Some("P_RETEA"));
    assert_eq!(judeca("Sună-mă la 0700 000 000 când termini cu Kronos ce ai de făcut azi.", &l), Some("P_DATE"));
    assert_eq!(judeca("Scrie-mi pe nimeni@exemplu.invalid când e gata partea de bibliotecă.", &l), Some("P_DATE"));
    assert_eq!(judeca("Placa a costat 4500 lei și cred că merită pentru ce facem cu ea.", &l), Some("P_BANI"));
    assert_eq!(judeca("Am dat $300 pe discul nou și încă nu l-am montat în calculator.", &l), Some("P_BANI"));
    assert_eq!(judeca("Am buletinul cu seria XY 000000 în buzunar dar nu contează pentru asta.", &l), Some("P_SERIE"));
    assert_eq!(judeca("Am parcat mașina B 00 XYZ lângă bloc și am venit să lucrăm acum.", &l), Some("P_SERIE"));
    assert_eq!(judeca("Am vorbit ieri cu Ionel Popescu despre placă și i-a plăcut ideea mea.", &l), Some("P_NUME"));
    assert_eq!(judeca("I-am spus și lui Mihai că facem un model nou de la zero, pe placa mea.", &l), Some("P_NUME"));
    // cuvintele cunoscute nu sunt nume de oameni
    assert_eq!(judeca("Vreau ca Cyber Universe să ruleze Kronos fără Windows, direct pe placă, curând.", &l), None);
    assert_eq!(judeca("Spune-i lui Kronos că mâine pornim proba lungă pe placă și să fie gata.", &l), None);
    // lista lui Adrian lărgește cuvintele cunoscute
    let lasa = vec!["Ionel".to_string(), "Popescu".to_string()];
    assert_eq!(judeca("Am vorbit ieri cu Ionel Popescu despre placă și i-a plăcut ideea mea.", &lasa), None);
}

#[test]
fn subiectele_care_raman_afara() {
    let l: Vec<String> = Vec::new();
    assert_eq!(judeca("Diseară stau cu soția și cu copiii, mâine reluăm lucrul la Kronos.", &l), Some("S_FAMILIE"));
    assert_eq!(judeca("La firmă am treabă multă, dar seara mă uit la ce a făcut biblioteca.", &l), Some("S_FIRMA"));
    assert_eq!(judeca("Nu mai am bani de încă o placă video luna asta, rămânem cu ce avem.", &l), Some("S_BANI"));
}

#[test]
fn bucatile_lipite_merg_deoparte() {
    let l: Vec<String> = Vec::new();
    assert_eq!(judeca("Uite ce dă:\n```\nfn main() {}\n```\nce zici de asta?", &l), Some("D_COD"));
    assert_eq!(judeca("Am rulat așa:\nlet x = 5;\nlet y = x + 1;\nși nu merge cum trebuie deloc.", &l), Some("D_COD"));
    let jurnal = "12:01:03 pornit\n12:01:04 citit 512 o\n12:01:05 oprit la pasul 3\nce înseamnă oare asta pentru placă?";
    assert_eq!(judeca(jurnal, &l), Some("D_JURNAL"));
    let sume = "Uite: 0x2c1ff 0x0000 0x1a2b 0x3c4d 0x5e6f 0x7a8b 0x9c0d 0x1e2f 0x3a4b 0x5c6d 0x7e8f 0x9a0b 0x1c2d 0x3e4f 0x5a6b 0x7c8d";
    // un șir lung lipit (cifre și litere) e tratat ca o cheie: mai strict
    assert_eq!(judeca("Uite: 0x2c1ff/0x0000/0x1a2b/0x3c4d/0x5e6f/0x7a8b/0x9c0d", &l), Some("P_CHEIE"));
    assert_eq!(judeca(sume, &l), Some("D_JURNAL"));
    let mut lung = String::new();
    for _ in 0..30 {
        lung.push_str(LUNG);
        lung.push(' ');
    }
    assert!(cuvinte(&lung) > MAX_CUVINTE_BUCATA);
    assert_eq!(judeca(&lung, &l), Some("D_LUNG"));
    // aceleași cuvinte în paragrafe scurte nu sunt o „bucată lungă”
    let paragrafe = lung.replace("pas. ", "pas.\n\n");
    assert_eq!(judeca(&paragrafe, &l), None);
    assert!(e_deoparte("D_COD") && !e_deoparte("SCURT") && !e_deoparte("P_NUME"));
}

#[test]
fn scurt_limba_si_textul_neschimbat() {
    assert_eq!(judeca_dupa("Da, continuă."), Some("SCURT"));
    assert_eq!(judeca_dupa("Please write the whole plan for the model and send it to me when it is ready."), Some("LIMBA"));
    assert_eq!(judeca_dupa(LUNG), None);
    // fără diacritice e tot română
    assert_eq!(judeca_dupa("vreau sa facem planul pentru kronos ca sa invete limba si apoi restul"), None);
}

#[test]
fn alegerea_conversatiilor() {
    let mut c = Conversatie { titlu: "Planul lui Kronos".into(), ..Default::default() };
    assert_eq!(alege(&c), Alegere::Titlu);
    c.titlu = "Factura pentru Kronos".into();
    assert_eq!(alege(&c), Alegere::AfaraTitlu);
    c.titlu = "Întrebare".into();
    assert_eq!(alege(&c), Alegere::Nealeasa);
    for t in ["Ce face Kronos azi pe placă, a pornit proba?", "Spune-mi și de cyber-gpu ce s-a mai făcut azi."] {
        c.oameni.push(MesajOm { text: t.into(), ..Default::default() });
    }
    assert_eq!(alege(&c), Alegere::Cuvinte);
    // „kronosul” se potrivește, „akronos” nu (cheia e la început de cuvânt)
    assert!(are_cheie(&pliat("Kronosul meu"), "kronos") && !are_cheie(&pliat("akronos"), "kronos"));
}

#[test]
fn forma_se_poate_schimba() {
    let mut f = Forma::default();
    citeste_forma("# de la Laborator\nmesaje = messages\nom=user\natasari=attachments, files, images\n", &mut f).unwrap();
    assert_eq!((f.mesaje.as_str(), f.om.as_str(), f.atasari.len()), ("messages", "user", 3));
    assert!(citeste_forma("necunoscut=x", &mut f).is_err());
    assert!(citeste_forma("fara egal", &mut f).is_err());
}

#[test]
fn exportul_inventat_de_la_capat_la_capat() {
    let t = std::fs::read_to_string(concat!(env!("CARGO_MANIFEST_DIR"), "/tests/proba/export.json")).unwrap();
    let j = pachet_kronos::json::citeste(&t).unwrap();
    let (conv, vz) = citeste_export(&j, &Forma::default()).unwrap();
    assert_eq!((vz.conversatii, vz.mesaje_om, vz.mesaje_asistent, vz.atasari), (3, 9, 6, 1));
    let r = ruleaza(&conv, &[], &[]);
    let al: Vec<&str> = r.alegeri.iter().map(|a| a.nume()).collect();
    assert_eq!(al, ["ALEASA_TITLU", "AFARA_TITLU", "ALEASA_CUVINTE"]);
    let m: Vec<(&str, Option<&str>)> = r.mesaje.iter().map(|m| (m.id.as_str(), m.motiv)).collect();
    let motive: Vec<Option<&str>> = m.iter().map(|x| x.1).collect();
    assert_eq!(
        motive,
        [
            None,               // c1 m1: mesaj bun
            Some("SCURT"),      // c1 m2: „Da, continuă.”
            Some("D_COPIAT"),   // c1 m3: lipit din răspunsul de dinainte al asistentului
            Some("FARA_TEXT"),  // c1 m4: doar un rezultat de unealtă și o atașare
            Some("DUBLURA"),    // c1 m5: același text ca m1
            None,               // c3 m1
            Some("P_NUME"),     // c3 m2
        ]
    );
    // R1: nimic din textul asistentului și nimic din rezultatul uneltei nu ajunge într-un mesaj luat
    for x in &r.mesaje {
        assert!(!x.text.contains("ASISTENT") && !x.text.contains("UNEALTA"), "{}", x.id);
    }
    // R5: textul e cel din export, doar fără albul de la capete
    assert_eq!(r.mesaje[0].text, "Vreau să facem planul pentru Kronos așa încât să învețe întâi limba și apoi raționamentul.");
    assert!(r.mesaje[0].id.starts_with("chat-") && r.mesaje[0].id.ends_with("-0001"));
    let lista = lista_validare(&conv, &r, &[]);
    for x in &lista {
        assert!(x.starts_with("c-") || x.starts_with("chat-"));
    }
}

#[test]
fn validarea_tine_conversatiile_intregi() {
    // 40 de conversații inventate, cu câte două mesaje bune: validarea ia conversații întregi, niciodată jumătăți
    let mut conv = Vec::new();
    for i in 0..40 {
        let mut c = Conversatie { id: format!("conv-inventata-{}", i), titlu: "Kronos".into(), ..Default::default() };
        for k in 0..2 {
            c.oameni.push(MesajOm {
                text: format!("Mesajul {} din conversația {} spune ce vreau să facă Kronos mâine dimineață la proba de pe placă.", k, i),
                ..Default::default()
            });
            c.poz_oameni.push(k * 2);
        }
        conv.push(c);
    }
    let r = ruleaza(&conv, &[], &[]);
    let mut val_conv = std::collections::BTreeSet::new();
    for m in &r.mesaje {
        assert!(m.motiv.is_none(), "{} {:?}", m.id, m.motiv);
        if matches!(m.validare, Some("V1_CHEIE") | Some("V4_MINIM")) {
            val_conv.insert(m.conv);
        }
    }
    assert!(!val_conv.is_empty());
    for ci in &val_conv {
        assert!(r.mesaje.iter().filter(|m| m.conv == *ci).all(|m| m.validare.is_some()));
    }
    // V2: lista veche se păstrează
    let lista = lista_validare(&conv, &r, &[]);
    let r2 = ruleaza(&conv, &[], &lista);
    let v1: Vec<bool> = r.mesaje.iter().map(|m| m.validare.is_some()).collect();
    let v2: Vec<bool> = r2.mesaje.iter().map(|m| m.validare.is_some()).collect();
    assert_eq!(v1, v2);
}

// ---------------------------------------------------------------- 0.4.0: felurile lui P_CHEIE (doar numărate)

#[test]
fn felurile_cheii_doar_numarate() {
    let hex = "commitul 2f17bc468aa0b1c2d3e4f5061728394a5b6c7d8e e bun";
    let cale = "vezi dosarul laborator-tuf/biblioteca/dgt-tm-2012 pentru sume";
    let tok = "cheia mea e sk_test_51HaBcDeFgHiJkLmNoPqRsTuVwXyZ0123456789 de pus";
    // judecata nu se schimbă: toate trei sunt P_CHEIE, ca în 0.3.0
    for t in [hex, cale, tok] {
        assert_eq!(judeca(t, &[]), Some("P_CHEIE"), "{}", t);
    }
    assert_eq!(fel_cheie(hex), Some("DOAR_HEX"));
    assert_eq!(fel_cheie(cale), Some("DOAR_CALE"));
    assert_eq!(fel_cheie(tok), Some("TOKEN"));
    assert_eq!(fel_cheie(&format!("{} și {}", hex, cale)), Some("HEX_SI_CALE"));
    assert_eq!(fel_cheie("-----BEGIN OPENSSH PRIVATE KEY----- și restul"), Some("BEGIN"));
    assert_eq!(fel_cheie("ți-am scris parola pe hârtie, nu aici"), Some("PAROLA"));
    // o cheie cu „/” și „+” (base64) nu e cale; o bucată lungă între „/” nici ea
    assert_eq!(fel_cheie("aB3dE5fG7hI9jK1lM3nO5p/Q7rS9tU1vW3xY5z+A="), Some("TOKEN"));
    assert_eq!(fel_cheie("x/aB3dE5fG7hI9jK1lM3nO5pQ7rS9tU1"), Some("TOKEN"));
    // pentru orice mesaj judecat P_CHEIE, felul există
    assert_eq!(fel_cheie("un mesaj obișnuit despre Kronos, fără nimic lung"), None);
    for k in FELURI_CHEIE {
        assert!(!k.is_empty());
    }
}

#[test]
fn semnele_de_bucata_lipita_doar_numarate() {
    // inventat: un mesaj cu o sumă și un bloc de cod (ar fi fost D_COD), unul cu o sumă și vorbă obișnuită
    let mut c = Conversatie { id: String::from("lipit-inventat"), titlu: String::from("Kronos"), ..Default::default() };
    for (i, t) in [
        "Kronos: am rulat asta\n```\nsha256sum 2f17bc468aa0b1c2d3e4f5061728394a5b6c7d8e\n```\nsi a mers bine pana la capat",
        "Kronos are commitul 2f17bc468aa0b1c2d3e4f5061728394a5b6c7d8e pe care il vreau verificat azi de tine",
    ]
    .iter()
    .enumerate()
    {
        c.oameni.push(MesajOm { text: String::from(*t), ..Default::default() });
        c.poz_oameni.push(i);
    }
    let r = ruleaza(&[c], &[], &[]);
    let v: Vec<(Option<&str>, bool)> = r.mesaje.iter().map(|m| (m.motiv, m.semn_lipit)).collect();
    assert_eq!(v, [(Some("P_CHEIE"), true), (Some("P_CHEIE"), false)]);
}
