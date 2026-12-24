// R12-1 (e25-revizie-os): the list's rule for `--scara-513 S` (`scale_513_ok`, the repair) against the library's
// `nefinit::probe_scale`, for every S a row could carry; and the reason today's verifier stops (the kernel's
// ciclu.rs calls the library, which the host copy of the list does not have). SIMULARE on the CPU.
fn scale_513_ok(x: u32) -> bool {
    x.is_power_of_two() && (1024..=16384).contains(&x)
}

fn main() {
    let mut diff = 0u32;
    let mut ok = Vec::new();
    for x in 0..=1_000_000u32 {
        let lib = nvidia_ga104::nefinit::probe_scale(x as f32).is_ok();
        if lib != scale_513_ok(x) {
            diff += 1;
        }
        if lib {
            ok.push(x);
        }
    }
    println!("S primite de biblioteca (0 ... 1 000 000): {:?}", ok);
    println!("diferente intre scale_513_ok si probe_scale: {}", diff);
    println!("{}", if diff == 0 && ok == [1024, 2048, 4096, 8192, 16384] { "R12-1: ACEEASI REGULA" } else { "R12-1: DIFERA" });
}
