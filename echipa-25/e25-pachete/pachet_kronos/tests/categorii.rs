//! Proba lui `categorii` și `raft` (runda a cincisprezecea, `../CATEGORII.md`): o arhivă mică scrisă de noi
//! (`tests/aur/categorii/mica.xml`, texte inventate de noi), cu așteptările scrise înaintea rulării.

use std::fs;
use std::path::{Path, PathBuf};
use std::process::Command;

use pachet_kronos::categorii::{self, Formate};
use pachet_kronos::raft::{self, Arbore, Potrivire};

fn aur() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR")).join("tests/aur/categorii")
}

#[test]
fn categorii_scrise() {
    let w = "Text.\n[[Categorie:Fizică]]\n[[Categorie:fizicieni_români|Popescu, Ion]]\n[[:Categorie:Legătură]]\n\
             <!-- [[Categorie:Ascunsă]] --><nowiki>[[Categorie:Nu]]</nowiki>\n[[Category:  Chimie  ]]\n\
             [[Categorie:{{{1}}}]] [[Categorie:Fizică]] [[Fișier:x.jpg|[[Categorie:Din imagine]]]]";
    assert_eq!(categorii::din_text(w), ["Fizică", "Fizicieni români", "Chimie", "Din imagine"]);
}

#[test]
fn nume_de_formate() {
    let w = "{{Ciot-fizică}} {{Format:Casetă_om|nume={{PAGENAME}}}} {{#if:{{{a|}}}|{{Da}}}} {{DEFAULTSORT:X}} \
             {{subst:Semnătură}} {{ citat | a }} {{!}} {{lang|en|x}}";
    assert_eq!(categorii::formate_folosite(w),
        ["Ciot-fizică", "Casetă om", "Da", "Semnătură", "Citat", "Lang"]);
}

#[test]
fn categorii_din_formate() {
    // doar cele în afara oricărui {{…}}, fără <noinclude>, doar <onlyinclude> dacă e
    let f1 = "Ciot.<includeonly>[[Categorie:Cioturi fizică]]</includeonly><noinclude>[[Categorie:Formate ciot]]</noinclude>\
              {{#if:{{{a|}}}|[[Categorie:Doar cu a]]}}[[Categorie:{{{cat}}}]]{{Ciot}}";
    assert_eq!(categorii::din_format(f1), ["Cioturi fizică"]);
    assert_eq!(categorii::chemari_sigure(f1), ["Ciot"]);
    let f2 = "Afară [[Categorie:Nu]] <onlyinclude>[[Categorie:Da]]{{X|{{Y}}}}</onlyinclude>";
    assert_eq!(categorii::din_format(f2), ["Da"]);
    assert_eq!(categorii::chemari_sigure(f2), ["X"]);

    let mut f = Formate::default();
    f.adauga("Format:Ciot-fizică", f1, None);
    f.adauga("Format:Ciot", "[[Categorie:Cioturi]]{{Ciot-fizică}}", None); // buclă
    f.adauga("Format:Ciot fizica", "", Some("Format:Ciot-fizică"));
    f.adauga("Format:R1", "", Some("Format:R2"));
    f.adauga("Format:R2", "", Some("Format:R1")); // buclă de redirecționări
    assert_eq!(f.categorii("Ciot fizica"), ["Cioturi fizică", "Cioturi"]);
    assert_eq!(f.categorii("Ciot"), ["Cioturi", "Cioturi fizică"]);
    assert!(f.categorii("R1").is_empty());
    assert!(f.categorii("Nu există").is_empty());
}

