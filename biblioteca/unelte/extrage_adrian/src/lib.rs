//! `extrage_adrian`: din exportul conversațiilor contului lui Adrian scoate **doar mesajele scrise de el** (raftul
//! `adrian`), comanda C-218 (A) din `COMENZI.md` (Adrian, 29 dec 2026, 13:20). Rețeta, cu regulile scrise înainte de
//! orice rulare: `biblioteca/retete/text-adrian-chat/RETETA.md`. Rulează **doar pe TUF**, lângă export; în hub ajung
//! doar numerele (`numaratori.json`).
//!
//! Ce face, pe scurt (fiecare regulă are un cod, numărat în `numaratori.json`):
//! - **R1 (doar omul):** se iau doar mesajele cu vorbitorul „om” și, din ele, doar bucățile de text scrise (blocurile de
//!   tip „text”); mesajele asistentului, rezultatele uneltelor și atașările nu intră niciodată. Textele asistentului se
//!   citesc doar ca să prindem ce a lipit Adrian din ele (`D_COPIAT`), nu se scriu nicăieri.
//! - **R4 (alegerea conversațiilor):** implicit doar conversațiile despre Kronos / Cyber Universe / Cyber-GPU / bibliotecă
//!   ([`CHEI_PROIECT`]); cele cu un cuvânt din [`CHEI_AFARA_TITLU`] în titlu rămân afară.
//! - **R3 (date private, afară):** `P_CHEIE`, `P_RETEA`, `P_DATE`, `P_BANI`, `P_SERIE`, `P_NUME`; apoi subiectele care
//!   rămân afară până spune Adrian altfel: `S_FAMILIE`, `S_FIRMA`, `S_BANI`.
//! - **R2 (bucăți lipite, DEOPARTE — nu aruncate):** `D_COD`, `D_JURNAL`, `D_LUNG`, `D_COPIAT`.
//! - **R2 (afară):** `SCURT` (sub 8 cuvinte), `LIMBA` (nu e română), `DUBLURA`.
//! - **R5 (nimic rescris):** textul iese octet cu octet cum e în export; se taie doar albul de la capete.
//!
//! - **0.5.0 (rețeta v0.5 §8e; Adrian 30 dec 06:11, nota centrului 06:11):** alegerea „toate conversațiile” (comutator,
//!   [`Optiuni::toate`]); `S_SANATATE` (mesajele despre sănătate) **DEOPARTE**, numărat; sita vocii „scrisă corect”
//!   ([`sita_voce`], cu lista de cuvinte românești [`Lexicon`], făcută pe TUF din rafturile „gata”): mesajele dictate care trec
//!   merg într-o ieșire separată, cu eticheta „dictat de Adrian, transcris de o mașină”; celelalte rămân `D_VOCE`.
//!
//! - **0.6.0 (rețeta v0.6 §9; nota centrului 30 dec 08:31, exportul Claude):** forma „listă” confirmată pe structura
//!   urcată de Laborator; la om se numără tipul fiecărei bucăți (`om:<tip>`, ca la „arbore”); o bucată de text a omului
//!   însemnată ascunsă (`hidden_in_chat` = adevărat) **nu se ia** (`om:text (ascuns)`); motivul nou **`D_SISTEM`**
//!   (DEOPARTE): textul are un semn pus de sistem, nu tastat de om ([`SEMNE_SISTEM`]).
//!
//! - **0.7.0 (rețeta v0.8 §10; notele centrului 30 dec 11:31, 11:59, 12:00):** motivul nou **`D_FORMAT`** (DEOPARTE):
//!   mesajul are semne de formatare de mașină ([`SEMNE_FORMAT`], [`semne_format`]) — un raport al altei sesiuni lipit de
//!   Adrian; se judecă **după** toate celelalte reguli și înainte de `DUBLURA`, deci doar scoate mesaje care altfel s-ar fi
//!   luat. A treia formă de export, **canalele** ([`citeste_canale`], `channels/messages.json`, Î86 = a, regula CC4).
//!
//! Primul motiv găsit câștigă, în ordinea de mai sus (datele private întâi: un mesaj cu date private nu ajunge nici
//! DEOPARTE).
#![no_std]
extern crate alloc;
use alloc::collections::{BTreeMap, BTreeSet};
use alloc::string::String;
use alloc::vec::Vec;
use pachet_kronos::json::Json;

pub const VERSIUNE: &str = "extrage_adrian 0.7.0";
/// R2 `SCURT`: sub atâtea cuvinte.
pub const MIN_CUVINTE: usize = 8;
/// R2 `D_LUNG`: un paragraf (bucată între două linii goale) cu peste atâtea cuvinte.
pub const MAX_CUVINTE_BUCATA: usize = 400;
/// R2 `D_JURNAL`: un rând de cel puțin atâtea caractere …
pub const RAND_LUNG: usize = 100;
/// … în care literele sunt sub atâtea procente din caracterele care nu sunt spații.
pub const LITERE_LA_SUTA: usize = 70;
/// R2 `D_JURNAL`: de la atâtea rânduri care încep cu o oră sau o dată.
pub const RANDURI_CU_ORA: usize = 3;
/// R2 `D_COD`: de la atâtea rânduri care arată a cod.
pub const RANDURI_COD: usize = 2;
/// R2 `D_COPIAT`: peste atâtea procente din șindrilele de 8 cuvinte ale mesajului se găsesc într-un mesaj al
/// asistentului scris ÎNAINTEA lui.
pub const PRAG_COPIAT: usize = 20;
/// R3 `P_CHEIE`: un „cuvânt” de cel puțin atâtea caractere din litere, cifre și `_-+/=`, cu litere și cu cifre.
pub const CHEIE_LUNGIME: usize = 24;
/// R2 `LIMBA`: cuvintele de pe [`CUVINTE_RO`] trebuie să fie cel puțin atâtea procente din cuvinte …
pub const RO_LA_SUTA: usize = 15;
/// … și de cel puțin [`RO_FATA_DE_EN`] ori mai multe decât cele de pe [`CUVINTE_EN`].
pub const RO_FATA_DE_EN: usize = 2;
/// Validarea: o conversație din atâtea merge întreagă la validare (V1, după amprenta id-ului ei).
pub const LA_ZECE: u64 = 10;
/// V4: de la atâtea conversații cu mesaje luate, validarea are cel puțin una.
pub const MIN_PENTRU_VALIDARE: usize = 10;
/// V3: peste atâtea procente din șindrile găsite în validare → mesajul trece și el la validare.
pub const PRAG_APROPIAT: usize = 20;

/// R4: cuvintele-cheie ale proiectelor alese (căutate în textul „pliat”: litere mici, fără diacritice; la început de
/// cuvânt).
pub const CHEI_PROIECT: [&str; 11] = [
    "kronos", "cyber universe", "cyber-universe", "cyberuniverse", "cyber gpu", "cyber-gpu", "cybergpu", "cyberspace",
    "cyber hub", "cyber-hub", "biblioteca",
];
/// R4: o conversație e aleasă după cuvinte dacă cel puțin atâtea mesaje ale omului au un cuvânt din [`CHEI_PROIECT`].
pub const MIN_MESAJE_CU_CHEIE: usize = 2;
/// R4: un cuvânt de aici în titlu → conversația rămâne afară (firma, familia, banii, celelalte proiecte).
pub const CHEI_AFARA_TITLU: [&str; 22] = [
    "suita", "office", "erp", "suran", "company control", "firma", "firmei", "factur", "contabil", "angajat", "client",
    "famil", "sotie", "sotia", "copil", "bani", "salari", "credit", "impozit", "taxe", "medic", "sanatate",
];

/// R3 `S_FAMILIE`: cuvinte despre familie (la început de cuvânt, pliat).
pub const CHEI_FAMILIE: [&str; 16] = [
    "sotia", "sotie", "sotul", "nevasta", "copilul", "copiii", "copiilor", "fiul", "fiica", "mama ", "mamei", "tata ",
    "tatal", "fratele", "sora mea", "familia",
];
/// R3 `S_FIRMA`: firma și celelalte proiecte.
pub const CHEI_FIRMA: [&str; 12] = [
    "firma", "firmei", "suran", "erp", "company control", "suita", "office studio", "factur", "contabil", "angajat",
    "clientul", "clientii",
];
/// R3 `S_BANI`: banii (cuvinte, fără sume; sumele sunt `P_BANI`).
pub const CHEI_BANI: [&str; 9] = ["bani", "salari", "datori", "credit", "imprumut", "impozit", "cont bancar", "card", "chiria"];
/// 0.5.0, R3 `S_SANATATE` (DEOPARTE, nu aruncat): cuvinte despre sănătate, căutate pliat, **la început de cuvânt**
/// (rețeta v0.5 §8e: boli, medicamente, analize, medic, diagnostic …). Scrise înainte de rulare.
pub const CHEI_SANATATE: [&str; 53] = [
    "boala", "bolnav", "medic", "pastil", "diagnost", "tratament", "spital", "doctor", "farmaci", "simptom", "durere",
    "dureri", "ma doare", "analizele", "analize de", "sange", "glicemi", "colesterol", "diabet", "cancer", "tumor",
    "chirurg", "infarct", "depresi", "anxiet", "psiholog", "psihiatr", "terapi", "vaccin", "covid", "raceal", "sanatat",
    "alergi", "dentist", "stomatolog", "cardiolog", "neurolog", "oftalmolog", "pediatr", "antibiotic", "paracetamol",
    "ibuprofen", "aspirin", "insulin", "migren", "ameteal", "fractur", "tensiunea arteriala", "tensiune arteriala",
    "ecografi", "radiografi", "reumat", "artrit",
];
/// 0.5.0, R3 `S_SANATATE`: cuvinte care se caută **întregi** (pliat; ca prefix ar prinde altceva: „boli” → „bolid”).
pub const CUVINTE_SANATATE: [&str; 8] = ["boli", "bolii", "bolile", "bolilor", "analize", "febra", "gripa", "gripei"];

/// R3 `P_CHEIE`: cuvinte care spun că urmează o parolă sau o cheie (pliat, la început de cuvânt).
pub const CHEI_PAROLA: [&str; 9] =
    ["parola", "parole", "password", "passwd", "api key", "apikey", "cheia api", "access token", "tokenul de acces"];
/// R3 `P_BANI`: monedele (după sau înaintea unui număr, cel mult un cuvânt între ele).
pub const MONEDE: [&str; 12] = ["lei", "leu", "ron", "euro", "eur", "€", "$", "usd", "dolari", "dolar", "bani", "mii"];
/// R3 `P_SERIE`: cuvinte după care, în cel mult 3 cuvinte, vine un cuvânt cu cifre.
pub const CHEI_SERIE: [&str; 6] = ["seria", "serie", "cnp", "buletin", "pasaport", "numarul de inmatriculare"];
/// R3 `P_NUME`: cuvinte după care un singur cuvânt cu literă mare e, foarte probabil, numele unui om.
pub const MARCATORI_NUME: [&str; 32] = [
    "domnul", "doamna", "domnului", "doamnei", "dl", "dna", "d-l", "d-na", "prietenul", "prietena", "prietenului",
    "colegul", "colega", "colegului", "fratele", "fratelui", "sora", "mama", "tata", "sotia", "sotul", "fiul", "fiica",
    "vecinul", "vecina", "seful", "sefa", "lui", "cheama", "numeste", "zice", "spunea",
];
/// R3 `P_NUME`: cuvinte cu literă mare care nu sunt nume de oameni (proiecte, unelte, locuri, firme de programe), pliate.
/// Lista e scrisă înainte de rulare; Adrian o poate lărgi cu `--cuvinte-lasate`.
pub const CUNOSCUTE: [&str; 64] = [
    "kronos", "cyber", "universe", "gpu", "os", "hub", "cyberspace", "biblioteca", "laboratorul", "laborator", "tuf",
    "centrul", "dispecerul", "navigator", "navigatorul", "examene", "telecomanda", "echipa", "claude", "opus", "sonnet",
    "haiku", "fable", "windows", "linux", "ubuntu", "github", "git", "rust", "python", "kingston", "nvidia", "amd",
    "intel", "radeon", "geforce", "cuda", "vulkan", "bios", "uefi", "qemu", "wikipedia", "wikisource", "wikimedia",
    "romania", "romana", "romaneste", "bucuresti", "europa", "europei", "uniunea", "europeana", "internet", "chat",
    "chatul", "chatgpt", "openai", "anthropic", "hugging", "face", "workstation", "release", "plan", "planul",
];

