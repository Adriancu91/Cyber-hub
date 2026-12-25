// e25-revizie-motor, sesiunea 30 (2026-12-25): proba E25-GG pe codul Cyber-GPU `a35449e`. Cod scris de noi.
// Se lipește la capătul lui `crates/nvidia-ga104/tests/sim_c210_nefinit.rs` (folosește `Rig`, `flat`, `put`, `S`, `N` de acolo)
// și se rulează local: `cargo test -p nvidia-ga104 --test sim_c210_nefinit e25_gg -- --nocapture`. Nu se trimite în depozitul lor.
// Ce probează: cuvântul 1/(S·n) de la `res + 16` urmează și DUBLAREA lui S (creșterea înapoi după `grow_after` pași buni),
// nu doar înjumătățirea din T519 G2 / G3. Predicția: `PREDICTIE-GARDA-GR.md` (scrisă înainte).
#[test]
fn e25_gg_word_follows_the_doubling() {
    let (hi, lo) = (2.0 * S, S);
    let plant = (1, true, flat("straturi.0.atentie.in_proj_bias", 3), f32::NAN);
    // the witness: the same S per step (lo, lo, hi, hi), no guard, the word written before every step
    let mut wit = Rig::new();
    let wn: Vec<f32> = [(0, lo), (1, lo), (2, hi), (3, hi)]
        .iter()
        .map(|&(k, s)| wit.step(k, k as u32 + 1, s, None).norm)
        .collect();
    let nw = wit.cp.mem.read_f32s(wit.one.w, wit.one.n_params).unwrap();
    for on_doubling in [true, false] {
        let tag = if on_doubling { "GG-a" } else { "GG-b" };
        let mut r = Rig::once();
        let mut word = nefinit::InvScaleWord::new();
        let mut guard = ScaleGuard::new(hi, lo, 2, 4).unwrap();
        let (mut k, mut attempts, mut last_redo) = (0usize, 0usize, false);
        let mut scales = Vec::new();
        let mut norms = Vec::new();
        let mut refused_at: Option<usize> = None;
        while k < 4 {
            let s = guard.s;
            if on_doubling || attempts == 0 || last_redo {
                if let Some(set) = word.to_write(&r.acc, &r.one, s).unwrap() {
                    put(&mut r.cp, set);
                    word.confirm(&r.acc, r.word(), s).unwrap();
                }
                word.require(s).unwrap();
            } else if word.require(s).is_err() && refused_at.is_none() {
                refused_at = Some(k);
            }
            let p = if attempts == 0 { Some(plant) } else { None };
            let st = r.step_planted(k, k as u32 + 1, s, Some(&mut guard), p);
            attempts += 1;
            scales.push(s);
            last_redo = !st.applied;
            if st.applied {
                norms.push(st.norm);
                k += 1;
            }
        }
        let rw = r.cp.mem.read_f32s(r.one.w, r.one.n_params).unwrap();
        let differ = rw.iter().zip(&nw).filter(|(a, b)| a.to_bits() != b.to_bits()).count();
        let same_state = r.state() == wit.state();
        let same_norms = norms.iter().zip(&wn).all(|(a, b)| a.to_bits() == b.to_bits());
        eprintln!(
            "E25 {tag}: S pe incercari {scales:?}; cuvantul scris de {} ori; require refuza la pasul {refused_at:?}; w, m, v la bit cu martorul: {same_state} ({differ} din {} valori w diferite); normele la bit: {same_norms} (SIMULARE, NaN PLANTAT)",
            word.writes,
            rw.len()
        );
        assert_eq!(scales, vec![hi, lo, lo, hi, hi], "{tag}: sirul lui S");
        if on_doubling {
            assert!(same_state, "GG-a: w, m, v la bit");
            assert_eq!(word.writes, 3, "GG-a: trei scrieri");
        } else {
            assert_eq!(refused_at, Some(2), "GG-b: require refuza la dublare");
            assert!(differ > rw.len() / 2, "GG-b: w diferit");
            assert!(same_norms, "GG-b: normele la fel");
        }
    }
}
