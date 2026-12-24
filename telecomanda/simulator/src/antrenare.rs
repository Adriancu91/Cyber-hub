//! A training for the test: a thread that does steps of real work on the processor and says how long each one lasted, as the
//! OS's training would. There is no GPU here; what a step costs on the real one is measured on the workstation.
//!
//! The file says what goes on, and may change at any time: `<1 or 0: it works> <milliseconds of a step> <harm>`; harm = by how
//! many thousandths a step that met a frame is made longer, on purpose.

use cyber_telecomanda_plafon::Guard;
use std::sync::Arc;
use std::sync::atomic::{AtomicU64, Ordering::Relaxed};
use std::sync::mpsc::{Receiver, channel};
use std::sync::OnceLock;
use std::time::{Duration, Instant};

/// Microseconds on the clock that only goes forward.
pub fn now() -> u64 {
    static START: OnceLock<Instant> = OnceLock::new();
    START.get_or_init(Instant::now).elapsed().as_micros() as u64
}

enum Told {
    Work(u64, bool),
    Step(u64, u64),
}

pub struct Training {
    from: Receiver<Told>,
    frames: Arc<AtomicU64>,
}

/// Arithmetic over 4 MiB, `n` times: more than the processor keeps nearest to it.
pub fn work(memory: &mut [u64], n: u32) {
    for _ in 0..n {
        let mut x = 1u64;
        for m in memory.iter_mut() {
            x = x.wrapping_mul(0x9E37_79B9_7F4A_7C15) ^ *m;
            *m = x.rotate_left(17);
        }
    }
    std::hint::black_box(memory);
}

/// How often [`work`] fits in a millisecond here.
pub fn speed(memory: &mut [u64]) -> f64 {
    let t = Instant::now();
    work(memory, 60);
    60.0 / (t.elapsed().as_secs_f64() * 1e3)
}

impl Training {
    pub fn start(file: String) -> Training {
        let (to, from) = channel();
        let frames = Arc::new(AtomicU64::new(0));
        let met = frames.clone();
        std::thread::spawn(move || {
            let mut memory = vec![7u64; 1 << 19];
            let speed = speed(&mut memory);
            let mut on = false;
            loop {
                let text = std::fs::read_to_string(&file).unwrap_or_default();
                let mut f = text.split_whitespace().map(|v| v.parse::<f64>().unwrap_or(0.0));
                let (now_on, ms, harm) = (f.next() == Some(1.0), f.next().unwrap_or(70.0), f.next().unwrap_or(0.0));
                if now_on != on {
                    on = now_on;
                    let _ = to.send(Told::Work(now(), on));
                }
                if !on {
                    std::thread::sleep(Duration::from_millis(20));
                    continue;
                }
                let (t, before) = (now(), met.load(Relaxed));
                work(&mut memory, (ms * speed) as u32);
                if met.load(Relaxed) != before {
                    std::thread::sleep(Duration::from_secs_f64((now() - t) as f64 * harm / 1e9));
                }
                let end = now();
                if to.send(Told::Step(end, end - t)).is_err() {
                    break;
                }
            }
        });
        Training { from, frames }
    }

    /// What happened since the last call goes to the guard.
    pub fn tell(&self, guard: &mut Guard) {
        for told in self.from.try_iter() {
            match told {
                Told::Work(at, on) => guard.work(at, on),
                Told::Step(end, long) => guard.step(end, long),
            }
        }
    }

    pub fn frame(&self) {
        self.frames.fetch_add(1, Relaxed);
    }
}
