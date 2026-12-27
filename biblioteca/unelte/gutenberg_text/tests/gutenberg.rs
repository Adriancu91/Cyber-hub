//! Testele cititorului, pe fragmente inventate de noi (nu din cărți).
use gutenberg_text::*;

const CARTE: &str = "The Project Gutenberg eBook of Ceva\r\n\r\n*** START OF THE PROJECT GUTENBERG EBOOK CEVA ***\r\n\r\nProduced by Cineva and the Online Distributed\r\nProofreading Team\r\n\r\nCONTENTS\r\n\r\n  I. Primul capitol ........ 1\r\n  II. Al doilea .......... 9\r\n  III. Al treilea ........ 17\r\n\r\nA man who thinks _well_ will\r\nfind[1] the way to a well-\r\nmade plan.\r\n\r\n[Illustration: un desen\r\npe doua randuri]\r\n\r\n* * * * *\r\n\r\n[Footnote 1: O nota a autorului.]\r\n\r\n    Un vers aici,\r\n    si altul dincolo.\r\n\r\nThe numbers are given below:\r\n\r\n    A      B      C\r\n    1      2      3\r\n\r\nAs the diagram shows, the knight moves twice.\r\n\r\n*** END OF THE PROJECT GUTENBERG EBOOK CEVA ***\r\nLicenta site-ului.\r\n";

#[test]
fn carte_intreaga() {
    let t = decodeaza(CARTE.as_bytes());
    let (p, n) = carte(&t);
    assert_eq!(p, vec![
        String::from("A man who thinks well will find the way to a well-made plan."),
        String::from("O nota a autorului."),
        String::from("Un vers aici,\nsi altul dincolo."),
    ]);
    assert_eq!(n.g2_voluntari, 1);
    assert_eq!(n.g8_cuprins_index, 1);
    assert_eq!(n.g7_ilustratii, 1);
    assert_eq!(n.g6_despartitoare, 1);
    assert_eq!(n.g7_note, 1);
    assert_eq!(n.g7_semne_nota, 1);
    assert_eq!(n.g4_tabele, 1);
    assert_eq!(n.g12_anunta_desen, 2); // „CONTENTS” (titlul cuprinsului scos) și „given below:”
    assert_eq!(n.g13_trimite_la_desen, 1);
    assert_eq!(n.g3_versuri, 1);
}

#[test]
fn fara_semne_iese() {
    let (p, n) = carte("doar text, fara semnele site-ului\n\nalt paragraf\n");
    assert!(p.is_empty());
    assert_eq!(n.fara_semne, 1);
}

#[test]
fn latin1_si_bom() {
    assert_eq!(decodeaza(&[0xEF, 0xBB, 0xBF, b'a']), "a");
    assert_eq!(decodeaza(&[b'c', 0xE9, b'\r', b'\n']), "c\u{e9}\n");
}

#[test]
fn semne_pagina_si_note() {
    assert_eq!(scoate_semne_pagina("the or-<p 37> ganization grows").0, "the organization grows");
    assert_eq!(scoate_semne_pagina("laws. <p 8>").0, "laws.");
    assert_eq!(scoate_semne_pagina("a <p 9> b").0, "a b");
    assert_eq!(scoate_semne_nota("two. [1] If A").0, "two. If A");
    assert_eq!(scoate_semne_nota("word.[A] next").0, "word. next");
    assert_eq!(scoate_semne_nota("list [a] stays").0, "list [a] stays");
    assert_eq!(nota("[12] A note."), Some(String::from("A note.")));
    assert_eq!(nota("66.] Beyond this."), Some(String::from("Beyond this.")));
    assert_eq!(nota("Plain text."), None);
    assert_eq!(note_margine("text one. [Sidenote: Five\nsteps] Then more.").0, "text one.\n\nFive steps\n\nThen more.");
    assert!(titlu_indice("INDEX."));
    assert!(!titlu_indice("Index of the mind is clear."));
    assert!(scurt_fara_text("Bacon, 22, 25, 33"));
    assert!(scurt_fara_text("38."));
    assert!(scurt_fara_text("By G. Slater"));
    assert!(scurt_fara_text("Habits;\nsee Action."));
    assert!(scurt_fara_text("is the answer to it."));
    assert!(!scurt_fara_text("THE RULE OF SUCCESSION."));
    assert!(!scurt_fara_text("45. Rainbows are not worth writing odes to."));
    assert!(transliterare("although [Greek: logos] is"));
    assert_eq!(paranteze_rupte("end of note.]"), "end of note.");
    assert_eq!(paranteze_rupte("[a] and [b]"), "[a] and [b]");
}

#[test]
fn reguli_mici() {
    assert!(trimite_la_desen("mark it on the Biliteral Diagram"));
    assert!(!trimite_la_desen("the second figure of the syllogism"));
    assert!(anunta("we then have--"));
    assert!(!anunta("It is done."));
    assert!(e_tabel("  A    B\n  1    2\n"));
    assert!(!e_tabel("one line only"));
    assert_eq!(scoate_inclinat("_a_ and ____ blank"), "a and ____ blank");
    let a = amprente("one two three four five six");
    assert_eq!(a.len(), 2);
    assert_eq!(amprente("One, two; THREE four five")[0], amprente("one two three four five")[0]);
}

