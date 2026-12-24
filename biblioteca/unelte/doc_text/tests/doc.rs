// Teste pe fragmente inventate de noi (nu din surse), câte unul pe regulă.
use doc_text::{din_html, din_md, json_sir, Glife};

fn html(s: &str) -> String { din_html(s, &Glife::default()).text() }

#[test]
fn d3_paragrafe_si_entitati() {
    let t = html("<p>Un  rand\nlung &amp; altul&mdash;gata.</p><p>Al doilea &#233; &#x41;.</p>");
    assert_eq!(t, "Un rand lung & altul—gata.\n\nAl doilea é A.");
}

#[test]
fn d3_entitate_necunoscuta_ramane_si_se_numara() {
    let d = din_html("<p>a &zzz; b</p>", &Glife::default());
    assert_eq!(d.text(), "a &zzz; b");
    assert_eq!(d.numar.entitati_necunoscute_d3, 1);
}

#[test]
fn d2_regiuni_scoase() {
    let t = html("<head><title>T</title></head><div class=navigation>[înainte]</div><script>x<y</script><p>Text.</p><style>p{}</style>");
    assert_eq!(t, "Text.");
}

#[test]
fn d4_cod_din_tt_cu_br() {
    let t = html("<p>Scriem:<p><tt>(define&nbsp;(f&nbsp;x)<br>\n&nbsp;&nbsp;(*&nbsp;x&nbsp;x))<br>\n</tt><p>Gata.");
    assert_eq!(t, "Scriem:\n\n(define (f x)\n  (* x x))\n\nGata.");
}

#[test]
fn d4_tt_in_rand_rand_nou_e_spatiu() {
    assert_eq!(html("<p>evaluam <tt>(define\nw 1)</tt> acum.</p>"), "evaluam (define w 1) acum.");
}

#[test]
fn d4_pre_si_semnul_mai_mic_din_cod() {
    let t = html("<pre>\nx := [1<<24]byte\nif a < b {}\n</pre>\n<h3>Titlu</h3><p>Dupa.</p>");
    assert_eq!(t, "x := [1<<24]byte\nif a < b {}\n\nTitlu\n\nDupa.");
}

#[test]
fn d5_glife() {
    let g = Glife::din_tsv("# comentariu\ng-1.gif\tπ\n");
    let d = din_html("<p>Aproape de <img src=\"img/g-1.gif\" border=0>/4.</p>", &g);
    assert_eq!(d.text(), "Aproape de π/4.");
    assert_eq!(d.numar.glife_d5, 1);
}

#[test]
fn d5_loc_scos_si_vecinii() {
    let t = html("<h2>Seria</h2><p>Bun.</p><p>Suma termenilor este</p><div><img src=\"f1.gif\"></div><p>unde n creste.</p><p>Alt paragraf.</p>");
    assert_eq!(t, "Seria\n\nBun.\n\nAlt paragraf.");
}

#[test]
fn d5_titlul_ramane_langa_loc_scos() {
    assert_eq!(html("<h3>Figura</h3><div><img src=\"f.gif\"></div><p>Text intreg.</p>"), "Figura\n\nText intreg.");
}

#[test]
fn d5_gaura_in_paragraf() {
    let d = din_html("<p>Valoarea <img src=\"x.gif\"> e mare.</p><p>Restul.</p>", &Glife::default());
    assert_eq!(d.text(), "Restul.");
    assert_eq!(d.numar.paragrafe_gaura_d5, 1);
}

#[test]
fn d2_tabel_e_loc_scos() {
    let t = html("<p>Rezultatele sunt:</p><table><tr><td>1</td></tr></table><p>Mai departe.</p>");
    assert_eq!(t, "Mai departe.");
}

#[test]
fn d6_note_si_exponenti() {
    let t = html("<p>Un fapt.<a name=\"call_footnote_1\" href=\"#footnote_1\"><sup><small>3</small></sup></a> Avem x<sup>2</sup> si k<sub>1</sub>.</p>");
    assert_eq!(t, "Un fapt. Avem x^2 si k_1.");
}

#[test]
fn d7_ghilimele_tex() {
    assert_eq!(html("<p>numit ``fluxul'' de date</p>"), "numit \"fluxul\" de date");
}

#[test]
fn d0_antet_html_cu_titlu() {
    let d = din_html("<!--{\n\t\"Title\": \"Ghidul\",\n\t\"Template\": true\n}-->\n<p>Primul paragraf.</p>", &Glife::default());
    assert_eq!(d.text(), "Ghidul\n\nPrimul paragraf.");
}

