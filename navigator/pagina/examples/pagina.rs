//! Opens an HTML file with its scripts and prints what they log: `cargo run --release --example pagina -- file.html`.
//! `FONT=file.ttf` gives letters to `<canvas>` (for the usual families). `INTRARE=1`: the boxes have places, and the page may press keys itself
//! (`__intrare.key('down', 'a', 'KeyA')`), to try editors and menus. `URL=http://…`: where the page says it is (it brings nothing from there: all it needs is in the file, pictures too). `AUDE=1`: at the end, the page as a reader for the blind gets it.
#[path = "comun/inflate.rs"]
mod inflate;
#[path = "comun/litere.rs"]
mod litere;
#[path = "comun/png.rs"]
mod png;

use cyber_pagina::arbore::Arbore;
use cyber_pagina::{Limits, Page};

fn now() -> f64 {
    std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).map_or(0.0, |d| d.as_secs_f64() * 1000.0)
}

fn main() {
    let run = || {
        let file = std::env::args().nth(1).expect("an HTML file");
        let text = std::fs::read_to_string(&file).expect("readable");
        let mut tree = Arbore::new(true);
        tree.world.url = std::env::var("URL").unwrap_or_else(|_| format!("file://{}", std::fs::canonicalize(&file).unwrap().display()));
        tree.world.now_ms = Some(now);
        tree.world.styled = std::env::var_os("NUD").is_none();
        let input = std::env::var_os("INTRARE").is_some();
        tree.world.laid = input;
        tree.world.all = std::env::var_os("URL").is_some();
        tree.world.decode = Some(png::decode);
        tree.world.load = Some(|u| {
            let body = std::fs::read_to_string(u.strip_prefix("file://")?).ok()?;
            Some(cyber_pagina::Resource { url: String::new(), content_type: if u.ends_with(".xml") { "application/xml" } else { "text/html" }.into(), body })
        });
        if let Some(b) = std::env::var("FONT").ok().and_then(|f| std::fs::read(f).ok()) {
            for (i, family) in ["sans-serif", "arial", "helvetica", "serif", "monospace"].iter().enumerate() {
                litere::add(u32::MAX - i as u32, family, &b);
            }
            tree.world.letters = Some(cyber_pagina::arbore::Letters { add: litere::add, drop: litere::drop, shape: litere::shape });
        }
        tree.open(&text);
        let mut cache = None;
        let t = std::time::Instant::now();
        if std::env::var("AGAIN").is_ok() {
            let _ = Page::with_prelude(Arbore::new(true), Limits::default(), &mut cache);
            eprintln!("first page: {:?}", t.elapsed());
        }
        let t = std::time::Instant::now();
        let limits = Limits { max_steps: 10_000_000_000, ..Limits::default() };
        let mut page = match Page::with_prelude(tree, limits, &mut cache) {
            Ok(p) => p,
            Err(e) => return println!("prelude: {e:?}"),
        };
        eprintln!("prelude: {:?}", t.elapsed());
        if input {
            page.enable_test_input();
        }
        page.load();
        let mut drawn = None;
        while let Some(ms) = page.next_timer() {
            // (A frame is drawn after the page has changed, as on a screen of 60 Hz.)
            let changed = drawn != Some(page.page().version()) && page.may_paint();
            std::thread::sleep(std::time::Duration::from_secs_f64((if changed { ms.min(16.0) } else { ms }) / 1000.0));
            if changed {
                let q = std::time::Instant::now(); page.before_paint(); if q.elapsed().as_millis() > 30 { eprintln!("before_paint {:?}", q.elapsed()); }
                let q = std::time::Instant::now(); page.painted(true); if q.elapsed().as_millis() > 30 { eprintln!("painted {:?}", q.elapsed()); }
                drawn = Some(page.page().version());
            }
            let q = std::time::Instant::now(); page.run_timer(); if q.elapsed().as_millis() > 30 { eprintln!("timer {:?}", q.elapsed()); }
            for r in std::mem::take(&mut page.page_mut().world.requests) {
                page.response(r.id, Err("nothing is brought here".into()));
            }
            for l in page.page_mut().world.lines.drain(..) {
                println!("{l}");
            }
        }
        for l in page.page_mut().world.lines.drain(..) {
            println!("{l}");
        }
        eprintln!("all: {:?}", t.elapsed());
        if std::env::var_os("AUDE").is_some() {
            let t = std::time::Instant::now();
            let l = page.heard(None, true);
            eprintln!("heard: {} in {:?}", l.len(), t.elapsed());
            let mut deep = std::collections::HashMap::new();
            for h in l {
                let d = h.parent.and_then(|p| deep.get(&p)).map_or(0, |d| d + 1);
                deep.insert(h.node, d);
                println!("{}{} {:?} {:?} {:?}", "  ".repeat(d), h.role, h.name, h.description, h.states);
            }
        }
    };
    std::thread::Builder::new().stack_size(256 << 20).spawn(run).unwrap().join().unwrap();
}
