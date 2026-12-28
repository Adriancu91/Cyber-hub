// Teste pe rânduri inventate (niciun text din sursă).
use europarl_ro::*;

fn cuv(n: usize) -> String {
    vec!["cuvânt"; n].join(" ")
}

#[test]
fn ep1_virgula() {
    assert_eq!(virgula("şi ţară Ştefan Ţara"), ("și țară Ștefan Țara".into(), 4));
    assert_eq!(virgula("și"), ("și".into(), 0));
}

#[test]
fn ep3_rolul_cu_liniuta() {
    assert_eq!(scoate_rol("în scris. - Am votat pentru."), Some("Am votat pentru."));
    assert_eq!(scoate_rol("în scris. -(SV) Am votat."), Some("(SV) Am votat."));
    assert_eq!(scoate_rol("membră a Comisiei - Doamnă președintă"), Some("Doamnă președintă"));
    assert_eq!(scoate_rol(", în numele Grupului ALDE. - Domnule președinte"), Some("Domnule președinte"));
    assert_eq!(scoate_rol("Președinte în exercițiu al Consiliului. - Vă mulțumesc"), Some("Vă mulțumesc"));
    assert_eq!(scoate_rol("din partea Grupului PSE. – (DE) Domnule"), Some("(DE) Domnule"));
}

#[test]
fn ep3_nu_atinge_frazele() {
    // liniuța lipită de un nume sau de un grup
    assert_eq!(scoate_rol("Raportul dnei Popescu-Ionescu este bun."), None);
    assert_eq!(scoate_rol("în numele Grupului PPE-DE. - Domnule"), None);
    // majusculă care nu e rol
    assert_eq!(scoate_rol("Comisia propune - Domnule președinte"), None);
    assert_eq!(scoate_rol("Raportul anual al băncii - Domnule"), None);
    // fără cuvânt de rol
    assert_eq!(scoate_rol("ceea ce înseamnă - Domnule"), None);
    // după liniuță, literă mică
    assert_eq!(scoate_rol("în scris - și apoi"), None);
    // semn interzis înainte de liniuță
    assert_eq!(scoate_rol("în scris (pe scurt) - Da"), None);
}

#[test]
fn ep3_fara_liniuta() {
    assert_eq!(scoate_rol("în scris. Ca deputat, susțin"), Some("Ca deputat, susțin"));
    assert_eq!(scoate_rol("În scris.. (FR) Susțin"), Some("(FR) Susțin"));
    assert_eq!(scoate_rol("în scris.Susțin"), None);
}

#[test]
fn ep2_eticheta() {
    assert_eq!(scoate_eticheta("(DE) Domnule"), Some("Domnule"));
    assert_eq!(scoate_eticheta("(XX) Domnule"), None);
    assert_eq!(scoate_eticheta("(D) Domnule"), None);
}

#[test]
fn curata_numara() {
    let mut n = Numaratori::default();
    assert_eq!(curata("  \r\n", &mut n), None);
    assert_eq!(curata("(PL) în scris. - Bine.\n", &mut n), Some("Bine.".into()));
    assert_eq!(curata("în scris. - (DE)  \n", &mut n), None);
    assert_eq!((n.ep0_rand_gol, n.ep0_rand_gol_dupa, n.ep2_eticheta_scoasa, n.ep3_rol_scos), (1, 1, 2, 2));
}

#[test]
fn ep4_ep5_ep6_granite() {
    let mut s = Strangere::default();
    let lung = cuv(120);
    for r in [
        "Început fără anunț.\n",
        "Următorul punct pe ordinea de zi este raportul.\n",
        lung.as_str(),
        "\n",
        "Dezbaterea a fost închisă.\n",
        "Strategia pentru Dunăre (dezbatere)\n",
        lung.as_str(),
        "\n",
        "Dezbaterea a fost închisă.\n",
        "Următorul punct pe ordinea de zi este raportul.\n",
        lung.as_str(),
        "\n",
        "Dezbaterea a fost închisă.",
    ] {
        s.rand(r);
    }
    s.sfarsit();
    assert_eq!(s.texte.len(), 4);
    let mut n = s.n.clone();
    let a = alege(&s.texte, &mut n);
    assert_eq!(a.len(), 2);
    assert_eq!((a[0].index, a[1].index), (1, 2));
    assert_eq!((n.ep5_texte_scurte, n.ep6_dubluri, n.texte_raft), (1, 1, 2));
    assert_eq!(a[0].cuvinte, 8 + 120 + 4);
    assert_eq!(n.randuri_intrare, 13);
}

#[test]
fn ep4_titluri() {
    assert!(incepe_text("Strategia pentru Dunăre (dezbatere)"));
    assert!(!incepe_text("a (dezbatere)"));
    assert!(incepe_text("Următorul punct de pe ordinea de zi este"));
    assert!(!incepe_text("Următorul punct este important"));
}

#[test]
fn ep7_resturi_de_lista() {
    let mut n = Numaratori::default();
    assert_eq!(curata("12.\n", &mut n), None);
    assert_eq!(curata("Numirea unui membru (\n", &mut n), Some("Numirea unui membru".into()));
    assert_eq!(curata("2007.", &mut n), None);
    assert_eq!(curata("12 mai.", &mut n), Some("12 mai.".into()));
    assert_eq!((n.ep7_numar_scos, n.ep7_paranteza_scoasa), (2, 1));
}
