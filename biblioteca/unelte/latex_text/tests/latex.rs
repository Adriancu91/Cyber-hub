// Teste pe fragmente LaTeX scrise de noi (inventate), câte unul pe regulă.
use latex_text::*;

const MODUL: &str = r"\input common_preamble.latex % antetul comun
\begin{titlepage} Titlu \copyright{} 2020 \end{titlepage}
\tableofcontents
\chapter{Introduction}
\section{Recommendations}
A resistor limits \textbf{current} in a circuit.  % comentariu
Ohm's law is $V = IR$, and power is
$$P = I^2 R$$
\vskip 10pt
\noindent ``Quoted'' words -- and a dash --- here, 50\% done.

\begin{itemize}
\item First idea
\item[b)] Second idea
\end{itemize}

$$\includegraphics[width=4in]{image_0001.eps}$$

\begin{tabular}{|c|c|} a & b \\ \end{tabular}

This paragraph is unfinished ???.
\chapter{Historical References}
A long quotation from another author.
\chapter{Questions}
What happens if the resistor value doubles?
";

#[test]
fn comentariile_ies_si_nu_rup_paragraful() {
    assert_eq!(fara_comentarii("ab % x\n  cd"), "ab cd");
    assert_eq!(fara_comentarii("50\\% ok"), "50\\% ok");
    assert_eq!(fara_comentarii("a\\\\% x\nb"), "a\\\\b");
}

#[test]
fn modulul_intreg() {
    let m = scoate(MODUL);
    let titluri: Vec<&str> = m.capitole.iter().map(|c| c.titlu.as_str()).collect();
    assert_eq!(titluri, ["Introduction", "Questions"]); // R1: Historical References afară; antetul afară
    assert_eq!(m.numar.capitole_r1, 1);
    assert_eq!(m.numar.intrari_r0, 1); // R0
    assert_eq!(m.numar.paragrafe_r3, 1); // R3
    assert_eq!(m.numar.medii_r4, 3); // R4: titlepage, desenul, tabelul
    assert_eq!(m.numar.formule, 2); // R4: formulele rămân
    let t = m.text();
    assert!(t.contains("A resistor limits current in a circuit. Ohm's law is $V = IR$, and power is $$P = I^2 R$$"), "{t}");
    assert!(t.contains("“Quoted” words – and a dash — here, 50% done."), "{t}");
    assert!(t.contains("- First idea\n- b) Second idea"), "{t}");
    assert!(!t.contains("10pt") && !t.contains("image_0001") && !t.contains("???") && !t.contains("quotation"), "{t}");
    assert!(!t.contains('\\') || t.contains("$$"), "{t}");
    assert!(t.contains("Recommendations\n\nA resistor"), "{t}");
}

#[test]
fn fara_capitole_e_un_singur_capitol() {
    let m = scoate("Plain \\emph{text} only.\n\nSecond one.");
    assert_eq!(m.capitole.len(), 1);
    assert_eq!(m.capitole[0].paragrafe, ["Plain text only.", "Second one."]);
}

#[test]
fn medii_imbricate_ies_intregi() {
    let m = scoate("\\chapter{A}\nBefore.\n\\begin{figure}x\\begin{figure}y\\end{figure}z\\end{figure}\nAfter words.");
    assert_eq!(m.capitole[0].paragrafe, ["Before.", "After words."]);
    assert_eq!(m.numar.medii_r4, 1);
}

#[test]
fn r2_scoate_sabloanele() {
    let sablon = "This section lists the outcomes of the module.";
    let mut v: Vec<Modul> = (0..6)
        .map(|i| scoate(&format!("\\chapter{{A}}\n{sablon}\n\nOwn text number {i} here.")))
        .collect();
    let scoase = aplica_r2(&mut v, 5);
    assert_eq!(scoase, 6);
    for (i, m) in v.iter().enumerate() {
        assert_eq!(m.capitole[0].paragrafe, [format!("Own text number {i} here.")]);
    }
    let mut putine: Vec<Modul> = (0..4).map(|_| scoate(&format!("\\chapter{{A}}\n{sablon}"))).collect();
    assert_eq!(aplica_r2(&mut putine, 5), 0); // sub prag rămâne
}

#[test]
fn json_scapat() {
    assert_eq!(json_sir("a\"b\\c\nd\u{1}"), "\"a\\\"b\\\\c\\nd\\u0001\"");
}

