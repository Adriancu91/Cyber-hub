//! Small programs run end to end: the printed output must match.

use cyber_js::{Engine, Host, JsError, Limits};

#[derive(Default)]
struct Out(String);
impl Host for Out {
    fn print(&mut self, t: &str) {
        self.0.push_str(t);
        self.0.push('\n');
    }
}

fn run(src: &str) -> String {
    let mut e = Engine::new(Out::default(), Limits::default());
    if let Err(err) = e.eval_script(src, "t.js") {
        return format!("ERR {err:?}");
    }
    e.host().0.trim_end().to_string()
}

#[test]
fn arithmetic_and_strings() {
    assert_eq!(run("print(1 + 2 * 3, '5' * 2, 'a' + 1, 7 % 3, 2 ** 10)"), "7 10 a1 1 1024");
    assert_eq!(run("print(0.1 + 0.2, 1e21, 123456789012, -0)"), "0.30000000000000004 1e+21 123456789012 0");
}

#[test]
fn functions_closures_and_this() {
    assert_eq!(run("function mk(){ var n = 0; return function(){ return ++n; }; } var c = mk(); c(); print(c())"), "2");
    assert_eq!(run("var o = { v: 3, f() { return this.v; } }; print(o.f(), (() => typeof this)())"), "3 object");
}

#[test]
fn exceptions_and_finally() {
    assert_eq!(run("var s = ''; try { try { throw 1 } finally { s += 'f' } } catch (e) { s += e } print(s)"), "f1");
    assert_eq!(run("function f(){ try { return 1 } finally { print('fin') } } print(f())"), "fin\n1");
    assert_eq!(run("var n = 0; do { try { n++; break; } finally { continue; } } while (n < 2); print(n)"), "2");
}

#[test]
fn destructuring_and_loops() {
    assert_eq!(run("var [a, , b = 4, ...r] = [1, 2, undefined, 5, 6]; print(a, b, r.length)"), "1 4 2");
    assert_eq!(run("var {x, y: {z} = {z: 9}, ...rest} = {x: 1, q: 2}; print(x, z, rest.q)"), "1 9 2");
    assert_eq!(run("var fs = []; for (let i = 0; i < 3; i++) fs.push(() => i); print(fs.map(f => f()).join())"), "0,1,2");
    assert_eq!(run("var s = ''; for (const k in {a: 1, b: 2}) s += k; for (const v of [3, 4]) s += v; print(s)"), "ab34");
}

#[test]
fn errors_are_clean() {
    match Engine::new(Out::default(), Limits::default()).eval_script("null.x", "t.js") {
        Err(JsError::Thrown { name, .. }) => assert_eq!(name, "TypeError"),
        other => panic!("{other:?}"),
    }
    let limits = Limits { max_steps: 10_000, ..Limits::default() };
    assert_eq!(Engine::new(Out::default(), limits).eval_script("for(;;){}", "t.js"), Err(JsError::StepBudget));
    match Engine::new(Out::default(), Limits::default()).eval_script("function f(){ return f() } f()", "t.js") {
        Err(JsError::Thrown { name, .. }) => assert_eq!(name, "RangeError"),
        other => panic!("{other:?}"),
    }
}