/// R2 `LIMBA`: cuvinte românești foarte dese (pliate), scrise de noi.
pub const CUVINTE_RO: [&str; 72] = [
    "si", "sa", "ca", "nu", "de", "la", "cu", "pe", "ce", "un", "o", "este", "e", "sunt", "mai", "din", "pentru", "dar",
    "sau", "care", "se", "am", "ai", "ar", "fi", "tot", "toate", "doar", "acum", "asta", "acesta", "aceasta", "cum",
    "daca", "vreau", "poti", "poate", "trebuie", "fac", "facem", "face", "faci", "ma", "mi", "te", "ne", "va", "lui",
    "ei", "el", "ea", "eu", "noi", "voi", "ii", "le", "cand", "unde", "deci", "apoi", "iar", "foarte", "bine", "da",
    "nici", "mult", "putin", "dupa", "inainte", "pana", "fara", "zi",
];
/// R2 `LIMBA`: cuvinte englezești foarte dese.
pub const CUVINTE_EN: [&str; 30] = [
    "the", "and", "is", "of", "to", "you", "that", "it", "with", "for", "this", "are", "what", "how", "was", "be", "have",
    "not", "can", "will", "your", "from", "they", "we", "an", "or", "if", "my", "do", "would",
];

// ------------------------------------------------------------------------------------------------ forma exportului

/// Numele câmpurilor exportului. Valorile implicite sunt **presupuse** (forma obișnuită a fișierului `conversations.json`
/// din exportul unui cont); Laboratorul le confirmă de pe TUF (doar numele câmpurilor) și, dacă diferă, scrie un fișier
/// `--forma` cu rânduri `cheie=valoare` — programul nu se schimbă.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Forma {
    /// Cheia listei de conversații în obiectul de sus; gol = fișierul e chiar lista.
    pub conversatii: String,
    pub id_conv: String,
    pub titlu: String,
    pub data_conv: String,
    pub mesaje: String,
    pub vorbitor: String,
    /// Valoarea vorbitorului pentru om.
    pub om: String,
    /// Valoarea vorbitorului pentru asistent (doar pentru `D_COPIAT`).
    pub asistent: String,
    pub data_mesaj: String,
    /// Textul mesajului, când nu are listă de bucăți.
    pub text: String,
    /// Lista de bucăți a mesajului.
    pub continut: String,
    pub tip: String,
    pub tip_text: String,
    /// Câmpul textului într-o bucată de tip text.
    pub text_bucata: String,
    /// Câmpurile atașărilor (doar numărate).
    pub atasari: Vec<String>,
    /// 0.6.0: câmpul care arată că o bucată nu se vede în conversație (pusă de sistem); o bucată de text a omului cu el
    /// adevărat nu se ia.
    pub ascuns: String,
}

impl Default for Forma {
    fn default() -> Self {
        Forma {
            conversatii: String::new(),
            id_conv: String::from("uuid"),
            titlu: String::from("name"),
            data_conv: String::from("created_at"),
            mesaje: String::from("chat_messages"),
            vorbitor: String::from("sender"),
            om: String::from("human"),
            asistent: String::from("assistant"),
            data_mesaj: String::from("created_at"),
            text: String::from("text"),
            continut: String::from("content"),
            tip: String::from("type"),
            tip_text: String::from("text"),
            text_bucata: String::from("text"),
            atasari: alloc::vec![String::from("attachments"), String::from("files")],
            ascuns: String::from("hidden_in_chat"),
        }
    }
}

/// Rândurile `cheie=valoare` (`#` = comentariu); `atasari` ia o listă despărțită prin virgule.
pub fn citeste_forma(t: &str, f: &mut Forma) -> Result<(), String> {
    for r in t.lines() {
        let r = r.trim();
        if r.is_empty() || r.starts_with('#') {
            continue;
        }
        let (k, v) = r.split_once('=').ok_or_else(|| alloc::format!("forma: rând fără „=”: {}", r))?;
        let v = String::from(v.trim());
        match k.trim() {
            "conversatii" => f.conversatii = v,
            "id_conv" => f.id_conv = v,
            "titlu" => f.titlu = v,
            "data_conv" => f.data_conv = v,
            "mesaje" => f.mesaje = v,
            "vorbitor" => f.vorbitor = v,
            "om" => f.om = v,
            "asistent" => f.asistent = v,
            "data_mesaj" => f.data_mesaj = v,
            "text" => f.text = v,
            "continut" => f.continut = v,
            "tip" => f.tip = v,
            "tip_text" => f.tip_text = v,
            "text_bucata" => f.text_bucata = v,
            "ascuns" => f.ascuns = v,
            "atasari" => f.atasari = v.split(',').map(|x| String::from(x.trim())).filter(|x| !x.is_empty()).collect(),
            x => return Err(alloc::format!("forma: cheie necunoscută: {}", x)),
        }
    }
    Ok(())
}

/// Un mesaj al omului, așa cum e în export.
#[derive(Debug, Clone, Default)]
pub struct MesajOm {
    /// Bucățile de text, lipite cu o linie goală între ele (de obicei e una singură).
    pub text: String,
    pub data: String,
    /// Câte bucăți de alt tip (unelte, imagini, documente) s-au lăsat.
    pub bucati_lasate: usize,
    pub atasari: usize,
    /// Câte bucăți de text au fost (pentru numărători).
    pub bucati_text: usize,
    /// 0.2.0, forma „arbore”: mesajul are o transcriere de voce (dictat, transcris de o mașină) → `D_VOCE` (DEOPARTE).
    pub voce: bool,
}

#[derive(Debug, Clone, Default)]
pub struct Conversatie {
    pub id: String,
    pub titlu: String,
    pub data: String,
    /// Mesajele omului, în ordinea din export.
    pub oameni: Vec<MesajOm>,
    /// (poziția în conversație, data, textul) pentru mesajele asistentului — doar pentru `D_COPIAT`.
    pub asistent: Vec<(usize, String, String)>,
    /// Poziția fiecărui mesaj al omului în conversație.
    pub poz_oameni: Vec<usize>,
    pub alti_vorbitori: usize,
}

/// Ce s-a văzut în export, pentru `numaratori.json` (doar numere și nume de câmpuri).
#[derive(Debug, Clone, Default)]
pub struct Vazut {
    pub conversatii: usize,
    pub mesaje: usize,
    pub mesaje_om: usize,
    pub mesaje_asistent: usize,
    pub mesaje_alt_vorbitor: usize,
    pub atasari: usize,
    /// Tipurile bucăților (numele tipului, câte), în ordine alfabetică.
    pub tipuri: Vec<(String, usize)>,
    /// 0.3.0, forma „arbore”: nodurile fără listă de copii în export, ai căror copii s-au găsit după câmpul părintelui.
    pub copii_din_parinte: usize,
    /// 0.3.0: conversațiile cu un id deja văzut (în același fișier sau în altul); se iau o singură dată.
    pub conversatii_repetate: usize,
    /// 0.3.0: câte fișiere de export s-au citit.
    pub fisiere: usize,
}

/// 0.3.0: adaugă ce s-a văzut într-un fișier de export la ce s-a văzut în celelalte (exportul poate fi împărțit în
/// mai multe fișiere, de ex. `conversations-000.json`, `conversations-001.json`). Numerele din `Vazut` rămân „ce era în
/// fișiere” (adunate întregi); o conversație cu un id deja văzut (în același fișier sau în altul) **nu** se ia a doua oară
/// și se numără în `conversatii_repetate`.
pub fn uneste(conv: &mut Vec<Conversatie>, vz: &mut Vazut, conv_nou: Vec<Conversatie>, vz_nou: Vazut, ids: &mut BTreeSet<String>) {
    vz.fisiere += 1;
    vz.conversatii += vz_nou.conversatii;
    vz.mesaje += vz_nou.mesaje;
    vz.mesaje_om += vz_nou.mesaje_om;
    vz.mesaje_asistent += vz_nou.mesaje_asistent;
    vz.mesaje_alt_vorbitor += vz_nou.mesaje_alt_vorbitor;
    vz.atasari += vz_nou.atasari;
    vz.copii_din_parinte += vz_nou.copii_din_parinte;
    vz.conversatii_repetate += vz_nou.conversatii_repetate;
    for (k, n) in vz_nou.tipuri {
        match vz.tipuri.binary_search_by(|(x, _)| x.as_str().cmp(k.as_str())) {
            Ok(i) => vz.tipuri[i].1 += n,
            Err(i) => vz.tipuri.insert(i, (k, n)),
        }
    }
    for c in conv_nou {
        if ids.insert(c.id.clone()) {
            conv.push(c);
        } else {
            vz.conversatii_repetate += 1;
        }
    }
}

fn sir<'a>(j: &'a Json, k: &str) -> &'a str {
    match j.cheie(k) {
        Some(Json::Text(s)) => s.as_str(),
        _ => "",
    }
}

fn adauga_tip(v: &mut Vec<(String, usize)>, t: &str) {
    match v.binary_search_by(|(x, _)| x.as_str().cmp(t)) {
        Ok(i) => v[i].1 += 1,
        Err(i) => v.insert(i, (String::from(t), 1)),
    }
}

fn text_bucati(m: &Json, f: &Forma, vz: &mut Vazut, e_om: bool) -> (String, usize, usize) {
    // (textul, bucăți de text, bucăți lăsate)
    if let Some(Json::Lista(b)) = m.cheie(&f.continut) {
        let mut t = String::new();
        let (mut n_text, mut n_alt) = (0usize, 0usize);
        for x in b {
            let tip = sir(x, &f.tip);
            let tip_n = if tip.is_empty() { "(fără tip)" } else { tip };
            adauga_tip(&mut vz.tipuri, tip_n);
            // 0.6.0: tipul bucății la om, separat (`om:<tip>`); o bucată de text ascunsă (pusă de sistem) nu se ia.
            let ascunsa = e_om && tip == f.tip_text && matches!(x.cheie(&f.ascuns), Some(Json::Bool(true)));
            if e_om {
                adauga_tip(&mut vz.tipuri, &alloc::format!("om:{}", tip_n));
                if ascunsa {
                    adauga_tip(&mut vz.tipuri, "om:text (ascuns)");
                }
            }
            if tip == f.tip_text && !ascunsa {
                let s = sir(x, &f.text_bucata);
                if !s.trim().is_empty() {
                    if !t.is_empty() {
                        t.push_str("\n\n");
                    }
                    t.push_str(s);
                    n_text += 1;
                }
            } else {
                n_alt += 1;
            }
        }
        return (t, n_text, n_alt);
    }
    let s = sir(m, &f.text);
    (String::from(s), if s.trim().is_empty() { 0 } else { 1 }, 0)
}

