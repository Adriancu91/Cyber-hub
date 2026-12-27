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
