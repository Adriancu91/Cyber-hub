// Proba trecerii 86 (e25-revizie-os): verdictul unei comenzi Bulk-Only pe stick, azi (c4f908ad) si cu RO86-1.
// `azi.rs` si `reparat.rs` sunt taiate de ruleaza.sh din storage.rs (neschimbate); aici doar modelul lui `scsi_with`.
extern crate alloc;
#[allow(dead_code)]
fn cc_name(_c: u32) -> &'static str { "eroare de transfer" }
mod azi { use super::*; include!(concat!(env!("OUT_DIR_T86"), "/azi.rs")); }
mod reparat { use super::*; include!(concat!(env!("OUT_DIR_T86"), "/reparat.rs")); }

/// Ce ajunge la apelant: true = "scris / citit intreg" (Ok), false = eroare.
fn today(op: u8, status: u8, residue: u32, len: u32, _moved: Result<u32, u32>) -> bool {
    // scsi_with la c4f908ad: rezultatul etapei de date e aruncat (`let _ = self.bulk(...)`), decide doar CSW-ul.
    azi::csw_verdict(op, status, residue, len).is_ok()
}
fn fixed(op: u8, status: u8, residue: u32, len: u32, moved: Result<u32, u32>) -> bool {
    reparat::csw_verdict(op, status, residue, len, moved).is_ok()
}

fn main() {
    // (nume, op, CSW, restul spus de stick, lungimea ceruta, ce a mutat controlerul, verdictul corect)
    let cases: [(&str, u8, u8, u32, u32, Result<u32, u32>, bool); 8] = [
        ("1 WRITE(10) intreg", 0x2A, 0, 0, 65536, Ok(65536), true),
        ("2 WRITE(10) CSW 1", 0x2A, 1, 0, 65536, Ok(65536), false),
        ("3a REQUEST SENSE scurt", 0x03, 0, 4, 18, Ok(14), true),
        ("3b INQUIRY scurt", 0x12, 0, 0x20, 36, Ok(4), true),
        ("4 READ(10) pachet scurt la controler, stick: CSW 0 rest 0", 0x28, 0, 0, 4096, Ok(0), false),
        ("5a READ(10) tot mutat, stick spune rest 512", 0x28, 0, 512, 4096, Ok(4096), true),
        ("5b WRITE(10) tot mutat, stick spune rest 4096", 0x2A, 0, 4096, 65536, Ok(65536), true),
        ("6 READ(10) etapa de date cazuta, CSW 0 rest 0", 0x28, 0, 0, 4096, Err(4), false),
    ];
    let (mut bad_today, mut bad_fixed) = (0, 0);
    for (name, op, st, res, len, moved, want) in cases {
        let (a, b) = (today(op, st, res, len, moved), fixed(op, st, res, len, moved));
        if a != want { bad_today += 1; }
        if b != want { bad_fixed += 1; }
        println!("{:<60} corect={:<5} azi={:<5}{} reparat={:<5}{}", name, want, a, if a == want { "" } else { " PICA" }, b, if b == want { "" } else { " PICA" });
    }
    println!("azi: {} gresite din {}; cu RO86-1: {} gresite", bad_today, cases.len(), bad_fixed);
    std::process::exit(if bad_fixed == 0 && bad_today > 0 { 0 } else { 1 });
}