/// Citește exportul (deja desfăcut de [`pachet_kronos::json::citeste`]).
pub fn citeste_export(j: &Json, f: &Forma) -> Result<(Vec<Conversatie>, Vazut), String> {
    let lista = if f.conversatii.is_empty() { Some(j) } else { j.cheie(&f.conversatii) };
    let lista = match lista {
        Some(Json::Lista(v)) => v,
        _ => return Err(String::from("exportul nu are lista de conversații în locul scris în forma")),
    };
    let mut vz = Vazut::default();
    let mut o = Vec::with_capacity(lista.len());
    for c in lista {
        if !matches!(c, Json::Obiect(_)) {
            return Err(String::from("o conversație nu e obiect JSON"));
        }
        vz.conversatii += 1;
        let mut cv = Conversatie {
            id: String::from(sir(c, &f.id_conv)),
            titlu: String::from(sir(c, &f.titlu)),
            data: String::from(sir(c, &f.data_conv)),
            ..Default::default()
        };
        if cv.id.is_empty() {
            cv.id = alloc::format!("fara-id-{}", vz.conversatii);
        }
        let mesaje = match c.cheie(&f.mesaje) {
            Some(Json::Lista(v)) => v.as_slice(),
            Some(_) => return Err(String::from("câmpul mesajelor nu e listă")),
            None => &[],
        };
        for (poz, m) in mesaje.iter().enumerate() {
            vz.mesaje += 1;
            let vorb = sir(m, &f.vorbitor);
            let mut atas = 0usize;
            for a in &f.atasari {
                if let Some(Json::Lista(v)) = m.cheie(a) {
                    atas += v.len();
                }
            }
            vz.atasari += atas;
            if vorb == f.om {
                vz.mesaje_om += 1;
                let (t, n_text, n_alt) = text_bucati(m, f, &mut vz, true);
                cv.oameni.push(MesajOm {
                    text: t,
                    data: String::from(sir(m, &f.data_mesaj)),
                    bucati_lasate: n_alt,
                    atasari: atas,
                    bucati_text: n_text,
                    voce: false,
                });
                cv.poz_oameni.push(poz);
            } else if vorb == f.asistent {
                vz.mesaje_asistent += 1;
                let (t, _, _) = text_bucati(m, f, &mut vz, false);
                cv.asistent.push((poz, String::from(sir(m, &f.data_mesaj)), t));
            } else {
                vz.mesaje_alt_vorbitor += 1;
                cv.alti_vorbitori += 1;
            }
        }
        o.push(cv);
    }
    Ok((o, vz))
}

// ------------------------------------------------------------------------------------------------ canalele (0.7.0)

/// 0.7.0: ce s-a văzut la canale (rețeta v0.8 §10c, regula CC4), pentru `numaratori.json`; doar numere.
#[derive(Debug, Clone, Default)]
pub struct VazutCanale {
    pub canale: usize,
    pub fire: usize,
    pub conturi_owner: usize,
    pub mesaje: usize,
    /// mesajele cu autor un cont (oricare)
    pub cu_cont: usize,
    /// mesajele cu autor un agent (și fără cont)
    pub cu_agent: usize,
    pub fara_autor: usize,
    /// prompturile rutinelor citite (pentru `C_RUTINA`)
    pub rutine: usize,
    /// mesajele contului care nu se iau, pe motiv: [`MOTIVE_CANALE`]
    pub excluse: Vec<(&'static str, usize)>,
    /// cuvintele tuturor mesajelor contului owner cu text (ca la N3: despărțite de spații)
    pub cuvinte_owner: usize,
}

/// 0.7.0 (CC4): de ce un mesaj al unui cont **nu** ajunge la om (în ordinea aceasta; primul câștigă):
/// `C_ALT_CONT` (contul nu e cel cu rolul `owner`), `C_AGENT` (are și agent, rutină sau „trimis de la o rutină”),
/// `C_NOTICE` (anunț de sistem), `C_ATASARI` (are atașări: textul poate vorbi despre ele, iar ele nu se iau),
/// `C_FARA_TEXT` (fără text), `C_RUTINA` (textul, fără albul de la capete, e identic cu promptul unei rutine).
pub const MOTIVE_CANALE: [&str; 6] = ["C_ALT_CONT", "C_AGENT", "C_NOTICE", "C_ATASARI", "C_FARA_TEXT", "C_RUTINA"];

fn lista_sus<'a>(j: &'a Json) -> &'a [Json] {
    match j {
        Json::Lista(v) => v.as_slice(),
        Json::Obiect(p) => {
            for (_, v) in p {
                if let Json::Lista(l) = v {
                    return l.as_slice();
                }
            }
            &[]
        }
        _ => &[],
    }
}

fn plin(j: &Json, k: &str) -> bool {
    match j.cheie(k) {
        None | Some(Json::Nul) => false,
        Some(Json::Text(s)) => !s.is_empty(),
        Some(Json::Lista(v)) => !v.is_empty(),
        Some(_) => true,
    }
}

/// 0.7.0: citește canalele (`channels/messages.json`, `channels.json`, `memberships.json`, iar `routines.json` dacă e dat),
/// după regula CC4 (rețeta v0.8 §10c). O „conversație” = un **fir** (`thread_root_message_id`), cu titlul = numele canalului
/// (pentru alegerea §3). La om: doar mesajele contului cu rolul `owner`, fără agent / rutină, fără `notice`, fără atașări,
/// cu text, neidentice cu promptul unei rutine. La asistent (doar pentru `D_COPIAT`): mesajele cu autor agent și text.
/// Mesajele din fir se pun în ordinea datei (`created_at`), apoi a locului din fișier.
pub fn citeste_canale(mesaje: &Json, canale: &Json, membri: &Json, rutine: Option<&Json>) -> Result<(Vec<Conversatie>, Vazut, VazutCanale), String> {
    let lm = lista_sus(mesaje);
    if lm.is_empty() && !matches!(mesaje, Json::Lista(_) | Json::Obiect(_)) {
        return Err(String::from("canalele: fișierul mesajelor nu are lista"));
    }
    let mut vc = VazutCanale::default();
    let mut nume_canal: BTreeMap<String, String> = BTreeMap::new();
    for c in lista_sus(canale) {
        vc.canale += 1;
        let nume = c.cheie("content").map(|x| String::from(sir(x, "name"))).unwrap_or_default();
        nume_canal.insert(String::from(sir(c, "channel_id")), nume);
    }
    let mut owner: BTreeSet<String> = BTreeSet::new();
    for m in lista_sus(membri) {
        if sir(m, "role") == "owner" && !sir(m, "account_uuid").is_empty() {
            owner.insert(String::from(sir(m, "account_uuid")));
        }
    }
    vc.conturi_owner = owner.len();
    let mut prompturi: BTreeSet<String> = BTreeSet::new();
    if let Some(r) = rutine {
        for x in lista_sus(r) {
            vc.rutine += 1;
            let p = sir(x, "prompt").trim();
            if !p.is_empty() {
                prompturi.insert(sha_hex(p.as_bytes()));
            }
        }
    }
    let mut exc: BTreeMap<&'static str, usize> = MOTIVE_CANALE.iter().map(|k| (*k, 0usize)).collect();
    let mut vz = Vazut::default();
    // firul → (canalul, mesajele: (data, locul, 0 = asistent / 1 = om, textul))
    let mut fire: BTreeMap<String, (String, Vec<(String, usize, u8, String)>)> = BTreeMap::new();
    for (loc, m) in lm.iter().enumerate() {
        vc.mesaje += 1;
        vz.mesaje += 1;
        if let Some(Json::Lista(a)) = m.cheie("attachments") {
            vz.atasari += a.len();
        }
        let fir = {
            let f = sir(m, "thread_root_message_id");
            if f.is_empty() { String::from(sir(m, "message_id")) } else { String::from(f) }
        };
        let e = fire.entry(fir).or_insert_with(|| (String::from(sir(m, "channel_id")), Vec::new()));
        let data = String::from(sir(m, "created_at"));
        let text = String::from(sir(m, "text"));
        let cont = plin(m, "author_account_uuid");
        let agent = plin(m, "author_agent_id") || plin(m, "author_routine_id") || plin(m, "relayed_from_routine_id");
        if cont {
            vc.cu_cont += 1;
            let motiv = if !owner.contains(sir(m, "author_account_uuid")) {
                Some("C_ALT_CONT")
            } else if agent {
                Some("C_AGENT")
            } else if plin(m, "notice") {
                Some("C_NOTICE")
            } else if plin(m, "attachments") {
                Some("C_ATASARI")
            } else if text.trim().is_empty() {
                Some("C_FARA_TEXT")
            } else if prompturi.contains(&sha_hex(text.trim().as_bytes())) {
                Some("C_RUTINA")
            } else {
                None
            };
            if owner.contains(sir(m, "author_account_uuid")) && !text.trim().is_empty() {
                vc.cuvinte_owner += text.split_whitespace().count();
            }
            match motiv {
                Some(x) => {
                    *exc.get_mut(x).unwrap() += 1;
                    vz.mesaje_alt_vorbitor += 1;
                }
                None => {
                    vz.mesaje_om += 1;
                    adauga_tip(&mut vz.tipuri, "om:text");
                    e.1.push((data, loc, 1, text));
                }
            }
        } else if agent {
            vc.cu_agent += 1;
            vz.mesaje_asistent += 1;
            if !text.trim().is_empty() {
                e.1.push((data, loc, 0, text));
            }
        } else {
            vc.fara_autor += 1;
            vz.mesaje_alt_vorbitor += 1;
        }
    }
    let mut o = Vec::with_capacity(fire.len());
    for (fir, (canal, mut v)) in fire {
        vc.fire += 1;
        vz.conversatii += 1;
        v.sort();
        let mut cv = Conversatie {
            id: fir,
            titlu: nume_canal.get(&canal).cloned().unwrap_or_default(),
            data: v.first().map(|x| x.0.clone()).unwrap_or_default(),
            ..Default::default()
        };
        for (poz, (d, _, fel, t)) in v.into_iter().enumerate() {
            if fel == 1 {
                cv.oameni.push(MesajOm { text: t, data: d, bucati_lasate: 0, atasari: 0, bucati_text: 1, voce: false });
                cv.poz_oameni.push(poz);
            } else {
                cv.asistent.push((poz, d, t));
            }
        }
        o.push(cv);
    }
    vc.excluse = MOTIVE_CANALE.iter().map(|k| (*k, exc[k])).collect();
    Ok((o, vz, vc))
}

// ------------------------------------------------------------------------------------------------ forma „arbore” (0.2.0)

/// A doua formă de export (0.2.0; nota centrului la C-218 din 30 dec 2026, 00:43 — exportul celui de-al doilea cont al lui
/// Adrian): fiecare conversație are un **arbore de mesaje** (un obiect „noduri”: id → nod cu mesaj, părinte și copii),
/// autorul are un **rol**, textul e într-o listă de **părți**. Numele câmpurilor sunt **PRESUPUSE**; Laboratorul le confirmă
/// cu `--structura --fel arbore` (doar nume de câmpuri), iar dacă diferă se scrie `--forma` cu rânduri `cheie=valoare`.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct FormaArbore {
    /// Cheia listei de conversații în obiectul de sus; gol = fișierul e chiar lista.
    pub conversatii: String,
    /// Id-ul conversației; dacă lipsește, se încearcă `id_conv_2`.
    pub id_conv: String,
    pub id_conv_2: String,
    pub titlu: String,
    pub data_conv: String,
    /// Obiectul cu nodurile (id → nod).
    pub noduri: String,
    pub mesaj: String,
    pub parinte: String,
    pub copii: String,
    pub autor: String,
    pub rol: String,
    pub om: String,
    pub asistent: String,
    pub data_mesaj: String,
    pub continut: String,
    pub tip: String,
    /// Tipurile de conținut din care se ia text (celelalte: `FARA_TEXT` la om).
    pub tipuri_text: Vec<String>,
    pub parti: String,
    /// Tipul unei părți-obiect care e transcriere de voce (câmpul ei de text: `text_parte`).
    pub tip_voce: String,
    pub text_parte: String,
    pub metadate: String,
    /// Câmpul din metadate care spune că mesajul nu se vede în conversație (pus de program) → nu se ia.
    pub ascuns: String,
    /// Câmpurile atașărilor din metadate (doar numărate).
    pub atasari: Vec<String>,
}

impl Default for FormaArbore {
    fn default() -> Self {
        let s = String::from;
        FormaArbore {
            conversatii: String::new(),
            id_conv: s("conversation_id"),
            id_conv_2: s("id"),
            titlu: s("title"),
            data_conv: s("create_time"),
            noduri: s("mapping"),
            mesaj: s("message"),
            parinte: s("parent"),
            copii: s("children"),
            autor: s("author"),
            rol: s("role"),
            om: s("user"),
            asistent: s("assistant"),
            data_mesaj: s("create_time"),
            continut: s("content"),
            tip: s("content_type"),
            tipuri_text: alloc::vec![s("text"), s("multimodal_text")],
            parti: s("parts"),
            tip_voce: s("audio_transcription"),
            text_parte: s("text"),
            metadate: s("metadata"),
            ascuns: s("is_visually_hidden_from_conversation"),
            atasari: alloc::vec![s("attachments")],
        }
    }
}