#[test]
fn d0_d1_md_antet_sablon_raw() {
    let s = "---\ntitle: Despre amanare\ndate: 2010-01-01\nby:\n- Ana Pop\n- Ion Ionescu\ntags:\n- x\n---\n\nIata codul:\n\n{{code \"a/b.go\" `/^func/` `/^}/`}}\n\nAcum altceva.\n\n{{raw `\n\tfunc f() {\n\t\treturn\n\t}}\n`}}\n\nGata.\n";
    let d = din_md(s);
    assert_eq!(d.titlu, "Despre amanare");
    assert_eq!(d.autori, vec!["Ana Pop".to_string(), "Ion Ionescu".to_string()]);
    assert_eq!(d.text(), "Despre amanare\n\nAcum altceva.\n\nfunc f() {\n\treturn\n}}\n\nGata.");
    assert_eq!(d.numar.incluziuni_scoase_d1, 1);
    assert_eq!(d.numar.raw_pastrate_d1, 1);
}

#[test]
fn d8_legaturi_sublinieri_titluri() {
    let s = "## Module {#module}\n\nVezi [ghidul `go`](https://ex.org/a) si **atentie** la _asta_.\nRandul doi\ncontinua. ![poza](p.png)\n\n[1]: https://ex.org\n\nnume_cu_linie ramane.\n";
    let d = din_md(s);
    assert_eq!(d.text(), "Module\n\nnume_cu_linie ramane.");
    assert_eq!(d.numar.paragrafe_gaura_d5, 1);
    let d2 = din_md("Vezi [ghidul `go`](https://ex.org/a) si **atentie** la _asta_.\nRandul doi\ncontinua.\n");
    assert_eq!(d2.text(), "Vezi ghidul go si atentie la asta. Randul doi continua.");
}

#[test]
fn d8_lista_cu_continuare_si_cod_ingradit() {
    let s = "1. Fa un fisier\n    in dosar.\n2. Pune:\n\n    ```\n    package main\n    ```\n\n    Un program e in `main`.\n\nDupa lista.\n\n\tcod indentat\n";
    let d = din_md(s);
    assert_eq!(d.text(), "1. Fa un fisier in dosar.\n\n2. Pune:\n\npackage main\n\nUn program e in main.\n\nDupa lista.\n\ncod indentat");
    assert_eq!(d.blocuri.iter().filter(|b| b.cod).count(), 2);
}

#[test]
fn json_scapari() {
    assert_eq!(json_sir("a\"b\\c\nd\u{1}"), "\"a\\\"b\\\\c\\nd\\u0001\"");
}

#[test]
fn d8_comentarii_citat_rupere() {
    let s = "Inainte <!-- ascuns --> dupa.\n\n<!-- ignore: cod simplificat -->\n\n```rust\n// <!-- in cod ramane -->\n# fn main() {\nlet x = 1;\n# }\n```\n\n> Nota: unu.\n>\n> Doi\\\n> trei.\n";
    let d = din_md(s);
    assert_eq!(d.text(), "Inainte dupa.\n\n// <!-- in cod ramane -->\nlet x = 1;\n\nNota: unu.\n\nDoi trei.");
    assert_eq!(d.numar.linii_ascunse_d4, 2);
}

#[test]
fn d1b_incluziuni_rust() {
    let fisier = "fn a() {}\n// ANCHOR: aici\nfn b() {}\n// ANCHOR_END: aici\n// ANCHOR: acolo\nfn c() {}\n// ANCHOR_END: acolo\n";
    let citeste = |cale: &str| if cale == "ex/main.rs" { Some(fisier.to_string()) } else { None };
    let s = "Cod:\n\n```rust\n{{#rustdoc_include ex/main.rs:aici}}\n```\n\nRandul doi:\n\n```text\n{{#include ex/main.rs:3}}\n```\n\nToate:\n\n```text\n{{#include ex/main.rs::1}}\n```\n\nLipsa:\n\n{{#include nu/exista.rs}}\n\nGata.";
    let d = doc_text::din_md_cu(s, &citeste);
    assert_eq!(d.text(), "Cod:\n\nfn b() {}\n\nRandul doi:\n\nfn b() {}\n\nToate:\n\nfn a() {}\n\nGata.");
    assert_eq!(d.numar.incluziuni_desfacute_d1, 3);
    assert_eq!(d.numar.incluziuni_scoase_d1, 1);
}