#[test]
fn cuvintele() {
    assert_eq!(numara_cuvinte("a 12 b-c $x$ ..."), 3);
}

#[test]
fn notele_de_subsol_trec_dupa_paragraf() {
    let m = scoate("\\chapter{A}\nRadians are natural\\footnote{Because of the circle.} units .\n\nNext.");
    assert_eq!(m.capitole[0].paragrafe, ["Radians are natural units.", "Because of the circle.", "Next."]);
}

#[test]
fn r5_paragraful_spre_desen_scos() {
    let m = scoate("\\chapter{A}\nThe schematic below shows the circuit:\n$$\\includegraphics{x.eps}$$\nAfter it.\n\nA list:\n\n- one");
    assert_eq!(m.capitole[0].paragrafe, ["After it.", "A list:", "- one"]);
    assert_eq!(m.numar.paragrafe_r5, 1);
}

#[test]
fn argumentul_optional_al_comenzilor_necunoscute_iese() {
    let m = scoate("\\chapter{A}\n\\framebox[\\width] { Challenges } \\par\nText here.");
    assert_eq!(m.capitole[0].paragrafe, ["Challenges", "Text here."]);
}

#[test]
fn r1b_sectiunile_sablon_si_r6_listele_goale() {
    let m = scoate("\\chapter{A}\n\\section{Recommendations for instructors}\nOutcome list.\n\\section{Real part}\nKept text.\n\n\\begin{itemize}\n\\item V1 =\n\\item V2 =\n\\end{itemize}\n\n\\section{???}\nPlaceholder words.");
    assert_eq!(m.capitole[0].paragrafe, ["Real part", "Kept text."]);
    assert_eq!(m.numar.sectiuni_r1, 2);
    assert_eq!(m.numar.paragrafe_r6, 1);
}

#[test]
fn lista_ramane_in_paragraful_ei() {
    let m = scoate("\\chapter{A}\nAsk yourself:\n\\begin{itemize}\n\\item Why?\n\\item How?\n\\end{itemize}\n\nNext.");
    assert_eq!(m.capitole[0].paragrafe, ["Ask yourself:\n- Why?\n- How?", "Next."]);
}

#[test]
fn r4b_codul_din_texttt_ramane_neschimbat() {
    let m = scoate("\\chapter{Tutorial}\nA rule is as follows: \\texttt{iptables -A INPUT --icmp-type echo\\_request -j DROP} and \\verb|a--b| here.\n");
    let t = m.text();
    assert!(t.contains("iptables -A INPUT --icmp-type echo_request -j DROP"), "{}", t);
    assert!(t.contains("a--b"), "{}", t);
}

#[test]
fn r7_sablonul_de_concepte_iese() {
    let m = scoate("\\chapter{Tutorial}\nImportant concepts related to current mirrors include Ohm's Law, diodes, and transistors.\n\nA current mirror copies a current from one branch of a circuit to another one nearby.\n");
    assert!(!m.text().contains("Important concepts"));
    assert!(m.text().contains("A current mirror copies"));
    assert_eq!(m.numar.paragrafe_r7, 1);
    assert!(!sablon_concepte("Important concepts are explained below."));
}

/// R10 (25 dec 2026): cartea transcrisă de voluntari — doar textul dintre semne, fără rândurile de pagină, fără
/// paragrafele cu greacă și fără notele voluntarilor; `\\[ … \\]` păstrată ca `$$ … $$`; notele trec prin aceleași reguli.
#[test]
fn r10_gutenberg() {
    let t = "% *** START OF comentariu, nu conteaza\n\\begin{verbatim}\nAntetul site-ului\n*** START OF THIS BOOK ***\n\\end{verbatim}\n\\chapter[SCURT]{}\nPrimul paragraf al autorului\\footnote{O nota cu formula \\begin{eqnarray}a&=&b\\end{eqnarray} aici.}.\n\\PGx---File: 001.png---\nTot primul.\n\nCuvantul \\textgreek{logos} e grec.\n\nFormula mare: \\[ x = y, \\] si \\\\[2pt] rand.\n\nThe original text was corrected by Distributed Proofreaders.\n\n*** END OF THIS BOOK ***\nLicenta site-ului.\n";
    let opt = Optiuni { gutenberg: true, medii_formula: vec!["eqnarray".into()], ..Default::default() };
    let m = scoate_cu(t, &opt);
    assert_eq!(m.capitole[0].titlu, "SCURT");
    assert_eq!(m.text(), "SCURT\n\nPrimul paragraf al autorului. Tot primul.\n\nO nota cu formula \\begin{eqnarray}a&=&b\\end{eqnarray} aici.\n\nFormula mare: $$ x = y, $$ si rand.");
    assert_eq!(m.numar.pagini_r10, 1);
    assert_eq!(m.numar.greaca_r10, 1);
    assert_eq!(m.numar.voluntari_r10, 1);
    // fără R10, nota voluntarilor rămâne (regula e doar pentru cărțile transcrise)
    let m2 = scoate_cu("Corrected by Distributed Proofreaders, then printed.", &Optiuni::default());
    assert_eq!(m2.numar.voluntari_r10, 0);
}

