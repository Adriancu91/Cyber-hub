pub const ASK_Q: &str = "Intrebare: ";

pub const ASK_A: &str = "Raspuns: ";

pub const OUT_Q: &str = "Întrebare: ";

pub const OUT_A: &str = "Răspuns: ";

pub const OUT_MAX: usize = 10_000;

pub const WRITE_MAX: usize = 64 * 1024;

pub fn append(path: &str, data: &[u8]) -> Result<(), String> {
    if cyber_user::stat(path) == cyber_user::E_NOT_FOUND {
        let r = cyber_user::create(path, false);
        if r < 0 {
            return Err(alloc::format!("{}: {}", path, cyber_user::error_text(r)));
        }
    }
    let fd = cyber_user::open(path);
    if fd < 0 {
        return Err(alloc::format!("{}: {}", path, cyber_user::error_text(fd)));
    }
    let mut end = cyber_user::seek(fd, 0, 2);
    let mut cut = false;
    if end > 0 {
        let mut last = [0u8; 1];
        cut = cyber_user::seek(fd, end - 1, 0) >= 0 && cyber_user::read(fd, &mut last) == 1 && last[0] != b'\n';
        end = cyber_user::seek(fd, 0, 2);
    }
    if end < 0 {
        cyber_user::close(fd);
        return Err(alloc::format!("{}: {}", path, cyber_user::error_text(end)));
    }
    if cut && cyber_user::write(fd as u64, b"\n\n") != 2 {
        cyber_user::close(fd);
        return Err(alloc::format!("{}: scriere incompleta", path));
    }
    // RO56-2 (hub `echipa-25/e25-revizie-os/RUNDA-5.md`): the kernel takes at most `WRITE_MAX` bytes in one `write`
    // (bigger = refused whole), so the data goes in pieces; a piece written short stops here.
    let mut w = 0usize;
    for piece in data.chunks(WRITE_MAX) {
        let r = cyber_user::write(fd as u64, piece);
        w += r.max(0) as usize;
        if r != piece.len() as i64 {
            break;
        }
    }
    cyber_user::close(fd);
    let synced = cyber_user::sync(path);
    if w != data.len() {
        return Err(alloc::format!("{}: scriere incompleta ({} din {} octeti)", path, w, data.len()));
    }
    if synced < 0 {
        return Err(alloc::format!("{}: scris, dar nesincronizat: {}", path, cyber_user::error_text(synced)));
    }
    Ok(())
}

pub fn write_new(path: &str, data: &[u8]) -> Result<(), String> {
    let r = cyber_user::create(path, false);
    if r < 0 {
        return Err(alloc::format!("{}: {}", path, cyber_user::error_text(r)));
    }
    append(path, data)
}

pub fn read_text(path: &str) -> String {
    let size = cyber_user::stat(path);
    if size <= 0 {
        return String::new();
    }
    let fd = cyber_user::open(path);
    if fd < 0 {
        return String::new();
    }
    let mut buf = alloc::vec![0u8; size as usize];
    let mut at = 0;
    while at < buf.len() {
        let n = cyber_user::read(fd, &mut buf[at..]);
        if n <= 0 {
            break;
        }
        at += n as usize;
    }
    cyber_user::close(fd);
    buf.truncate(at);
    String::from_utf8_lossy(&buf).into_owned()
}

pub fn history_turns(text: &str) -> Vec<(String, String)> {
    let mut turns: Vec<(String, String)> = Vec::new();
    let mut q: Option<String> = None;
    let mut open = false; // the newest answer can still get lines
    for line in text.lines() {
        if let Some(x) = line.strip_prefix(ASK_Q) {
            q = Some(x.trim().into());
            open = false;
        } else if let (Some(x), Some(qq)) = (line.strip_prefix(ASK_A), q.take()) {
            turns.push((qq, String::from(x.trim())));
            open = true;
        } else if line.trim().is_empty() || line.starts_with(ASK_A) {
            open = false;
        } else if let (true, Some(last)) = (open, turns.last_mut()) {
            last.1.push('\n');
            last.1 += line.trim();
        }
    }
    turns
}

pub fn export_text(turns: &[(String, String)]) -> String {
    let mut s = String::new();
    for (i, (q, a)) in turns.iter().enumerate() {
        if i > 0 {
            s.push('\n');
        }
        s += &alloc::format!("{}{}\n{}\n", OUT_Q, q, alloc::format!("{}{}", OUT_A, a).trim_end());
    }
    s
}

pub fn answer_text(raw: &str, lines: usize) -> String {
    let mut kept: Vec<&str> = Vec::new();
    for line in raw.trim_start().lines() {
        let line = line.trim();
        let new_exchange = is_label(line);
        if kept.len() == lines.max(1) || (!kept.is_empty() && (line.is_empty() || new_exchange)) {
            break;
        }
        kept.push(line);
    }
    // C215-4 (hub `echipa-25/e25-revizie-os/CHAT-KRONOS.md`): an answer cut at the budget inside a letter of two bytes
    // ends in U+FFFD after decoding; that half letter is not shown and not saved.
    String::from(kept.join("\n").trim_end_matches('\u{FFFD}').trim_end())
}

pub fn is_label(line: &str) -> bool {
    let low: String = line.trim_start().chars().flat_map(char::to_lowercase).map(|c| match c {
        'î' => 'i',
        'ă' => 'a',
        c => c,
    }).collect();
    ["intrebare", "raspuns"].iter().any(|w| low.strip_prefix(w).is_some_and(|r| r.trim_start().starts_with(':')))
}
