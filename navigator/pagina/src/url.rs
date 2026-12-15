//! Addresses: only what loading scripts and `href` need now (the whole `URL` class comes with lot B4).

use alloc::format;
use alloc::string::{String, ToString};
use alloc::vec::Vec;

/// (scheme, "//host" or "", path, rest = "?query#fragment")
fn split(u: &str) -> Option<(&str, &str, &str, &str)> {
    let i = u.find(':')?;
    let scheme = &u[..i];
    if !scheme.starts_with(|c: char| c.is_ascii_alphabetic()) || !scheme.chars().all(|c| c.is_ascii_alphanumeric() || "+-.".contains(c)) {
        return None;
    }
    let rest = &u[i + 1..];
    let (auth, tail) = match rest.strip_prefix("//") {
        Some(r) => rest.split_at(r.find(['/', '?', '#']).unwrap_or(r.len()) + 2),
        None => ("", rest),
    };
    let e = tail.find(['?', '#']).unwrap_or(tail.len());
    Some((scheme, auth, &tail[..e], &tail[e..]))
}

/// `r` made absolute against `base`; `None` = not a valid address.
pub fn resolve(r: &str, base: &str) -> Option<String> {
    let r: String = r.trim_matches(|c: char| c <= ' ').chars().filter(|c| !matches!(c, '\t' | '\n' | '\r')).collect();
    let r = r.as_str();
    if let Some((scheme, auth, path, rest)) = split(r) {
        if auth.is_empty() {
            return Some(format!("{}:{path}{}", scheme.to_ascii_lowercase(), encode(rest)));
        }
        let path = normalize(if path.is_empty() { "/" } else { path });
        return Some(format!("{}:{}{}{}", scheme.to_ascii_lowercase(), auth.to_ascii_lowercase(), encode(&path), encode(rest)));
    }
    let (scheme, auth, path, rest) = split(base)?;
    if auth.is_empty() {
        // "about:blank" and the like can only take a fragment.
        return r.starts_with('#').then(|| format!("{scheme}:{path}{}{}", rest.split('#').next().unwrap_or(""), encode(r)));
    }
    if r.starts_with("//") {
        return resolve(&format!("{scheme}:{r}"), base);
    }
    if r.is_empty() {
        return Some(format!("{scheme}:{auth}{path}{}", rest.split('#').next().unwrap_or("")));
    }
    if r.starts_with('#') {
        return Some(format!("{scheme}:{auth}{path}{}{}", rest.split('#').next().unwrap_or(""), encode(r)));
    }
    if r.starts_with('?') {
        return Some(format!("{scheme}:{auth}{path}{}", encode(r)));
    }
    let e = r.find(['?', '#']).unwrap_or(r.len());
    let p = &r[..e];
    let full = if p.starts_with('/') { p.to_string() } else { format!("{}/{p}", &path[..path.rfind('/').unwrap_or(0)]) };
    Some(format!("{scheme}:{auth}{}{}", encode(&normalize(&full)), encode(&r[e..])))
}

/// Takes `.` and `..` out of a path.
fn normalize(p: &str) -> String {
    let mut out: Vec<&str> = Vec::new();
    let parts: Vec<&str> = p.split('/').skip(1).collect();
    for (i, s) in parts.iter().enumerate() {
        let last = i + 1 == parts.len();
        match *s {
            "." => {
                if last {
                    out.push("");
                }
            }
            ".." => {
                out.pop();
                if last {
                    out.push("");
                }
            }
            s => out.push(s),
        }
    }
    format!("/{}", out.join("/"))
}

fn encode(s: &str) -> String {
    let mut out = String::with_capacity(s.len());
    for c in s.chars() {
        if matches!(c, ' ' | '"' | '<' | '>' | '`') || c as u32 > 0x7e || (c as u32) < 0x20 {
            let mut b = [0; 4];
            for x in c.encode_utf8(&mut b).bytes() {
                out.push_str(&format!("%{x:02X}"));
            }
        } else {
            out.push(c);
        }
    }
    out
}