/// Rândurile `cheie=valoare` pentru forma „arbore” (`tipuri_text` și `atasari` iau liste despărțite prin virgule).
pub fn citeste_forma_arbore(t: &str, f: &mut FormaArbore) -> Result<(), String> {
    let lista = |v: &str| -> Vec<String> { v.split(',').map(|x| String::from(x.trim())).filter(|x| !x.is_empty()).collect() };
    for r in t.lines() {
        let r = r.trim();
        if r.is_empty() || r.starts_with('#') {
            continue;
        }
        let (k, v) = r.split_once('=').ok_or_else(|| alloc::format!("forma: rând fără „=”: {}", r))?;
        let v = v.trim();
        let c = match k.trim() {
            "conversatii" => &mut f.conversatii,
            "id_conv" => &mut f.id_conv,
            "id_conv_2" => &mut f.id_conv_2,
            "titlu" => &mut f.titlu,
            "data_conv" => &mut f.data_conv,
            "noduri" => &mut f.noduri,
            "mesaj" => &mut f.mesaj,
            "parinte" => &mut f.parinte,
            "copii" => &mut f.copii,
            "autor" => &mut f.autor,
            "rol" => &mut f.rol,
            "om" => &mut f.om,
            "asistent" => &mut f.asistent,
            "data_mesaj" => &mut f.data_mesaj,
            "continut" => &mut f.continut,
            "tip" => &mut f.tip,
            "parti" => &mut f.parti,
            "tip_voce" => &mut f.tip_voce,
            "text_parte" => &mut f.text_parte,
            "metadate" => &mut f.metadate,
            "ascuns" => &mut f.ascuns,
            "tipuri_text" => {
                f.tipuri_text = lista(v);
                continue;
            }
            "atasari" => {
                f.atasari = lista(v);
                continue;
            }
            x => return Err(alloc::format!("forma: cheie necunoscută: {}", x)),
        };
        *c = String::from(v);
    }
    Ok(())
}

/// O dată ca text care se poate sorta: numerele (secunde de la 1970) cu lățime fixă; textul rămâne cum e; altfel gol.
pub fn data_sortabila(j: Option<&Json>) -> String {
    match j {
        Some(Json::Real(x)) if *x >= 0.0 => alloc::format!("{:017.6}", x),
        Some(Json::Int(x)) if *x >= 0 => alloc::format!("{:017.6}", *x as f64),
        Some(Json::Text(s)) => s.clone(),
        _ => String::new(),
    }
}

/// Ordinea nodurilor: din fiecare rădăcină (nod fără părinte cunoscut), în adâncime, copiii în ordinea din export; fiecare
/// nod **o singură dată** (și cele de pe ramurile părăsite sau rescrise); nodurile neatinse (arbore stricat) la sfârșit,
/// în ordinea din export. 0.3.0: un nod **fără listă de copii** în export își primește copiii după câmpul părintelui
/// (nodurile care îl numesc părinte, în ordinea din export); al doilea număr întors = câte noduri au fost așa.
fn ordinea_nodurilor(noduri: &[(String, Json)], f: &FormaArbore) -> (Vec<usize>, usize) {
    let mut idx: BTreeMap<&str, usize> = BTreeMap::new();
    for (i, (k, _)) in noduri.iter().enumerate() {
        idx.entry(k.as_str()).or_insert(i);
    }
    let parinte = |n: &Json| -> Option<usize> {
        match n.cheie(&f.parinte) {
            Some(Json::Text(p)) => idx.get(p.as_str()).copied(),
            _ => None,
        }
    };
    // copiii găsiți după părinte (pentru nodurile fără listă proprie)
    let mut din_parinte: Vec<Vec<usize>> = alloc::vec![Vec::new(); noduri.len()];
    for (i, (_, n)) in noduri.iter().enumerate() {
        if let Some(p) = parinte(n) {
            din_parinte[p].push(i);
        }
    }
    let mut fara_lista = 0usize;
    let copii: Vec<Vec<usize>> = noduri
        .iter()
        .enumerate()
        .map(|(i, (_, n))| match n.cheie(&f.copii) {
            Some(Json::Lista(c)) => c
                .iter()
                .filter_map(|y| match y {
                    Json::Text(id) => idx.get(id.as_str()).copied(),
                    _ => None,
                })
                .collect(),
            _ => {
                fara_lista += 1;
                din_parinte[i].clone()
            }
        })
        .collect();
    let mut vazut = alloc::vec![false; noduri.len()];
    let mut o = Vec::with_capacity(noduri.len());
    for (i, (_, n)) in noduri.iter().enumerate() {
        if parinte(n).is_some() || vazut[i] {
            continue;
        }
        let mut stiva = alloc::vec![i];
        while let Some(x) = stiva.pop() {
            if vazut[x] {
                continue;
            }
            vazut[x] = true;
            o.push(x);
            for &y in copii[x].iter().rev() {
                if !vazut[y] {
                    stiva.push(y);
                }
            }
        }
    }
    for (i, v) in vazut.iter().enumerate() {
        if !v {
            o.push(i);
        }
    }
    (o, fara_lista)
}

/// Textul unui mesaj în forma „arbore”: (textul, bucăți de text, bucăți lăsate, are voce). Părțile-text (șiruri) se lipesc cu
/// o linie goală între ele; părțile-obiect se numără după tip (`parte:<tip>`), iar transcrierile de voce se iau ca text, dar
/// mesajul e însemnat `voce` (merge DEOPARTE: `D_VOCE`).
fn text_arbore(m: &Json, f: &FormaArbore, vz: &mut Vazut) -> (String, usize, usize, bool) {
    let c = match m.cheie(&f.continut) {
        Some(c) => c,
        None => {
            adauga_tip(&mut vz.tipuri, "(fără conținut)");
            return (String::new(), 0, 0, false);
        }
    };
    let tip = sir(c, &f.tip);
    adauga_tip(&mut vz.tipuri, if tip.is_empty() { "(fără tip)" } else { tip });
    let ascuns = matches!(m.cheie(&f.metadate).and_then(|x| x.cheie(&f.ascuns)), Some(Json::Bool(true)));
    if ascuns {
        adauga_tip(&mut vz.tipuri, "(ascuns)");
    }
    let mut t = String::new();
    let (mut n_text, mut n_alt, mut voce) = (0usize, 0usize, false);
    let parti = match c.cheie(&f.parti) {
        Some(Json::Lista(p)) => p.as_slice(),
        _ => &[],
    };
    let ia_text = !ascuns && f.tipuri_text.iter().any(|x| x == tip);
    for p in parti {
        let (s, e_voce) = match p {
            Json::Text(s) => (s.as_str(), false),
            Json::Obiect(_) => {
                let tp = sir(p, &f.tip);
                adauga_tip(&mut vz.tipuri, &alloc::format!("parte:{}", if tp.is_empty() { "(fără tip)" } else { tp }));
                if tp == f.tip_voce {
                    let tv = sir(p, &f.text_parte);
                    // 0.4.0 (rețeta v0.4, M-89 P5): câmpul lipsă (alt nume de câmp? → oprire) se numără altfel decât
                    // câmpul de față, dar gol (o transcriere goală: nu e nimic de luat). În 0.3.0 amândouă erau „(fără text)”.
                    if !matches!(p.cheie(&f.text_parte), Some(Json::Text(_))) {
                        adauga_tip(&mut vz.tipuri, &alloc::format!("parte:{} (fără câmp)", tp));
                    } else if tv.trim().is_empty() {
                        adauga_tip(&mut vz.tipuri, &alloc::format!("parte:{} (gol)", tp));
                    }
                    (tv, true)
                } else {
                    n_alt += 1;
                    continue;
                }
            }
            _ => {
                n_alt += 1;
                continue;
            }
        };
        if !ia_text || s.trim().is_empty() {
            if !s.trim().is_empty() {
                n_alt += 1;
            }
            continue;
        }
        if !t.is_empty() {
            t.push_str("\n\n");
        }
        t.push_str(s);
        n_text += 1;
        voce |= e_voce;
    }
    (t, n_text, n_alt, voce)
}

/// Citește un export în forma „arbore” (0.2.0) în aceleași [`Conversatie`] ca forma obișnuită; regulile de după sunt aceleași.
pub fn citeste_export_arbore(j: &Json, f: &FormaArbore) -> Result<(Vec<Conversatie>, Vazut), String> {
    let lista = if f.conversatii.is_empty() { Some(j) } else { j.cheie(&f.conversatii) };
    let lista = match lista {
        Some(Json::Lista(v)) => v,
        _ => return Err(String::from("exportul nu are lista de conversații în locul scris în forma")),
    };
    let mut vz = Vazut::default();
    let mut o = Vec::with_capacity(lista.len());
    for c in lista {
        if !matches!(c, Json::Obiect(_)) {
            return Err(String::from("o conversație nu e obiect JSON"));
        }
        vz.conversatii += 1;
        let mut id = String::from(sir(c, &f.id_conv));
        if id.is_empty() {
            id = String::from(sir(c, &f.id_conv_2));
        }
        if id.is_empty() {
            id = alloc::format!("fara-id-{}", vz.conversatii);
        }
        let mut cv = Conversatie {
            id,
            titlu: String::from(sir(c, &f.titlu)),
            data: data_sortabila(c.cheie(&f.data_conv)),
            ..Default::default()
        };
        let noduri: &[(String, Json)] = match c.cheie(&f.noduri) {
            Some(Json::Obiect(v)) => v.as_slice(),
            Some(_) => return Err(String::from("câmpul nodurilor nu e obiect")),
            None => &[],
        };
        let mut poz = 0usize;
        let (ordinea, fara_lista) = ordinea_nodurilor(noduri, f);
        vz.copii_din_parinte += fara_lista;
        for i in ordinea {
            let m = match noduri[i].1.cheie(&f.mesaj) {
                Some(m @ Json::Obiect(_)) => m,
                _ => continue, // nod fără mesaj (rădăcina): nu e mesaj
            };
            vz.mesaje += 1;
            let rol = m.cheie(&f.autor).map(|a| sir(a, &f.rol)).unwrap_or("");
            let mut atas = 0usize;
            if let Some(md) = m.cheie(&f.metadate) {
                for a in &f.atasari {
                    if let Some(Json::Lista(v)) = md.cheie(a) {
                        atas += v.len();
                    }
                }
            }
            vz.atasari += atas;
            let data = data_sortabila(m.cheie(&f.data_mesaj));
            if rol == f.om {
                vz.mesaje_om += 1;
                // 0.3.0: tipul conținutului la om, separat (`om:<tip>`), ca să se vadă dacă omul are tipuri neașteptate
                let tip_om = m.cheie(&f.continut).map(|c| sir(c, &f.tip)).unwrap_or("");
                adauga_tip(&mut vz.tipuri, &alloc::format!("om:{}", if tip_om.is_empty() { "(fără tip)" } else { tip_om }));
                let (t, n_text, n_alt, voce) = text_arbore(m, f, &mut vz);
                cv.oameni.push(MesajOm { text: t, data, bucati_lasate: n_alt, atasari: atas, bucati_text: n_text, voce });
                cv.poz_oameni.push(poz);
            } else if rol == f.asistent {
                vz.mesaje_asistent += 1;
                let (t, _, _, _) = text_arbore(m, f, &mut vz);
                cv.asistent.push((poz, data, t));
            } else {
                vz.mesaje_alt_vorbitor += 1;
                cv.alti_vorbitori += 1;
            }
            poz += 1;
        }
        o.push(cv);
    }
    Ok((o, vz))
}

// ------------------------------------------------------------------------------------------------ cuvintele

/// „Pliat”: litere mici, fără diacriticele românești (ă â → a, î → i, ș ş → s, ț ţ → t). Doar pentru căutare.
pub fn pliat(t: &str) -> String {
    let mut s = String::with_capacity(t.len());
    for c in t.chars() {
        for l in c.to_lowercase() {
            s.push(match l {
                'ă' | 'â' => 'a',
                'î' => 'i',
                'ș' | 'ş' => 's',
                'ț' | 'ţ' => 't',
                x => x,
            });
        }
    }
    s
}

fn fara_punctuatie(w: &str) -> &str {
    w.trim_matches(|c: char| !c.is_alphanumeric())
}

pub fn cuvinte(t: &str) -> usize {
    t.split_whitespace().count()
}