#[test]
fn r1_cuprinsul_iese() {
    let m = scoate("\\chapter[CONTENTS.]{}\nCap I \\dotfill 3\n\\chapter{Real}\nText.\n");
    assert_eq!(m.text(), "Real\n\nText.");
    assert_eq!(m.numar.capitole_r1, 1);
}

/// 25 dec 2026: fișierele cu capete de rând CR LF își păstrează paragrafele.
#[test]
fn capetele_de_rand_crlf() {
    let m = scoate("Primul paragraf\r\naici.\r\n\r\nAl doilea.\r\n");
    assert_eq!(m.capitole[0].paragrafe, vec!["Primul paragraf aici.".to_string(), "Al doilea.".to_string()]);
}

/// 25 dec 2026: literele legate și accentele scrise cu comenzi.
#[test]
fn accentele_si_literele_legate() {
    let m = scoate("Cyclop\\ae dia, ph\\ae nomena, citt\\`{a}, caf\\'e, na\\\"{\\i}ve.");
    assert_eq!(m.capitole[0].paragrafe, vec!["Cyclopædia, phænomena, città, café, naïve.".to_string()]);
}

/// R10 (25 dec 2026): condițiile proprii ale cărții (`\\newif\\ifPaper \\Papertrue`) își aleg ramura.
#[test]
fn r10_conditiile_cartii() {
    let t = "\\newif\\ifPaper\n\\Papertrue\n\\newif\\ifScurt\n*** START OF X ***\n\\chapter{A}\nUnu \\ifPaper hartie\\else ecran\\fi{} doi \\ifScurt scurt\\fi trei \\ifnum1=1 \\ifPaper p\\fi\\fi.\n*** END OF X ***\n";
    let opt = Optiuni { gutenberg: true, ..Default::default() };
    let m = scoate_cu(t, &opt);
    assert_eq!(m.capitole[0].paragrafe, vec!["Unu hartie doi trei 1=1 p.".to_string()]);
    assert_eq!(m.numar.conditii_r10, 3);
}

/// R4d și titlurile cu argumente opționale (25 dec 2026).
#[test]
fn r4d_desenul_din_paragraf_si_sectiunea_cu_optionale() {
    let opt = Optiuni { gutenberg: true, ..Default::default() };
    let m = scoate_cu("\\chapter{A}\n\\section[Scurt][Antet]{Titlul lung}\nPrimul rand\n\\begin{figure}\\includegraphics{x}\\end{figure}\ncontinua aici.\n\nAltul:\n\n\\begin{figure}\\includegraphics{y}\\end{figure}\n\nUltimul.\n", &opt);
    assert_eq!(m.capitole[0].paragrafe, vec!["Titlul lung".to_string(), "Primul rand continua aici.".to_string(), "Ultimul.".to_string()]);
    assert_eq!(m.numar.plutitoare_r4d, 1);
    assert_eq!(m.numar.paragrafe_r5, 1);
    let m = scoate_cu("Scriem asa:\n\n$$ \\vbox{\\begin{tabular}{cc} p & r \\end{tabular}} $$\n\nIar $$x=1$$ ramane.\n", &opt);
    assert_eq!(m.capitole[0].paragrafe, vec!["Iar $$x=1$$ ramane.".to_string()]);
    assert_eq!(m.numar.tabele_r4e, 1);
    let m = scoate_cu("Place the pawns as in the annexed diagram.\n\nThe Biliteral Diagram shows it.\n\nA diagram of mine is fine.\n", &opt);
    assert_eq!(m.capitole[0].paragrafe, vec!["A diagram of mine is fine.".to_string()]);
    assert_eq!(m.numar.desen_r10, 2);
}
