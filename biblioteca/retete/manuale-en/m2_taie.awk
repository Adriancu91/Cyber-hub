# Rețeta manuale-en M2 (Kuphaldt, LIII 2.32), tăieturile dinaintea lui latex_text — reguli scrise 27 dec 2026:
# M2-a: capitolul „Flip-book animations” (cadre de desen) și, de la „Contributors” până la \end{document}, numele
#       ajutoarelor și textul licenței afară;
# M2-b: blocurile citate {\narrower \noindent \baselineskip5pt ... \par} afară (citate din alți autori);
# M2-c: secțiunile \section*{References} (liste de cărți) afară, până la următorul \section / \subsection / \chapter;
# M2-d: rândurile \lstset{...} afară (rămâneau „language=pseudocode”).
/^\\chapter\{Flip-book animations\}/ { s = 1; next }
s == 1 && /^\\chapter\{/ { s = 0 }
/^\\chapter\{Contributors\}/ { s = 2 }
s == 2 && /^\\end\{document\}/ { s = 0 }
r && /^\\(sub)?section|^\\chapter/ { r = 0 }
/^\\section\*\{References\}/ { r = 1; nr++ }
/\{\\narrower \\noindent \\baselineskip5pt/ { q = 1; nq++ }
/^\\lstset\{/ { nl++; taiate++; next }
{ if (!s && !q && !r) print; else taiate++ }
q && /^\\par\}/ { q = 0 }
END { printf "blocuri_citate %d, sectiuni_references %d, lstset %d, randuri_taiate %d\n", nq, nr, nl, taiate > "/dev/stderr" }