/// `cheie` apare în `p` (deja pliat) la început de cuvânt (înainte nu e literă sau cifră).
pub fn are_cheie(p: &str, cheie: &str) -> bool {
    let mut de = 0;
    while let Some(i) = p[de..].find(cheie) {
        let k = de + i;
        let inainte = p[..k].chars().next_back();
        if inainte.map(|c| !c.is_alphanumeric()).unwrap_or(true) {
            return true;
        }
        de = k + cheie.len();
        if de >= p.len() {
            break;
        }
    }
    false
}

pub fn are_vreo_cheie(p: &str, chei: &[&str]) -> bool {
    chei.iter().any(|c| are_cheie(p, c))
}

// ------------------------------------------------------------------------------------------------ R4: alegerea

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Alegere {
    /// Titlul are un cuvânt din [`CHEI_PROIECT`].
    Titlu,
    /// Cel puțin [`MIN_MESAJE_CU_CHEIE`] mesaje ale omului au un cuvânt din [`CHEI_PROIECT`].
    Cuvinte,
    /// Titlul are un cuvânt din [`CHEI_AFARA_TITLU`].
    AfaraTitlu,
    /// Nu e despre proiectele alese.
    Nealeasa,
    /// 0.5.0: alegerea „toate conversațiile” ([`Optiuni::toate`]): nu e despre proiecte, dar e luată (fără `AFARA_TITLU`).
    Toate,
}

impl Alegere {
    pub fn nume(self) -> &'static str {
        match self {
            Alegere::Titlu => "ALEASA_TITLU",
            Alegere::Cuvinte => "ALEASA_CUVINTE",
            Alegere::AfaraTitlu => "AFARA_TITLU",
            Alegere::Nealeasa => "NEALEASA",
            Alegere::Toate => "ALEASA_TOATE",
        }
    }
    pub fn aleasa(self) -> bool {
        matches!(self, Alegere::Titlu | Alegere::Cuvinte | Alegere::Toate)
    }
}

/// Alegerea implicită („doar proiectele”).
pub fn alege(c: &Conversatie) -> Alegere {
    alege_cu(c, false)
}

/// 0.5.0: `toate` = alegerea „toate conversațiile” (Adrian, 30 dec 06:11, pentru exportul ChatGPT): `AFARA_TITLU` rămâne,
/// conversațiile despre proiecte își păstrează numele (`ALEASA_TITLU`, `ALEASA_CUVINTE`), restul devin `ALEASA_TOATE`.
pub fn alege_cu(c: &Conversatie, toate: bool) -> Alegere {
    let t = pliat(&c.titlu);
    if are_vreo_cheie(&t, &CHEI_AFARA_TITLU) {
        return Alegere::AfaraTitlu;
    }
    if are_vreo_cheie(&t, &CHEI_PROIECT) {
        return Alegere::Titlu;
    }
    let n = c.oameni.iter().filter(|m| are_vreo_cheie(&pliat(&m.text), &CHEI_PROIECT)).count();
    if n >= MIN_MESAJE_CU_CHEIE {
        Alegere::Cuvinte
    } else if toate {
        Alegere::Toate
    } else {
        Alegere::Nealeasa
    }
}

// ------------------------------------------------------------------------------------------------ R3: date private

/// `P_CHEIE`: un cuvânt care pare cheie sau token (lung, cu litere și cifre), un bloc de cheie (`-----BEGIN`), ori un
/// cuvânt din [`CHEI_PAROLA`].
pub fn are_cheie_secreta(t: &str) -> bool {
    if t.contains("-----BEGIN") {
        return true;
    }
    for w in t.split_whitespace() {
        let w = w.trim_matches(|c: char| matches!(c, '"' | '\'' | '`' | '(' | ')' | ',' | '.' | ';' | ':' | '„' | '”'));
        if w.chars().count() >= CHEIE_LUNGIME
            && w.chars().all(|c| c.is_ascii_alphanumeric() || matches!(c, '_' | '-' | '+' | '/' | '='))
            && w.chars().any(|c| c.is_ascii_digit())
            && w.chars().any(|c| c.is_ascii_alphabetic())
        {
            return true;
        }
    }
    are_vreo_cheie(&pliat(t), &CHEI_PAROLA)
}

/// 0.4.0 (rețeta v0.4 §8d): felul (tiparul) în care un mesaj a căzut la `P_CHEIE` — doar pentru numărători (`P_CHEIE_fel`
/// în `numaratori.json`, cu câte au și semne de bucată lipită, [`Judecat::semn_lipit`]), **nu schimbă judecata**. Ordinea: `BEGIN` (bloc de cheie); `TOKEN` (un cuvânt lung care nu e nici doar
/// cifre hexazecimale, nici o cale); `PAROLA` (un cuvânt din [`CHEI_PAROLA`]); altfel toate cuvintele lungi sunt `DOAR_HEX`
/// (doar 0–9 a–f: sume SHA, commit-uri — dar și unele chei), `DOAR_CALE` (au `/`, fiecare bucată dintre `/` sub
/// [`CHEIE_LUNGIME`] caractere și fără `+` `=`: căi de fișiere) sau `HEX_SI_CALE` (din amândouă). `None` dacă nu e `P_CHEIE`.
pub fn fel_cheie(t: &str) -> Option<&'static str> {
    if t.contains("-----BEGIN") {
        return Some("BEGIN");
    }
    let (mut hex, mut cale, mut token) = (false, false, false);
    for w in t.split_whitespace() {
        let w = w.trim_matches(|c: char| matches!(c, '"' | '\'' | '`' | '(' | ')' | ',' | '.' | ';' | ':' | '„' | '”'));
        if w.chars().count() >= CHEIE_LUNGIME
            && w.chars().all(|c| c.is_ascii_alphanumeric() || matches!(c, '_' | '-' | '+' | '/' | '='))
            && w.chars().any(|c| c.is_ascii_digit())
            && w.chars().any(|c| c.is_ascii_alphabetic())
        {
            if w.chars().all(|c| c.is_ascii_hexdigit()) {
                hex = true;
            } else if w.contains('/')
                && !w.contains('+')
                && !w.contains('=')
                && w.split('/').all(|b| b.chars().count() < CHEIE_LUNGIME)
            {
                cale = true;
            } else {
                token = true;
            }
        }
    }
    if token {
        return Some("TOKEN");
    }
    if are_vreo_cheie(&pliat(t), &CHEI_PAROLA) {
        return Some("PAROLA");
    }
    match (hex, cale) {
        (true, true) => Some("HEX_SI_CALE"),
        (true, false) => Some("DOAR_HEX"),
        (false, true) => Some("DOAR_CALE"),
        _ => None,
    }
}

/// Felurile din [`fel_cheie`], în ordinea din `numaratori.json`.
pub const FELURI_CHEIE: [&str; 6] = ["BEGIN", "TOKEN", "PAROLA", "DOAR_HEX", "DOAR_CALE", "HEX_SI_CALE"];

fn e_mac(w: &str) -> bool {
    let p: Vec<&str> = w.split(|c| c == ':' || c == '-').collect();
    p.len() == 6 && p.iter().all(|x| x.len() == 2 && x.bytes().all(|b| b.is_ascii_hexdigit()))
}

fn e_ipv6(w: &str) -> bool {
    let p: Vec<&str> = w.split(':').collect();
    p.len() >= 4
        && p.iter().filter(|x| !x.is_empty()).count() >= 3
        && p.iter().all(|x| x.len() <= 4 && x.bytes().all(|b| b.is_ascii_hexdigit()))
        && p.iter().any(|x| x.bytes().any(|b| b.is_ascii_alphabetic()) || x.len() >= 3)
}

/// `P_RETEA`: adrese de internet (`http://`, `https://`, `www.`), adrese IP (v4 și v6), adrese MAC, `localhost`, nume de
/// calculatoare din rețeaua de acasă (`.local`, `.lan`, `\\calculator\`).
pub fn are_retea(t: &str) -> bool {
    for w in t.split_whitespace() {
        let m = pliat(w);
        if m.contains("http://") || m.contains("https://") || m.contains("www.") || m.contains("localhost") {
            return true;
        }
        if w.starts_with("\\\\") || m.contains("ssh://") || m.contains("ftp://") {
            return true;
        }
        let x = fara_punctuatie(w);
        let xm = pliat(x);
        if e_mac(x) || e_ipv6(x) || xm.ends_with(".local") || xm.ends_with(".lan") {
            return true;
        }
        // IPv4 cu port (`192.168.1.5:8080`)
        let fara_port = x.split(':').next().unwrap_or(x);
        let p: Vec<&str> = fara_port.split('.').collect();
        if p.len() == 4 && p.iter().all(|y| !y.is_empty() && y.len() <= 3 && y.bytes().all(|b| b.is_ascii_digit())) {
            return true;
        }
    }
    false
}

/// `P_DATE`: e-mail, adresă IP, șir de 9+ cifre (telefon, CNP), IBAN, adresă de stradă cu număr (regulile din
/// `primire_text::date_oameni`, ale noastre).
pub fn are_date(t: &str) -> bool {
    let mut s = String::from("\n");
    s.push_str(t);
    !primire_text::date_oameni(&s).is_empty()
}

fn are_cifra(w: &str) -> bool {
    w.chars().any(|c| c.is_ascii_digit())
}

/// `P_BANI`: o sumă — un număr lângă o monedă din [`MONEDE`] (cel mult un cuvânt între ele), ori `€` / `$` lipit de cifre.
pub fn are_bani(t: &str) -> bool {
    let w: Vec<String> = t.split_whitespace().map(|x| pliat(x.trim_matches(|c: char| matches!(c, ',' | '.' | ';' | ':' | '(' | ')' | '!' | '?')))).collect();
    for (i, x) in w.iter().enumerate() {
        if (x.contains('€') || x.contains('$')) && are_cifra(x) {
            return true;
        }
        if are_cifra(x) {
            let de = i.saturating_sub(2);
            let pana = (i + 3).min(w.len());
            for (k, y) in w[de..pana].iter().enumerate() {
                if de + k != i && MONEDE.contains(&y.as_str()) {
                    return true;
                }
            }
        }
    }
    false
}

fn e_serie_lipita(w: &str) -> bool {
    // două litere mari + 6 cifre (seria unui act), ori numărul unei mașini (1–2 litere, 2–3 cifre, 3 litere)
    let c: Vec<char> = w.chars().collect();
    if c.len() == 8 && c[..2].iter().all(|x| x.is_ascii_uppercase()) && c[2..].iter().all(|x| x.is_ascii_digit()) {
        return true;
    }
    let litere1 = c.iter().take_while(|x| x.is_ascii_uppercase()).count();
    if (1..=2).contains(&litere1) {
        let cifre = c[litere1..].iter().take_while(|x| x.is_ascii_digit()).count();
        let rest = &c[litere1 + cifre..];
        if (2..=3).contains(&cifre) && rest.len() == 3 && rest.iter().all(|x| x.is_ascii_uppercase()) {
            return true;
        }
    }
    false
}

/// `P_SERIE`: CNP, serii de acte, numere de mașină.
pub fn are_serie(t: &str) -> bool {
    let w: Vec<&str> = t.split_whitespace().collect();
    for (i, x) in w.iter().enumerate() {
        let x = fara_punctuatie(x);
        if e_serie_lipita(x) {
            return true;
        }
        // „B 123 ABC”
        if i + 2 < w.len() {
            let (a, b, c) = (x, fara_punctuatie(w[i + 1]), fara_punctuatie(w[i + 2]));
            if (1..=2).contains(&a.len())
                && a.bytes().all(|y| y.is_ascii_uppercase())
                && (2..=3).contains(&b.len())
                && b.bytes().all(|y| y.is_ascii_digit())
                && c.len() == 3
                && c.bytes().all(|y| y.is_ascii_uppercase())
            {
                return true;
            }
        }
    }
    let p = pliat(t);
    let pw: Vec<&str> = p.split_whitespace().collect();
    for (i, x) in pw.iter().enumerate() {
        let x = fara_punctuatie(x);
        if x == "cnp" {
            return true;
        }
        for c in CHEI_SERIE {
            if !c.contains(' ') && x == c && pw[i + 1..pw.len().min(i + 4)].iter().any(|y| are_cifra(y)) {
                return true;
            }
        }
    }
    p.contains("numarul de inmatriculare")
}

