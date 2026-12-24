//! Pe calculatorul-gazdă: lista de cuvinte tăiată de `ec1_date::relevant_rows` dă aceeași notă „limbă curată” ca lista
//! întreagă, pe liste și răspunsuri la întâmplare (generator propriu, sămânță fixă).
extern crate alloc;

#[path = "../../../user/src/ec1_date.rs"]
pub mod ec1_date;

#[cfg(test)]
mod teste {
    use super::ec1_date::*;
    use note_ec1::{Cunoscute, PerecheR1, noteaza_r1};

    struct Rng(u64);
    impl Rng {
        fn n(&mut self, m: usize) -> usize {
            self.0 = self.0.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407);
            (self.0 >> 33) as usize % m
        }
        fn cuvant(&mut self) -> String {
            const L: &[char] = &['a', 'ă', 'â', 'i', 'î', 's', 'ș', 't', 'ț', 'A', 'Ă', 'Ș', 'é', 'É', '-', '\''];
            (0..1 + self.n(4)).map(|_| L[self.n(L.len())]).collect()
        }
    }

    #[test]
    fn lista_taiata_da_aceeasi_nota() {
        let mut r = Rng(2512);
        let (mut curate, mut note, mut scoase) = (0, 0, 0);
        for _ in 0..300 {
            let sep = ["\n", "\r\n", "\r", "\u{85}", "\u{2028}"][r.n(5)];
            let randuri: Vec<String> = (0..400)
                .map(|_| {
                    let c = r.cuvant();
                    match r.n(8) {
                        0 => c.to_lowercase(),
                        1 => String::new(),
                        _ => format!("{}\t{}", if r.n(9) == 0 { c } else { c.to_lowercase() }, [1, 2, 5, 40, 100, 1000][r.n(6)]),
                    }
                })
                .collect();
            let lista = randuri.join(sep);
            let spus: Vec<String> = (0..20)
                .map(|_| (0..2 + r.n(6)).map(|_| r.cuvant()).collect::<Vec<_>>().join([" ", ", ", "."][r.n(3)]))
                .collect();
            let perechi: Vec<PerecheR1> = (0..spus.len())
                .map(|i| PerecheR1 { id: i.to_string(), fel: "text".into(), raspuns: "a b".into(), cheie: vec!["a".into()], ..Default::default() })
                .collect();
            let taiata = relevant_rows(&lista, &spus).unwrap();
            scoase += note_ec1::n5::splitlines(&lista).len() - note_ec1::n5::splitlines(&taiata).len();
            let nota = |l: &str| {
                noteaza_r1(&perechi, |id| Some(spus[id.parse::<usize>().unwrap()].as_str()), &Cunoscute::din_lista(l).unwrap(), &Default::default()).unwrap()
            };
            let (a, b) = (nota(&lista), nota(&taiata));
            assert_eq!(a, b);
            note += a.note.len();
            curate += a.note.iter().filter(|x| x.limba_curata).count();
        }
        println!("{note} note, {curate} cu limba curata, {scoase} randuri scoase din liste");
        assert!(curate > 100 && note - curate > 100 && scoase > 1000);
    }

    #[test]
    fn numarul_gresit_refuza_lista_chiar_pe_un_rand_scos() {
        assert!(relevant_rows("ana\t5\nzzz\tx\n", &["ana".into()]).is_err());
        assert_eq!(relevant_rows("ana\t5\nzzz\t7\nană\t9", &["Ana are".into()]).unwrap(), "ana\t5\nană\t9\n");
    }

    #[test]
    fn cuvant_mai_lung_decat_cheia_ramane() {
        let lung = "ab".repeat(50);
        let lista = format!("{lung}\t3\nzz\t1\n");
        assert_eq!(relevant_rows(&lista, &[format!("x {lung} y")]).unwrap(), format!("{lung}\t3\n"));
    }
}
