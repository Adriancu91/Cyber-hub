// COPIE scoasa de program (nu de mana) din depozitul OS, pentru proba pe procesor. Nu se editeaza.
// Sursa: kernel/src/shell/antrenare_reteta.rs la main e34476c.
pub fn comanda_windows(json: &str) -> Result<&str, String> {
    let key = "\"comanda_windows\"";
    let at = json.find(key).ok_or_else(|| String::from("reteta.json: lipseste comanda_windows"))?;
    let rest = json[at + key.len()..].trim_start();
    let rest = rest.strip_prefix(':').ok_or_else(|| String::from("reteta.json: comanda_windows fara ':'"))?.trim_start();
    let rest = rest.strip_prefix('"').ok_or_else(|| String::from("reteta.json: comanda_windows nu e text"))?;
    let end = rest.find('"').ok_or_else(|| String::from("reteta.json: comanda_windows neterminata"))?;
    let cmd = &rest[..end];
    if cmd.contains('\\') {
        return Err(String::from("reteta.json: comanda_windows are caractere scapate (\\); refuz"));
    }
    Ok(cmd)
}