fn cu_majuscula(w: &str) -> Option<&str> {
    let s = w.trim_start_matches(|c: char| matches!(c, '(' | '„' | '"' | '«' | '\''));
    let miez = s.trim_end_matches(|c: char| !c.is_alphanumeric());
    let mut ch = miez.chars();
    let p = ch.next()?;
    if !p.is_uppercase() {
        return None;
    }
    let rest: Vec<char> = ch.collect();
    if rest.is_empty() || !rest.iter().all(|c| c.is_lowercase() || *c == '-') {
        return None;
    }
    Some(miez)
}

/// `P_NUME`: (a) două cuvinte cu literă mare la rând, ca în `primire_text::nume_oameni` (al nostru), cu lista
/// [`CUNOSCUTE`] + `lasate` drept cuvinte lăsate (o pereche trece dacă amândouă sunt pe listă); (b) un cuvânt cu literă
/// mare imediat după un cuvânt din [`MARCATORI_NUME`] („lui Mihai”, „colegul Dan”), dacă nu e pe listă.
pub fn are_nume(t: &str, lasate: &[String]) -> bool {
    let mut lista: Vec<String> = CUNOSCUTE.iter().map(|x| String::from(*x)).collect();
    lista.extend(lasate.iter().map(|x| pliat(x)));
    let pe_lista = |w: &str| {
        let p = pliat(w);
        lista.iter().any(|x| *x == p)
    };
    // (a): `nume_oameni` compară cu litere mici, cu diacritice; îi dăm cuvintele pliate și pe cele cu diacritice
    let mut lasate_a: Vec<String> = Vec::new();
    for w in t.split_whitespace() {
        if let Some(m) = cu_majuscula(w) {
            if pe_lista(m) {
                let mut l = String::new();
                for c in m.chars() {
                    for x in c.to_lowercase() {
                        l.push(x);
                    }
                }
                lasate_a.push(l);
            }
        }
    }
    let mut s = String::from("\n");
    s.push_str(t);
    if !primire_text::nume_oameni(&s, &lasate_a).is_empty() {
        return true;
    }
    // (b)
    let w: Vec<&str> = t.split_whitespace().collect();
    for k in 1..w.len() {
        let inainte = pliat(fara_punctuatie(w[k - 1]));
        if MARCATORI_NUME.contains(&inainte.as_str()) && !w[k - 1].ends_with(|c: char| matches!(c, ',' | '.' | ':' | ';' | '!' | '?')) {
            if let Some(m) = cu_majuscula(w[k]) {
                if !pe_lista(m) {
                    return true;
                }
            }
        }
    }
    false
}

// ------------------------------------------------------------------------------------------------ R2: bucăți lipite

fn incepe_cu_ora(r: &str) -> bool {
    let b = r.trim_start().trim_start_matches('[').as_bytes();
    // „12:34”, „2026-12-29”, „29.12.2026”
    (b.len() >= 5 && b[0].is_ascii_digit() && b[1].is_ascii_digit() && b[2] == b':' && b[3].is_ascii_digit() && b[4].is_ascii_digit())
        || (b.len() >= 10 && b[..4].iter().all(|c| c.is_ascii_digit()) && b[4] == b'-' && b[7] == b'-')
        || (b.len() >= 10 && b[0].is_ascii_digit() && b[1].is_ascii_digit() && b[2] == b'.' && b[5] == b'.')
}

const INCEPUT_COD: [&str; 16] = [
    "$ ", "PS ", ">>> ", "#include", "fn ", "def ", "import ", "let ", "const ", "pub ", "use ", "</", "<div", "class ",
    "return ", "sudo ",
];

fn rand_de_cod(r: &str) -> bool {
    let x = r.trim();
    if x.is_empty() {
        return false;
    }
    x.ends_with(';') || x.ends_with('{') || x == "}" || x.ends_with("};") || INCEPUT_COD.iter().any(|p| x.starts_with(p))
}

/// `D_COD`: un bloc ``` sau cel puțin [`RANDURI_COD`] rânduri care arată a cod.
pub fn e_cod(t: &str) -> bool {
    t.contains("```") || t.lines().filter(|r| rand_de_cod(r)).count() >= RANDURI_COD
}

/// `D_JURNAL`: un rând lung cu prea puține litere (căi, jurnale, sume, JSON), ori cel puțin [`RANDURI_CU_ORA`] rânduri
/// care încep cu o oră sau o dată.
pub fn e_jurnal(t: &str) -> bool {
    for r in t.lines() {
        if r.chars().count() >= RAND_LUNG {
            let ne_spatii = r.chars().filter(|c| !c.is_whitespace()).count();
            let litere = r.chars().filter(|c| c.is_alphabetic()).count();
            if ne_spatii > 0 && litere * 100 < LITERE_LA_SUTA * ne_spatii {
                return true;
            }
        }
    }
    t.lines().filter(|r| incepe_cu_ora(r)).count() >= RANDURI_CU_ORA
}

/// `D_LUNG`: un paragraf (între linii goale) cu peste [`MAX_CUVINTE_BUCATA`] cuvinte.
pub fn e_bucata_lunga(t: &str) -> bool {
    let mut n = 0usize;
    for r in t.lines() {
        if r.trim().is_empty() {
            n = 0;
            continue;
        }
        n += cuvinte(r);
        if n > MAX_CUVINTE_BUCATA {
            return true;
        }
    }
    false
}

fn fnv(t: &str) -> u64 {
    let mut h: u64 = 0xcbf29ce484222325;
    for b in t.bytes() {
        h ^= b as u64;
        h = h.wrapping_mul(0x100000001b3);
    }
    h
}

/// Șindrilele de 8 cuvinte (pliate, fără punctuație la capete), ca amprente FNV-1a; sortate, fără dubluri.
pub fn sindrile(t: &str) -> Vec<u64> {
    let w: Vec<String> = t.split_whitespace().map(|x| pliat(fara_punctuatie(x))).filter(|x| !x.is_empty()).collect();
    let mut o = Vec::new();
    if w.len() >= 8 {
        for i in 0..=w.len() - 8 {
            o.push(fnv(&w[i..i + 8].join(" ")));
        }
    }
    o.sort_unstable();
    o.dedup();
    o
}

/// Procentul (întreg, în jos) din `a` aflat în `b`.
pub fn procent_in(a: &[u64], b: &BTreeSet<u64>) -> usize {
    if a.is_empty() {
        return 0;
    }
    a.iter().filter(|x| b.contains(x)).count() * 100 / a.len()
}

// ------------------------------------------------------------------------------------------------ R2: limba

/// `LIMBA`: e română? (cuvintele de pe [`CUVINTE_RO`] cel puțin [`RO_LA_SUTA`] % și de [`RO_FATA_DE_EN`] ori mai multe
/// decât cele de pe [`CUVINTE_EN`]).
pub fn e_romana(t: &str) -> bool {
    let (mut n, mut ro, mut en) = (0usize, 0usize, 0usize);
    for w in t.split_whitespace() {
        let p = pliat(fara_punctuatie(w));
        if p.is_empty() {
            continue;
        }
        n += 1;
        if CUVINTE_RO.contains(&p.as_str()) {
            ro += 1;
        }
        if CUVINTE_EN.contains(&p.as_str()) {
            en += 1;
        }
    }
    n > 0 && ro * 100 >= RO_LA_SUTA * n && ro >= RO_FATA_DE_EN * en
}

// ------------------------------------------------------------------------------------------------ judecata unui mesaj

pub const MOTIVE: [&str; 21] = [
    "FARA_TEXT", "P_CHEIE", "P_RETEA", "P_DATE", "P_BANI", "P_SERIE", "P_NUME", "S_FAMILIE", "S_FIRMA", "S_BANI", "S_SANATATE", "D_SISTEM", "D_COD",
    "D_JURNAL", "D_LUNG", "D_VOCE", "D_COPIAT", "SCURT", "LIMBA", "D_FORMAT", "DUBLURA",
];

/// Mesajele cu motivele acestea merg DEOPARTE (păstrate pe TUF, nefolosite), nu se aruncă: `D_*` și (0.5.0) `S_SANATATE`.
pub fn e_deoparte(m: &str) -> bool {
    m.starts_with("D_") || m == "S_SANATATE"
}

/// 0.5.0 `S_SANATATE`: textul (deja pliat) are un cuvânt din [`CHEI_SANATATE`] (la început de cuvânt) ori un cuvânt întreg
/// din [`CUVINTE_SANATATE`].
pub fn e_sanatate(p: &str) -> bool {
    are_vreo_cheie(p, &CHEI_SANATATE)
        || p.split(|c: char| !c.is_alphanumeric()).any(|w| !w.is_empty() && CUVINTE_SANATATE.contains(&w))
}

/// 0.6.0 `D_SISTEM` (DEOPARTE): semne puse în rolul omului de program, nu tastate de om (etichetele de sistem ale sesiunilor
/// de cod, notificările, ieșirea comenzilor locale, sarcinile programate, rezumatele de continuare, întreruperile, locul unei
/// imagini). Se caută **oriunde** în text, exact cum sunt scrise (mai strict: tot mesajul merge DEOPARTE, nu doar bucata).
pub const SEMNE_SISTEM: [&str; 16] = [
    "<system-reminder",
    "</system-reminder>",
    "<task-notification",
    "<local-command-",
    "<command-name>",
    "<command-message>",
    "<command-args>",
    "<user-prompt-submit-hook",
    "<bash-input>",
    "<bash-stdout>",
    "[SCHEDULED TASK",
    "[Request interrupted",
    "[Image #",
    "This session is being continued from a previous conversation",
    "Caveat: The messages below were generated by the user while running local commands",
    "<routine_summary>",
];

/// 0.6.0: textul are un semn din [`SEMNE_SISTEM`].
pub fn e_sistem(t: &str) -> bool {
    SEMNE_SISTEM.iter().any(|s| t.contains(s))
}

/// Judecata unui mesaj (fără `DUBLURA` și `D_COPIAT`, care cer celelalte mesaje). `None` = se ia.
pub fn judeca(t: &str, lasate: &[String]) -> Option<&'static str> {
    if t.trim().is_empty() {
        return Some("FARA_TEXT");
    }
    if are_cheie_secreta(t) {
        return Some("P_CHEIE");
    }
    if are_retea(t) {
        return Some("P_RETEA");
    }
    if are_date(t) {
        return Some("P_DATE");
    }
    if are_bani(t) {
        return Some("P_BANI");
    }
    if are_serie(t) {
        return Some("P_SERIE");
    }
    if are_nume(t, lasate) {
        return Some("P_NUME");
    }
    let p = pliat(t);
    if are_vreo_cheie(&p, &CHEI_FAMILIE) {
        return Some("S_FAMILIE");
    }
    if are_vreo_cheie(&p, &CHEI_FIRMA) {
        return Some("S_FIRMA");
    }
    if are_vreo_cheie(&p, &CHEI_BANI) {
        return Some("S_BANI");
    }
    if e_sanatate(&p) {
        return Some("S_SANATATE");
    }
    if e_sistem(t) {
        return Some("D_SISTEM");
    }
    if e_cod(t) {
        return Some("D_COD");
    }
    if e_jurnal(t) {
        return Some("D_JURNAL");
    }
    if e_bucata_lunga(t) {
        return Some("D_LUNG");
    }
    None
}

/// După `D_COPIAT`: `SCURT`, `LIMBA`.
pub fn judeca_dupa(t: &str) -> Option<&'static str> {
    if cuvinte(t) < MIN_CUVINTE {
        return Some("SCURT");
    }
    if !e_romana(t) {
        return Some("LIMBA");
    }
    None
}

// ------------------------------------------------------------------------------------------------ D_FORMAT (0.7.0)

