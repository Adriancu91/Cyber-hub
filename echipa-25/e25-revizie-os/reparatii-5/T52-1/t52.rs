use cyber_js::{Engine, Host, Limits};
#[derive(Default)] struct Out(String);
impl Host for Out { fn print(&mut self, t: &str) { self.0.push_str(t); self.0.push('\n'); } }
fn run(src: &str) -> String {
    let mut e = Engine::new(Out::default(), Limits::default());
    if let Err(err) = e.eval_script(src, "t.js") { return format!("ERR {err:?}"); }
    e.host().0.trim_end().to_string()
}
#[test]
fn t52() {
    let h = "var own = (o, k) => Object.prototype.hasOwnProperty.call(o, k); ";
    let cases = [
        ("I", "var f = function g(){}; Object.setPrototypeOf(f, null); var o = Object.create(f); o.name = 'x'; o.length = 7; print(own(o,'name'), o.name, own(o,'length'), o.length)"),
        ("J", "'use strict'; var f = function g(){}; Object.setPrototypeOf(f, {}); var o = Object.create(f); try { o.name = 'x'; print('no throw', o.name) } catch (e) { print('TypeError') }"),
        ("K", "var f = function g(){}; Object.setPrototypeOf(f, null); Object.getOwnPropertyNames(f); var o = Object.create(f); o.name = 'x'; print(own(o,'name'), o.name)"),
        ("L", "var f = function g(){}; Object.setPrototypeOf(f, null); var o = Object.create(f); o.prototype = 1; print(own(o,'prototype'))"),
        ("M", "var f = function g(){}; Object.setPrototypeOf(f, null); var o = Object.create(f); o.arguments = 1; print(own(o,'arguments'), o.arguments)"),
        ("A", "var f = function g(){}; var o = Object.create(f); o.name = 'x'; print(own(o,'name'), o.name)"),
    ];
    for (n, c) in cases { println!("{} {}", n, run(&(String::from(h) + c))); }
}
