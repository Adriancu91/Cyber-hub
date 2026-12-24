//! Today's frame, `CEC2` (form: `laborator-tuf/releu/pagina/ecran.js`), so the page can be tried with an OS that does not
//! know the new one, and so the two can be put side by side on the same link.

pub fn frame(old: &[u32], new: &[u32], w: usize, h: usize, number: u32) -> Option<Vec<u8>> {
    let mut out = b"CEC2".to_vec();
    let put = |out: &mut Vec<u8>, v: usize| out.extend_from_slice(&(v as u32).to_le_bytes());
    [number as usize, w, h, 0].iter().for_each(|&v| put(&mut out, v));
    let mut tiles = 0;
    for ty in (0..h).step_by(64) {
        for tx in (0..w).step_by(64) {
            let (tw, th) = (64.min(w - tx), 64.min(h - ty));
            let row = |p: &'_ [u32], y: usize| p[y * w + tx..][..tw].to_vec();
            if !old.is_empty() && (ty..ty + th).all(|y| old[y * w + tx..][..tw] == new[y * w + tx..][..tw]) {
                continue;
            }
            tiles += 1;
            [tx, ty, tw, th].iter().for_each(|&v| put(&mut out, v));
            let px: Vec<u32> = (ty..ty + th).flat_map(|y| row(new, y)).collect();
            let runs: Vec<&[u32]> = px.chunk_by(|a, b| a == b).collect();
            if 4 + 6 * runs.len() < 4 * px.len() {
                out.push(1);
                put(&mut out, runs.len());
                for r in runs {
                    out.extend_from_slice(&(r.len() as u16).to_le_bytes());
                    put(&mut out, r[0] as usize);
                }
            } else {
                out.push(0);
                px.iter().for_each(|&p| put(&mut out, p as usize));
            }
        }
    }
    out[16..20].copy_from_slice(&(tiles as u32).to_le_bytes());
    (tiles > 0).then_some(out)
}