/// 0.7.0 `D_FORMAT` (DEOPARTE; nota centrului 30 dec 11:31): semnele de formatare de mașină. Un mesaj cu **oricare** din ele
/// merge deoparte. Pragurile sunt scrise în rețeta v0.8 §10 **înainte** de numărătorile Laboratorului (M-94 (2)) și nu se
/// schimbă după ele (o schimbare = versiune nouă). Ordinea de aici e și ordinea biților din [`semne_format`].
/// - `F_INGROSARE`: pe un rând, `**` lipit de un cuvânt, apoi încă un `**` lipit de un cuvânt (îngroșare);
/// - `F_LISTA`: cel puțin [`RANDURI_LISTA`] rânduri care încep (după spații) cu `- `, `* `, `• `, `– ` ori cu 1–3 cifre și
///   `. ` / `) `;
/// - `F_TITLU`: un rând care începe cu 1–6 `#` și un spațiu;
/// - `F_TABEL`: un rând care, fără albul de la capete, începe cu `|` și are cel puțin 3 bare;
/// - `F_COD_SCURT`: cel puțin [`BUCATI_COD_SCURT`] bucăți de cod în rând (`` `x` ``, câte o pereche de apostrofuri întoarse
///   pe același rând);
/// - `F_RAPORT`: unul din [`SEMNE_RAPORT`], scris exact așa (litere mari, cu diacritice): vorbele rapoartelor sesiunilor;
/// - `F_SAGEATA`: cel puțin [`SAGETI`] săgeți `→` / `⇒` (tastatura nu le are; le scriu modelele).
pub const SEMNE_FORMAT: [&str; 7] = ["F_INGROSARE", "F_LISTA", "F_TITLU", "F_TABEL", "F_COD_SCURT", "F_RAPORT", "F_SAGEATA"];
pub const RANDURI_LISTA: usize = 3;
pub const BUCATI_COD_SCURT: usize = 2;
pub const SAGETI: usize = 2;
pub const SEMNE_RAPORT: [&str; 7] =
    ["MĂSURAT", "SOCOTIT", "SCRIS DE SURSĂ", "PREDARE →", "Aștept centrul", "Aştept centrul", "Raportat centrului"];

fn ingrosare(r: &str) -> bool {
    let b = r.as_bytes();
    let mut i = 0usize;
    while i + 1 < b.len() {
        if b[i] == b'*' && b[i + 1] == b'*' {
            // după `**` trebuie un caracter care nu e alb și nu e `*`
            let dupa = r[i + 2..].chars().next();
            if matches!(dupa, Some(c) if !c.is_whitespace() && c != '*') {
                let rest = &r[i + 2..];
                if let Some(j) = rest.find("**") {
                    let inainte = rest[..j].chars().last();
                    if j > 0 && matches!(inainte, Some(c) if !c.is_whitespace() && c != '*') {
                        return true;
                    }
                }
            }
            i += 2;
        } else {
            i += 1;
        }
    }
    false
}

fn rand_de_lista(r: &str) -> bool {
    let t = r.trim_start_matches([' ', '\t']);
    if t.starts_with("- ") || t.starts_with("* ") || t.starts_with("• ") || t.starts_with("– ") {
        return true;
    }
    let cifre = t.bytes().take_while(|c| c.is_ascii_digit()).count();
    if (1..=3).contains(&cifre) {
        let rest = &t[cifre..];
        return rest.starts_with(". ") || rest.starts_with(") ");
    }
    false
}

fn rand_de_titlu(r: &str) -> bool {
    let t = r.trim_start_matches([' ', '\t']);
    let n = t.bytes().take_while(|c| *c == b'#').count();
    (1..=6).contains(&n) && t[n..].starts_with(' ')
}

fn rand_de_tabel(r: &str) -> bool {
    let t = r.trim();
    t.starts_with('|') && t.matches('|').count() >= 3
}

/// 0.7.0: semnele de formatare ale unui text, ca biți (bitul `i` = `SEMNE_FORMAT[i]`); 0 = niciunul.
pub fn semne_format(t: &str) -> u8 {
    let (mut ingr, mut lista, mut titlu, mut tabel, mut cod) = (false, 0usize, false, false, 0usize);
    for r in t.lines() {
        ingr = ingr || ingrosare(r);
        if rand_de_lista(r) {
            lista += 1;
        }
        titlu = titlu || rand_de_titlu(r);
        tabel = tabel || rand_de_tabel(r);
        cod += r.matches('`').count() / 2;
    }
    let raport = SEMNE_RAPORT.iter().any(|s| t.contains(s));
    let sageti = t.matches('→').count() + t.matches('⇒').count();
    let mut b = 0u8;
    for (i, da) in [ingr, lista >= RANDURI_LISTA, titlu, tabel, cod >= BUCATI_COD_SCURT, raport, sageti >= SAGETI].iter().enumerate() {
        if *da {
            b |= 1 << i;
        }
    }
    b
}

/// 0.7.0: textul are cel puțin un semn din [`SEMNE_FORMAT`].
pub fn e_format(t: &str) -> bool {
    semne_format(t) != 0
}

// ------------------------------------------------------------------------------------------------ sita vocii (0.5.0)

/// Sita vocii: cel puțin atâtea procente din cuvintele unui mesaj dictat trebuie să fie în [`Lexicon`] (rețeta v0.5 §8e (c)).
pub const PRAG_CUNOSCUTE: usize = 90;
/// Semnele de transcriere stricată (§8e (d)): același cuvânt de atâtea ori la rând …
pub const REPETARI_CUVANT: usize = 4;
/// … același șir de 2 sau 3 cuvinte de atâtea ori la rând …
pub const REPETARI_SIR: usize = 3;
/// … aceeași literă de atâtea ori la rând …
pub const LITERA_REPETATA: usize = 5;
/// … un cuvânt (doar litere) mai lung de atâtea litere …
pub const CUVANT_PREA_LUNG: usize = 30;
/// … ori un cuvânt scris cu litere mici, de cel puțin atâtea litere, fără nicio vocală.
pub const FARA_VOCALA: usize = 4;
/// Lista de cuvinte: o formă intră dacă apare de cel puțin atâtea ori în textele din care se face (§8e (c)).
pub const PRAG_LEXICON: u64 = 5;

/// Forma unui cuvânt pentru lista de cuvinte: fără punctuația de la capete, litere mici, `ş ţ` (cu sedilă) aduse la `ș ț`
/// (cu virgulă); **diacriticele rămân**. `None` dacă are cifre sau alte semne în afară de litere și `-` înăuntru, ori nu
/// are nicio literă.
pub fn forma_lexicon(w: &str) -> Option<String> {
    let w = w.trim_matches(|c: char| !c.is_alphabetic());
    if w.is_empty() || !w.chars().all(|c| c.is_alphabetic() || c == '-') {
        return None;
    }
    let mut o = String::with_capacity(w.len());
    for c in w.chars() {
        for l in c.to_lowercase() {
            o.push(match l {
                'ş' => 'ș',
                'ţ' => 'ț',
                x => x,
            });
        }
    }
    Some(o)
}

/// Numără formele de cuvinte dintr-un text (pentru facerea listei, `--fa-lista-cuvinte`).
pub fn numara_forme(t: &str, n: &mut BTreeMap<String, u64>) -> usize {
    let mut k = 0usize;
    for w in t.split_whitespace() {
        if let Some(f) = forma_lexicon(w) {
            if f.chars().count() <= CUVANT_PREA_LUNG {
                *n.entry(f).or_insert(0) += 1;
                k += 1;
            }
        }
    }
    k
}

/// Lista de cuvinte românești a sitei (un cuvânt pe rând, în forma [`forma_lexicon`]); se face pe TUF din rafturile
/// „gata” (scrise de oameni, cu licența citită), nu vine în hub.
#[derive(Debug, Clone, Default)]
pub struct Lexicon {
    pub forme: BTreeSet<String>,
    /// Aceleași, pliate (fără diacritice): doar pentru numărătoarea `V_NECUNOSCUTE_TRECE_FARA_DIACRITICE`.
    pub pliate: BTreeSet<String>,
}

impl Lexicon {
    pub fn din_text(t: &str) -> Lexicon {
        let mut l = Lexicon::default();
        for r in t.lines() {
            let r = r.trim();
            if r.is_empty() || r.starts_with('#') {
                continue;
            }
            if let Some(f) = forma_lexicon(r) {
                l.pliate.insert(pliat(&f));
                l.forme.insert(f);
            }
        }
        l
    }

    fn are(&self, f: &str, fara_diacritice: bool) -> bool {
        if fara_diacritice {
            self.pliate.contains(&pliat(f))
        } else {
            self.forme.contains(f)
        }
    }

    /// (cuvinte cunoscute, cuvinte numărate). Se numără doar cuvintele cu [`forma_lexicon`]; un cuvânt e cunoscut dacă e
    /// în listă, ori are `-` și toate bucățile lui sunt în listă („într-o”, „s-a”), ori e pe [`CUNOSCUTE`] / `lasate`.
    pub fn numara(&self, t: &str, lasate: &[String], fara_diacritice: bool) -> (usize, usize) {
        let (mut c, mut n) = (0usize, 0usize);
        for w in t.split_whitespace() {
            let f = match forma_lexicon(w) {
                Some(f) => f,
                None => continue,
            };
            n += 1;
            let p = pliat(&f);
            let stiut = self.are(&f, fara_diacritice)
                || (f.contains('-') && f.split('-').all(|b| !b.is_empty() && self.are(b, fara_diacritice)))
                || CUNOSCUTE.contains(&p.as_str())
                || lasate.iter().any(|x| pliat(x) == p);
            if stiut {
                c += 1;
            }
        }
        (c, n)
    }
}

/// Semnele de transcriere stricată (§8e (d)), scrise înainte de rulare: [`REPETARI_CUVANT`], [`REPETARI_SIR`],
/// [`LITERA_REPETATA`], [`CUVANT_PREA_LUNG`], [`FARA_VOCALA`].
pub fn transcriere_stricata(t: &str) -> bool {
    let w: Vec<String> = t.split_whitespace().map(|x| pliat(fara_punctuatie(x))).filter(|x| !x.is_empty()).collect();
    // același cuvânt de REPETARI_CUVANT ori la rând
    let mut la_rand = 1usize;
    for i in 1..w.len() {
        la_rand = if w[i] == w[i - 1] { la_rand + 1 } else { 1 };
        if la_rand >= REPETARI_CUVANT {
            return true;
        }
    }
    // același șir de 2 sau 3 cuvinte de REPETARI_SIR ori la rând
    for l in 2..=3usize {
        for i in 0..w.len() {
            let mut k = 1usize;
            while i + (k + 1) * l <= w.len() && w[i..i + l] == w[i + k * l..i + (k + 1) * l] {
                k += 1;
            }
            if k >= REPETARI_SIR {
                return true;
            }
        }
    }
    for x in t.split_whitespace() {
        let x = fara_punctuatie(x);
        // aceeași literă de LITERA_REPETATA ori la rând
        let c: Vec<char> = x.chars().collect();
        let mut r = 1usize;
        for i in 1..c.len() {
            r = if c[i] == c[i - 1] && c[i].is_alphabetic() { r + 1 } else { 1 };
            if r >= LITERA_REPETATA {
                return true;
            }
        }
        if c.iter().all(|y| y.is_alphabetic()) {
            if c.len() > CUVANT_PREA_LUNG {
                return true;
            }
            let p = pliat(x);
            if c.len() >= FARA_VOCALA && c.iter().all(|y| y.is_lowercase()) && !p.chars().any(|y| "aeiouy".contains(y)) {
                return true;
            }
        }
    }
    false
}

/// Sita vocii pe un mesaj dictat care a trecut regulile private și subiectele (`judeca`) și n-a fost lipit (`D_COPIAT`):
/// `TRECE`, ori de ce nu trece — `SCURT`, `LIMBA`, `V_STRICAT`, `V_NECUNOSCUTE`, `V_NECUNOSCUTE_TRECE_FARA_DIACRITICE`
/// (aceeași cădere, doar numărată deosebit: ar fi trecut dacă se comparau cuvintele fără diacritice). Nimic nu se îndreaptă.
pub fn sita_voce(t: &str, lex: &Lexicon, lasate: &[String]) -> &'static str {
    if let Some(x) = judeca_dupa(t) {
        return x;
    }
    if transcriere_stricata(t) {
        return "V_STRICAT";
    }
    let (c, n) = lex.numara(t, lasate, false);
    if n > 0 && c * 100 >= PRAG_CUNOSCUTE * n {
        return "TRECE";
    }
    let (c2, n2) = lex.numara(t, lasate, true);
    if n2 > 0 && c2 * 100 >= PRAG_CUNOSCUTE * n2 {
        "V_NECUNOSCUTE_TRECE_FARA_DIACRITICE"
    } else {
        "V_NECUNOSCUTE"
    }
}