#[test]
fn potrivirea() {
    let p = "# raft\tfel\tvaloare\n\
             științe\tarbore\tFizică\t2\n\
             științe\texact\tChimie\n\
             oameni\ttermina\tîn viață\n\
             -\tincepe\tarticole \n\
             -\texact\tFizicieni morți\n\
             mecanică\tcontine\tmotoare\n";
    let r = raft::citeste_potrivire(p).unwrap();
    assert_eq!(r.len(), 6);
    let a = Arbore::din_tsv("Mecanica cuantică\tFizică\nFizicieni\tFizică\nFizicieni români\tFizicieni\n\
                             Fizicieni din Iași\tFizicieni români\nFizică\tFizicieni din Iași\n").unwrap();
    let m = Potrivire::noua(&r, &a);
    let v = |c: &[&str]| m.rafturi(c.iter().copied()).into_iter().collect::<Vec<_>>();
    assert_eq!(v(&["Fizicieni români"]), ["științe"]); // adâncimea 2
    assert!(v(&["Fizicieni din Iași"]).is_empty()); // adâncimea 3: nu
    assert_eq!(v(&["Chimie", "Oameni în viață"]), ["oameni", "științe"]);
    assert!(v(&["Articole care necesită surse"]).is_empty());
    assert_eq!(v(&["Motoare cu ardere internă", "Fizicieni morți"]), ["mecanică"]);
    assert!(v(&[]).is_empty());
    for gresit in ["a\tb", "r\talt\tx", "r\texact\tx\t2", "r\tarbore\tx\tdoi", "\texact\tx"] {
        assert!(raft::citeste_potrivire(gresit).is_err(), "{:?}", gresit);
    }
}

#[test]
fn programele_pe_arhiva_mica() {
    let tmp = std::env::temp_dir().join(format!("categorii_proba_{}", std::process::id()));
    let _ = fs::remove_dir_all(&tmp);
    fs::create_dir_all(&tmp).unwrap();
    let arh = aur().join("mica.xml.bz2");
    let st = Command::new(env!("CARGO_BIN_EXE_categorii")).arg("--arhiva").arg(&arh)
        .arg("--iesire").arg(tmp.join("c")).output().unwrap();
    assert!(st.status.success(), "{}", String::from_utf8_lossy(&st.stderr));
    let jsonl = fs::read_to_string(tmp.join("c/categorii.jsonl")).unwrap();
    assert_eq!(jsonl, fs::read_to_string(aur().join("categorii_asteptat.jsonl")).unwrap());
    let arb = fs::read_to_string(tmp.join("c/arbore.tsv")).unwrap();
    assert_eq!(arb, "Fizicieni\tFizică\nFizicieni\tOameni după ocupație\nFizică\tȘtiințe\nMecanică\tFizică\n");
    let num = fs::read_to_string(tmp.join("c/numaratori.json")).unwrap();
    assert!(num.contains("\"articole\": 5,"), "{}", num);
    assert!(num.contains("\"articole_fara_nicio_categorie\": 1,"), "{}", num);
    assert!(num.contains("\"articole_doar_cu_categorii_din_formate\": 1,"), "{}", num);
    // a doua oară în același dosar: refuz, nimic schimbat
    let st = Command::new(env!("CARGO_BIN_EXE_categorii")).arg("--arhiva").arg(&arh)
        .arg("--iesire").arg(tmp.join("c")).output().unwrap();
    assert!(!st.status.success());
    assert_eq!(fs::read_to_string(tmp.join("c/categorii.jsonl")).unwrap(), jsonl);

    fs::write(tmp.join("potrivire.tsv"), "științe\tarbore\tȘtiințe\t3\n-\tincepe\tciot\noameni\texact\tFizicieni\n").unwrap();
    let st = Command::new(env!("CARGO_BIN_EXE_raft")).arg("--categorii").arg(tmp.join("c/categorii.jsonl"))
        .arg("--arbore").arg(tmp.join("c/arbore.tsv")).arg("--potrivire").arg(tmp.join("potrivire.tsv"))
        .arg("--iesire").arg(tmp.join("r")).output().unwrap();
    assert!(st.status.success(), "{}", String::from_utf8_lossy(&st.stderr));
    let r = fs::read_to_string(tmp.join("r/rafturi.tsv")).unwrap();
    assert_eq!(r, "10\tEnergie\tștiințe\n11\tIon Fizicianul\toameni,științe\n12\tGol\t\n13\tMotor\tștiințe\n\
                   14\tDoar ciot\t\n");
    let n = fs::read_to_string(tmp.join("r/numaratori.json")).unwrap();
    assert!(n.contains("\"fara_raft\": 2,"), "{}", n);
    assert!(n.contains("\"pe_doua_sau_mai_multe\": 1,"), "{}", n);
    let _ = fs::remove_dir_all(&tmp);
}
