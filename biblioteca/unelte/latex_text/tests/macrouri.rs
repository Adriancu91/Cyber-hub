// R8 / R9 pe fragmente inventate de noi.
use latex_text::macrouri::{citeste, desfa, NumarMacro};
use latex_text::{scoate_cu, Optiuni};

const TAB: &str = "# proba\nenot\t0\tm\t\\neg\neand\t0\tm\t\\,\\&\\,\nscript\t1\tm\t\\mathscr{#1}\ndefine\t1\tt\t#1\nex\t1\te\t\nref\t1\tr\t\n";

fn d(s: &str) -> String {
    let m = citeste(TAB).unwrap();
    let mut n = NumarMacro::default();
    desfa(s, &m, &mut n)
}

#[test]
fn in_formula_si_in_text() {
    assert_eq!(d(r"$\enot A$ and \enot"), r"$\neg A$ and $\neg$");
    // numele comenzii nu se lipește de litera care urmează
    assert_eq!(d(r"$\enot\enot A \eand B$"), r"$\neg\neg A \,\&\,B$");
    assert_eq!(d(r"$x \enot{}y$"), r"$x \neg{}y$");
}

#[test]
fn formule_alaturate_se_lipesc() {
    assert_eq!(d(r"\script{A}\eand\script{B} is"), r"$\mathscr{A}\,\&\,\mathscr{B}$ is");
    assert_eq!(d(r"\script{A}$=1$"), r"$\mathscr{A}=1$");
    assert_eq!(d(r"\enot$K$"), r"$\neg K$");
    assert_eq!(d(r"\script{A} and \script{B}"), r"$\mathscr{A}$ and $\mathscr{B}$");
}

#[test]
fn exemple_si_trimiteri() {
    let s = "\\chapter{A}\n\\item[\\ex{x}] One.\n\\item[\\ex{y}] Two.\nSee \\ref{y} and \\ref{sec}.\n\\chapter{B}\n\\item[\\ex{z}] Three, unlike \\ref{x}.";
    assert_eq!(
        d(s),
        "\\chapter{A}\n\\item[1.] One.\n\\item[2.] Two.\nSee 2 and \\ref{sec}.\n\\chapter{B}\n\\item[1.] Three, unlike 1."
    );
}

#[test]
fn tabel_stricat() {
    assert!(citeste("a\tx\tm\t").is_err());
    assert!(citeste("a\t0\tz\t").is_err());
}

#[test]
fn r8_r9_in_scoate() {
    let opt = Optiuni {
        macrouri: citeste(TAB).unwrap(),
        medii_afara: vec!["proof".into()],
        paragraf_dupa_lista: true,
        liste: vec!["earg".into()],
        medii_formula: vec!["displaymath".into()],
        gutenberg: false,
    };
    let t = "\\chapter{Logic}\nAn \\define{argument} has premises.\n\\begin{earg}\n\\item[] $A$\n\\item[] $\\enot B$\n\\end{earg}\nSo we conclude it. Here is a proof:\n\\begin{proof}\n\\have{a}{A}\n\\end{proof}\n\nThe end of the chapter.\n";
    let m = scoate_cu(t, &opt);
    assert_eq!(m.text(), "Logic\n\nAn argument has premises.\n- $A$\n- $\\neg B$\n\nThe end of the chapter.");
    assert_eq!(m.numar.medii_r4, 1);
    assert_eq!(m.numar.paragrafe_r5, 1);
}

#[test]
fn mbox_e_text_si_displaymath_ramane() {
    assert_eq!(d(r"$x = \mbox{if \script{A} holds}$"), r"$x = \mbox{if $\mathscr{A}$ holds}$");
    let opt = Optiuni { medii_formula: vec!["displaymath".into()], ..Default::default() };
    let m = scoate_cu("\\chapter{A}\nSo\n\\begin{displaymath}s = \\left\\{\\begin{array}{ll} 1 & x\\end{array}\\right.\\end{displaymath}\nends.\n", &opt);
    assert_eq!(m.text(), "A\n\nSo \\begin{displaymath}s = \\left\\{\\begin{array}{ll} 1 & x\\end{array}\\right.\\end{displaymath} ends.");
}

/// 25 dec 2026: argumentul opțional (`o1`, pus ca `#0`) și macroul de formulă gol (fără `$$`).
#[test]
fn r8_argument_optional_si_formula_goala() {
    let m = citeste("Tag\to1\tt\t\\tag*{#1}\nGrEq\to1\tm\t#1\nPadTo\to2\tm\t#2\nUnde\to\tt\t[#0]\n").unwrap();
    assert!(m[0].optional && m[0].argumente == 1);
    let mut n = NumarMacro::default();
    assert_eq!(desfa("a \\Tag[eqn]{(1)} b \\Tag{(2)}", &m, &mut n), "a \\tag*{(1)} b \\tag*{(2)}");
    assert_eq!(desfa("vezi \\GrEq[f]{(\\zeta)}.", &m, &mut n), "vezi $(\\zeta)$.");
    assert_eq!(desfa("x \\PadTo{\\text{y}}{}z", &m, &mut n), "x z");
    assert_eq!(desfa("\\Unde[aici] gata", &m, &mut n), "[aici] gata");
    let m = citeste("PageSep\t1\tt\t\n").unwrap();
    assert_eq!(desfa("of only\n\\PageSep{2}\na part\n\nNou.", &m, &mut n), "of only\na part\n\nNou.");
}