/// Felurile sitei vocii, în ordinea din `numaratori.json` (`OPRITA` = rularea fără listă de cuvinte: toate rămân `D_VOCE`).
pub const SITA_VOCE: [&str; 7] =
    ["TRECE", "SCURT", "LIMBA", "V_STRICAT", "V_NECUNOSCUTE", "V_NECUNOSCUTE_TRECE_FARA_DIACRITICE", "OPRITA"];

/// Ce se poate schimba la o rulare (0.5.0). Implicit: doar proiectele, fără listă de cuvinte (= 0.4.0, în afară de
/// `S_SANATATE`).
#[derive(Debug, Clone, Default)]
pub struct Optiuni {
    /// Alegerea „toate conversațiile” (`--alegere toate`).
    pub toate: bool,
    /// Lista de cuvinte pentru sita vocii (`--lista-cuvinte`); fără ea, mesajele dictate rămân toate `D_VOCE`.
    /// (Adrian, 30 dec 11:59: „Nu mai pune dictatul” — rețeta v0.8 nu o mai dă; codul rămâne, nefolosit.)
    pub lexicon: Option<Lexicon>,
    /// 0.7.0: fără regula `D_FORMAT` (doar pentru teste și comparații: arată că regula doar scoate mesaje). Implicit
    /// regula e pornită.
    pub fara_format: bool,
}

// ------------------------------------------------------------------------------------------------ amprentele

pub fn sha_hex(t: &[u8]) -> String {
    pachet_kronos::sha256::sha256_hex(t)
}

/// Id-ul unui mesaj: `chat-<12 hex din SHA-256 al id-ului conversației>-<numărul mesajului omului, 4 cifre>`.
pub fn id_mesaj(id_conv: &str, k: usize) -> String {
    let h = sha_hex(id_conv.as_bytes());
    alloc::format!("chat-{}-{:04}", &h[..12], k + 1)
}

/// Id-ul scurt al conversației (pentru listă și raport): `c-<12 hex>`.
pub fn id_conv_scurt(id_conv: &str) -> String {
    let h = sha_hex(id_conv.as_bytes());
    alloc::format!("c-{}", &h[..12])
}

/// V1: cheia unei conversații = primii 8 octeți ai SHA-256 al id-ului ei.
pub fn cheie(id_conv: &str) -> u64 {
    let d = pachet_kronos::sha256::sha256(id_conv.as_bytes());
    let mut v = 0u64;
    for b in &d[..8] {
        v = (v << 8) | *b as u64;
    }
    v
}

pub fn la_validare(id_conv: &str) -> bool {
    cheie(id_conv) % LA_ZECE == 0
}

// ------------------------------------------------------------------------------------------------ toată rularea

/// Un mesaj judecat.
#[derive(Debug, Clone)]
pub struct Judecat {
    pub conv: usize,
    pub k: usize,
    pub id: String,
    /// Textul fără albul de la capete (R5: altceva nu se schimbă).
    pub text: String,
    /// `None` = luat.
    pub motiv: Option<&'static str>,
    /// `Some("V1_CHEIE" | "V2_LISTA" | "V3_APROPIAT" | "V4_MINIM")` = la validare.
    pub validare: Option<&'static str>,
    /// 0.4.0, doar pentru numărători (nota centrului 30 dec 04:41): mesajul are și semne de bucată lipită — ar fi prins de
    /// `D_COD`, `D_JURNAL`, `D_LUNG` sau `D_COPIAT` dacă n-ar fi căzut înainte la alt motiv. Nu schimbă judecata.
    pub semn_lipit: bool,
    /// 0.5.0: mesajul e dictat (are o transcriere de voce cu text). Numărat separat; dacă e luat, merge în ieșirea vocii.
    pub voce: bool,
    /// 0.5.0: ce a spus sita vocii (doar la mesajele dictate care au ajuns la ea), [`SITA_VOCE`].
    pub sita: Option<&'static str>,
    /// 0.7.0: semnele de formatare ale textului ([`semne_format`]), pentru numărători; judecă doar `D_FORMAT`.
    pub format: u8,
}

pub struct Rulare {
    pub alegeri: Vec<Alegere>,
    pub mesaje: Vec<Judecat>,
}

/// Toate regulile, pe toate conversațiile. `vechi` = lista de validare de până acum (rânduri `c-…` sau `chat-…`).
pub fn ruleaza(conv: &[Conversatie], lasate: &[String], vechi: &[String]) -> Rulare {
    ruleaza_cu(conv, lasate, vechi, &Optiuni::default())
}

/// 0.5.0: ca [`ruleaza`], cu [`Optiuni`] (alegerea „toate”, sita vocii).
pub fn ruleaza_cu(conv: &[Conversatie], lasate: &[String], vechi: &[String], opt: &Optiuni) -> Rulare {
    let alegeri: Vec<Alegere> = conv.iter().map(|c| alege_cu(c, opt.toate)).collect();
    // Ordinea în timp a tuturor mesajelor (data, conversația, poziția), pentru `D_COPIAT`.
    // 0 = asistent, 1 = om (la aceeași dată și poziție, asistentul e „înainte”: e mai prudent).
    let mut timp: Vec<(String, usize, usize, u8, usize)> = Vec::new();
    for (ci, c) in conv.iter().enumerate() {
        for (ai, (poz, d, _)) in c.asistent.iter().enumerate() {
            let d = if d.is_empty() { c.data.clone() } else { d.clone() };
            timp.push((d, ci, *poz, 0, ai));
        }
        for (k, m) in c.oameni.iter().enumerate() {
            let d = if m.data.is_empty() { c.data.clone() } else { m.data.clone() };
            timp.push((d, ci, c.poz_oameni[k], 1, k));
        }
    }
    // întâi data; la aceeași dată, aceeași conversație după poziție
    timp.sort();
    let mut copiat: Vec<Vec<bool>> = conv.iter().map(|c| alloc::vec![false; c.oameni.len()]).collect();
    let mut vazute: BTreeSet<u64> = BTreeSet::new();
    for (_, ci, _, fel, i) in &timp {
        if *fel == 0 {
            for s in sindrile(&conv[*ci].asistent[*i].2) {
                vazute.insert(s);
            }
        } else if alegeri[*ci].aleasa() {
            let s = sindrile(&conv[*ci].oameni[*i].text);
            if procent_in(&s, &vazute) > PRAG_COPIAT {
                copiat[*ci][*i] = true;
            }
        }
    }
    let mut mesaje = Vec::new();
    let mut texte_luate: BTreeSet<String> = BTreeSet::new();
    for (ci, c) in conv.iter().enumerate() {
        if !alegeri[ci].aleasa() {
            continue;
        }
        for (k, m) in c.oameni.iter().enumerate() {
            let text = String::from(m.text.trim());
            let mut motiv = judeca(&text, lasate);
            let mut sita = None;
            if motiv.is_none() && m.voce {
                match &opt.lexicon {
                    // fără listă de cuvinte (ca în 0.4.0): toate mesajele dictate rămân DEOPARTE
                    None => {
                        motiv = Some("D_VOCE");
                        sita = Some("OPRITA");
                    }
                    Some(lx) => {
                        if copiat[ci][k] {
                            motiv = Some("D_COPIAT");
                        } else {
                            let s = sita_voce(&text, lx, lasate);
                            sita = Some(s);
                            if s != "TRECE" {
                                motiv = Some("D_VOCE");
                            }
                        }
                    }
                }
            }
            if motiv.is_none() && !m.voce && copiat[ci][k] {
                motiv = Some("D_COPIAT");
            }
            if motiv.is_none() && !m.voce {
                motiv = judeca_dupa(&text);
            }
            // 0.7.0: `D_FORMAT` după toate celelalte reguli, înainte de `DUBLURA`: scoate doar ce altfel s-ar fi luat.
            let format = semne_format(&text);
            if motiv.is_none() && !opt.fara_format && format != 0 {
                motiv = Some("D_FORMAT");
            }
            if motiv.is_none() {
                if texte_luate.contains(&text) {
                    motiv = Some("DUBLURA");
                } else {
                    texte_luate.insert(text.clone());
                }
            }
            let semn_lipit = copiat[ci][k] || e_cod(&text) || e_jurnal(&text) || e_bucata_lunga(&text);
            mesaje.push(Judecat { conv: ci, k, id: id_mesaj(&c.id, k), text, motiv, validare: None, semn_lipit, voce: m.voce, sita, format });
        }
    }
    // Validarea: V1 / V2 pe conversații întregi, V4 cel puțin una, V3 apropiații.
    let mut conv_val: Vec<Option<&'static str>> = alloc::vec![None; conv.len()];
    let mut cu_luate: Vec<usize> = Vec::new();
    for (ci, c) in conv.iter().enumerate() {
        if !mesaje.iter().any(|m| m.conv == ci && m.motiv.is_none()) {
            continue;
        }
        cu_luate.push(ci);
        let scurt = id_conv_scurt(&c.id);
        if vechi.iter().any(|v| *v == scurt) {
            conv_val[ci] = Some("V2_LISTA");
        } else if la_validare(&c.id) {
            conv_val[ci] = Some("V1_CHEIE");
        }
    }
    if cu_luate.len() >= MIN_PENTRU_VALIDARE && cu_luate.iter().all(|ci| conv_val[*ci].is_none()) {
        let mut best = cu_luate[0];
        for ci in &cu_luate {
            if cheie(&conv[*ci].id) < cheie(&conv[best].id) {
                best = *ci;
            }
        }
        conv_val[best] = Some("V4_MINIM");
    }
    // 0.5.0, V4 și pentru ieșirea vocii (validarea ei proprie): de la MIN_PENTRU_VALIDARE conversații cu mesaje dictate
    // luate, cel puțin una merge (întreagă) la validare.
    let cu_voce: Vec<usize> =
        cu_luate.iter().copied().filter(|ci| mesaje.iter().any(|m| m.conv == *ci && m.motiv.is_none() && m.voce)).collect();
    if cu_voce.len() >= MIN_PENTRU_VALIDARE && cu_voce.iter().all(|ci| conv_val[*ci].is_none()) {
        let mut best = cu_voce[0];
        for ci in &cu_voce {
            if cheie(&conv[*ci].id) < cheie(&conv[best].id) {
                best = *ci;
            }
        }
        conv_val[best] = Some("V4_MINIM");
    }
    for m in mesaje.iter_mut() {
        if m.motiv.is_none() {
            if let Some(v) = conv_val[m.conv] {
                m.validare = Some(v);
            } else if vechi.iter().any(|x| *x == m.id) {
                m.validare = Some("V2_LISTA");
            }
        }
    }
    loop {
        let mut multime: BTreeSet<u64> = BTreeSet::new();
        for m in mesaje.iter().filter(|m| m.motiv.is_none() && m.validare.is_some()) {
            for s in sindrile(&m.text) {
                multime.insert(s);
            }
        }
        let mut mutat = false;
        for m in mesaje.iter_mut().filter(|m| m.motiv.is_none() && m.validare.is_none()) {
            if procent_in(&sindrile(&m.text), &multime) > PRAG_APROPIAT {
                m.validare = Some("V3_APROPIAT");
                mutat = true;
            }
        }
        if !mutat {
            break;
        }
    }
    Rulare { alegeri, mesaje }
}

/// Lista de validare nouă: cea veche + conversațiile (`c-…`) și mesajele mutate de V3 (`chat-…`); sortată, fără dubluri.
pub fn lista_validare(conv: &[Conversatie], r: &Rulare, vechi: &[String]) -> Vec<String> {
    let mut o: BTreeSet<String> = vechi.iter().cloned().collect();
    for m in r.mesaje.iter().filter(|m| m.motiv.is_none()) {
        match m.validare {
            Some("V3_APROPIAT") => {
                o.insert(m.id.clone());
            }
            Some(_) => {
                o.insert(id_conv_scurt(&conv[m.conv].id));
            }
            None => {}
        }
    }
    o.into_iter().collect()
}
