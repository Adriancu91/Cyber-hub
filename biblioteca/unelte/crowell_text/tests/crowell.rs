//! Teste pe fragmente inventate (nimic din carte).
use crowell_text::*;

#[test]
fn eruby_iese_si_se_numara() {
    let (o, n) = fara_eruby("A <% chapter('1', %q{X}) %>B<%= y %> C <% neinchis");
    assert_eq!(o, "A B C ");
    assert_eq!(n, 3);
}

#[test]
fn incl_desfacut_recursiv_si_numarat() {
    let mut cauta = |c: &str| match c {
        "text/a" => Gasire::Text("unu __incl(eg/b) <% fig('x') %>doi".into()),
        "eg/b" => Gasire::Text("[b]".into()),
        "hw/doua" => Gasire::Doua,
        _ => Gasire::Lipsa,
    };
    let (o, n) = desface("S __incl(text/a) M __sincl(hw/doua) __incl(hw/nu) F", &mut cauta, ADANCIME);
    assert_eq!(o, "S unu [b] doi M   F");
    assert_eq!((n.incluse, n.doua, n.lipsa, n.blocuri_eruby), (2, 1, 1, 1));
}

#[test]
fn adancimea_se_opreste() {
    let mut cauta = |_: &str| Gasire::Text("x __incl(a)".into());
    let (_, n) = desface("__incl(a)", &mut cauta, 2);
    assert_eq!(n.incluse, 2);
    assert_eq!(n.prea_adanc, 1);
}

#[test]
fn cuvintele_normalizate() {
    assert_eq!(cuvinte("The Ball's well-known speed, $v=3$ m/s.", true), ["the", "balls", "wellknown", "speed", "m", "s"]);
    // despărțirea din PDF și ligaturile
    assert_eq!(cuvinte("a ma-\nchine \u{FB01}eld", false), ["a", "machine", "field"]);
    // o cratimă urmată de spațiu (fără capăt de rând) nu lipește
    assert_eq!(cuvinte("x - y", false), ["x", "y"]);
}

#[test]
fn acoperirea_si_martorul_invers() {
    let pdf = cuvinte("alfa beta gama delta epsilon zeta eta theta iota", false);
    let set = ngrame(&pdf, 3);
    let p = cuvinte("beta gama delta epsilon", true);
    assert_eq!(acoperire(&p, &set, 3), (2, 2));
    let mut inv = p.clone();
    inv.reverse();
    assert_eq!(acoperire(&inv, &set, 3), (0, 2));
    assert_eq!(acoperire(&cuvinte("beta", true), &set, 3), (0, 0));
}

#[test]
fn tragerea_e_aceeasi_la_fiecare_rulare_fara_dubluri() {
    let a = trage(100, 30, 20261236);
    assert_eq!(a, trage(100, 30, 20261236));
    let mut b = a.clone();
    b.sort();
    b.dedup();
    assert_eq!(b.len(), 30);
    assert!(a.iter().all(|&x| x < 100));
    assert_eq!(trage(5, 30, 1).len(), 5);
}

#[test]
fn m4_ghilimele_conditii_macrouri() {
    let defs = "m4_changequote(`[:',`:]')m4_dnl\nm4_define([:__lm:],1)m4_dnl\nm4_define([:__me:],0)m4_dnl\n\
                m4_define([:__sec:],[:section \\ref{sec:$1}:])m4_dnl\n";
    let mut cauta = |c: &str| if c == "text/x" { Gasire::Text("<% fig('a') %>inclus m4_ifelse(__lm,1,[:da:])".into()) } else { Gasire::Lipsa };
    let t = "A m4_ifelse(__me,1,[:doar me:],[:altfel:]) B m4_ifelse(__lm,1,[:__incl(text/x):]) C [:__me:] __sec(unu) //% ascuns\nD m4_dnl rest\nE";
    let (o, n, k) = carte(t, defs, &mut cauta);
    // C6a: trimiterea rămasă devine semnul
    assert_eq!(o, "A altfel B inclus da C __me section TRIMITERELIPSA \nD E");
    assert_eq!((n.incluse, n.blocuri_eruby, k), (1, 1, 3));
}

#[test]
fn m4_eval_si_lant() {
    assert_eq!(m4::eval("0 || 1"), 1);
    assert_eq!(m4::eval("!(1 && 0)"), 1);
    assert_eq!(m4::eval("2==2 && 0"), 0);
    let mut cauta = |_: &str| Gasire::Lipsa;
    let (o, _, _) = carte("m4_ifelse(m4_eval(0 || 0),1,[:x:],[:y:]) m4_ifelse(a,b,[:1:],c,c,[:2:],[:3:]) m4_ifelse(a,b,[:numai:])", "", &mut cauta);
    assert_eq!(o, "y 2 ");
}

#[test]
fn c4_titlul_exemplului_paragraf_de_sine() {
    let (o, n) = titluri_eg("x\\begin{eg}{Un {titlu} $a$}Prima frază.\\end{eg}");
    assert_eq!(o, "x\\begin{eg}\n\nUn {titlu} $a$\n\nPrima frază.\\end{eg}");
    assert_eq!(n, 1);
}

#[test]
fn c5_ramele_trimiterilor_ies_restul_ramane() {
    let t = "A flute, \\figref{flute}, is closed (figure \\figref{a} and \\figref{b}). See example \\ref{eg:x} on p.~\\pageref{eg:x}. \
             Keep (the left side, \\figref{c}) and (p.~\\pageref{d}) and (a real remark).";
    let (o, n) = rame_trimiteri(t);
    assert_eq!(o, "A flute is closed. See example \\ref{eg:x}. Keep (the left side, \\figref{c}) and and (a real remark).");
    assert_eq!(n, 4);
}

#[test]
fn c6_c7_trimiterile_ramase_si_indicele() {
    let (o, ni, nt) = index_si_trimiteri("as $\\index{x (y)}neutral$ in figure \\figref{a} and \\ref{sec:b}; \\emph{z}");
    assert_eq!(o, "as $neutral$ in figure TRIMITERELIPSA and TRIMITERELIPSA; \\emph{z}");
    assert_eq!((ni, nt), (1, 2));
    let (r, n, w) = fara_paragrafe_cu_semn("Unu doi.\n\nIn figure TRIMITERELIPSA, trei 3.\n\nPatru.");
    assert_eq!(r, "Unu doi.\n\nPatru.");
    assert_eq!((n, w), (1, 4));
}