#[test]
fn g13_strans() {
    use gutenberg_text::trimite_la_desen_strans as t;
    // trimiteri limpezi la un desen: ies
    assert!(t("How this is done is shown in the illustration."));
    assert!(t("The picture shows how it is done, with the aid of a cork."));
    assert!(t("as is shown in this diagram:--"));
    assert!(t("Let us first represent it. This gives us Diagram a."));
    assert!(t("For the details see the illustration."));
    assert!(t("All the cells communicate, as shown in our illustration."));
    // alte sensuri: rămân
    assert!(!t("the drawing of X next time regularly increases"));
    assert!(!t("in 10,000 drawings this ball would be obtained 10 times"));
    assert!(!t("which mankind find in the picture of the world"));
    assert!(!t("It is hoped that the illustrations which have been given make it apparent"));
    assert!(!t("It is, so to speak, the picture on the wall."));
    assert!(!t("The visual picture which each of us forms of this room"));
}

#[test]
fn g16_resturi() {
    // fragmente inventate de noi
    assert!(g16_rest("ILLUSTRATIONS"));
    assert!(g16_rest("LIST OF PLATES."));
    assert!(g16_rest("Origin of Things, Vol. II. p. 435."));
    assert!(g16_rest("Lectures, Leipzig, 1890, II. 12. Eng. Transl. London, 1891, II. p. 31."));
    assert!(!g16_rest("The proof is given on p. 12 of the second volume."));
    assert!(!g16_rest("DEAREST FATHER:"));
    assert!(!g16_rest("Illustrations are rare in this little book."));
    let carte = "x\n\n*** START OF THE PROJECT GUTENBERG EBOOK X ***\n\nILLUSTRATIONS\n\nA plain sentence of text stays here.\n\nOrigin of Things, Vol. II. p. 435.\n\n*** END OF THE PROJECT GUTENBERG EBOOK X ***\n";
    let (p0, n0) = carte_cu2(carte, false, false);
    let (p1, n1) = carte_cu2(carte, false, true);
    assert_eq!(n0.g16_resturi, 0);
    assert_eq!(n1.g16_resturi, 2);
    assert_eq!(p1, vec![String::from("A plain sentence of text stays here.")]);
    assert!(p0.len() >= 2);
}

#[test]
fn g17_marcaj_reclame_liste() {
    // inventat de noi
    assert_eq!(g17_marcaj("The +nominative case+ is used. +88.+ Then 2+2 and a + b."), (String::from("The nominative case is used. 88. Then 2+2 and a + b."), 2));
    assert_eq!(g17_marcaj("~Un titlu.~ By ION POP."), (String::from("Un titlu. By ION POP."), 1));
    assert_eq!(g17_marcaj("about ~ 5 or ~5 miles"), (String::from("about ~ 5 or ~5 miles"), 0));
    assert!(g17_lista("1 Primul nume\n2 Al doilea\n3 Al treilea\n4 Al patrulea\n5 Al cincilea\n6 Al saselea"));
    assert!(!g17_lista("10. A long sentence that wraps over the line and goes\non with more words here and there and so\non, until 11. Another one ends."));
    let ps: Vec<String> = ["A real paragraph of text that says something useful about the world.", "UN TITLU DE CARTE", "By ION POPESCU.", "Crown 8vo. cloth, Price 3s. 6d.", "\"A charming book.\"--Times.", "~Alt titlu~ By VASILE ION.", "Back to the real text, which stays."].iter().map(|s| String::from(*s)).collect();
    let (o, k) = g17_reclame(ps);
    assert_eq!(k, 5);
    assert_eq!(o.len(), 2);
    // fără --g17, ieșirea e aceeași ca înainte
    let t = decodeaza(CARTE.as_bytes());
    assert_eq!(carte_cu3(&t, false, false, false), carte(&t));
}

#[test]
fn g17_catalog_si_voluntari() {
    // inventat de noi: catalogul editurii în a doua jumătate taie tot până la capăt
    let mut ps: Vec<String> = (0..6).map(|i| alloc_text(i)).collect();
    for s in ["~Un titlu~ By ION POP.", "Crown 8vo, cloth, 3s. 6d.", "~Alt titlu~ By VASILE ION.", "O descriere lungă a cărții care nu are niciun semn de reclamă în ea și merge mai departe cu vorbe.", "~Al treilea~ By ANA POP."] { ps.push(String::from(s)); }
    let (o, k) = g17_reclame(ps);
    assert_eq!((o.len(), k), (6, 5));
    assert!(g17_voluntar("Transcribed from the 1846 edition by Cineva."));
    assert!(g17_voluntar("Scrie la cineva@exemplu.ro pentru greseli."));
    assert!(!g17_voluntar("The sign @ is used in old accounts, at 3s. each."));
}

fn alloc_text(i: usize) -> String { format!("Paragraful {} al cărții, cu text adevărat despre plante și animale.", i) }

#[test]
fn g17_pagini_trimiteri_franceza() {
    // inventat de noi
    assert_eq!(g17_pagini("on the rocks. {280}During the night"), (String::from("on the rocks. During the night"), 1));
    assert_eq!(g17_pagini("the set {a, b} and {12 x}"), (String::from("the set {a, b} and {12 x}"), 0));
    assert!(g17_trimitere("(Plate XVII.)"));
    assert!(g17_trimitere("PLATE 3."));
    assert!(g17_trimitere("Simia rara, male; F. Cuv., Hist. Nat., pl. 70."));
    assert!(g17_trimitere("[79]Buletinul 513, Ministerul Agriculturii."));
    assert!(!g17_trimitere("[12] This note was written by the author himself."));
    assert!(!g17_trimitere("The plate is broken."));
    assert!(g17_franceza("Je croy quil me doibt ce que il est et le roy de la terre et ses gens sont la bas ou il va."));
    assert!(!g17_franceza("The sailor came back to the harbour with his friends, and they sang all the night long by the fire."));
}
