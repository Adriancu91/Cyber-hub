pub const ASK_Q: &str = "Intrebare: ";

pub const ASK_A: &str = "Raspuns: ";

pub fn save(path: &str, data: &[u8]) -> Result<(), String> {
    let _ = cyber_user::remove(path);
    let r = cyber_user::create(path, false);
    if r < 0 {
        return Err(alloc::format!("{}: {}", path, cyber_user::error_text(r)));
    }
    let fd = cyber_user::open(path);
    if fd < 0 {
        return Err(alloc::format!("{}: {}", path, cyber_user::error_text(fd)));
    }
    let w = cyber_user::write(fd as u64, data);
    cyber_user::close(fd);
    if w != data.len() as i64 { Err(alloc::format!("{}: scriere incompleta", path)) } else { Ok(()) }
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
    let mut turns = Vec::new();
    let mut q: Option<String> = None;
    for line in text.lines() {
        if let Some(x) = line.strip_prefix(ASK_Q) {
            q = Some(x.trim().into());
        } else if let (Some(x), Some(qq)) = (line.strip_prefix(ASK_A), q.take()) {
            turns.push((qq, String::from(x.trim())));
        }
    }
    turns
}
