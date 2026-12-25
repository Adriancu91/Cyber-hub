//! Stand-in: a small JSON reader with the names the binding uses. Numbers stay as text (compared as written).
#[derive(Debug, Clone, PartialEq)]
pub enum Value { Null, Bool(bool), Number(String), Str(String), Array(Vec<Value>), Object(Vec<(String, Value)>) }

#[derive(Debug, Clone, Copy)]
pub enum Kind { Bad }
#[derive(Debug)]
pub struct Error { pub kind: Kind, pub at: usize }

impl Value {
    pub fn get(&self, k: &str) -> Option<&Value> {
        match self { Value::Object(o) => o.iter().find(|(n, _)| n == k).map(|(_, v)| v), _ => None }
    }
    pub fn as_str(&self) -> Option<&str> { match self { Value::Str(s) => Some(s), _ => None } }
    pub fn as_i64(&self) -> Option<i64> { match self { Value::Number(n) => n.parse().ok(), _ => None } }
    pub fn as_array(&self) -> Option<&Vec<Value>> { match self { Value::Array(a) => Some(a), _ => None } }
}

struct P<'a> { b: &'a [u8], i: usize }

pub fn parse(s: &str) -> Result<Value, Error> {
    let mut p = P { b: s.as_bytes(), i: 0 };
    let v = p.value();
    p.space();
    match v { Some(v) if p.i == p.b.len() => Ok(v), _ => Err(Error { kind: Kind::Bad, at: p.i }) }
}

impl P<'_> {
    fn space(&mut self) { while self.b.get(self.i).is_some_and(|c| b" \t\r\n".contains(c)) { self.i += 1 } }
    fn eat(&mut self, c: u8) -> Option<()> {
        self.space();
        (self.b.get(self.i) == Some(&c)).then(|| self.i += 1)
    }
    fn word(&mut self, w: &str, v: Value) -> Option<Value> {
        self.b[self.i..].starts_with(w.as_bytes()).then(|| { self.i += w.len(); v })
    }
    fn value(&mut self) -> Option<Value> {
        self.space();
        match *self.b.get(self.i)? {
            b'{' => {
                self.i += 1;
                let mut o = Vec::new();
                if self.eat(b'}').is_some() { return Some(Value::Object(o)); }
                loop {
                    self.space();
                    let k = self.string()?;
                    self.eat(b':')?;
                    o.push((k, self.value()?));
                    if self.eat(b',').is_none() { self.eat(b'}')?; return Some(Value::Object(o)); }
                }
            }
            b'[' => {
                self.i += 1;
                let mut a = Vec::new();
                if self.eat(b']').is_some() { return Some(Value::Array(a)); }
                loop {
                    a.push(self.value()?);
                    if self.eat(b',').is_none() { self.eat(b']')?; return Some(Value::Array(a)); }
                }
            }
            b'"' => self.string().map(Value::Str),
            b't' => self.word("true", Value::Bool(true)),
            b'f' => self.word("false", Value::Bool(false)),
            b'n' => self.word("null", Value::Null),
            _ => {
                let from = self.i;
                while self.b.get(self.i).is_some_and(|c| b"+-.eE0123456789".contains(c)) { self.i += 1 }
                (self.i > from).then(|| Value::Number(String::from_utf8_lossy(&self.b[from..self.i]).into()))
            }
        }
    }
    fn hex4(&mut self) -> Option<u32> {
        let h = std::str::from_utf8(self.b.get(self.i..self.i + 4)?).ok()?;
        self.i += 4;
        u32::from_str_radix(h, 16).ok()
    }
    fn string(&mut self) -> Option<String> {
        self.eat(b'"')?;
        let mut out = Vec::new();
        loop {
            let c = *self.b.get(self.i)?;
            self.i += 1;
            match c {
                b'"' => return String::from_utf8(out).ok(),
                b'\\' => {
                    let e = *self.b.get(self.i)?;
                    self.i += 1;
                    let ch = match e {
                        b'n' => '\n', b't' => '\t', b'r' => '\r', b'b' => '\u{8}', b'f' => '\u{c}',
                        b'u' => {
                            let mut u = self.hex4()?;
                            if (0xD800..0xDC00).contains(&u) {
                                self.i += 2;
                                u = 0x10000 + ((u - 0xD800) << 10) + (self.hex4()?.checked_sub(0xDC00)?);
                            }
                            char::from_u32(u)?
                        }
                        e => e as char,
                    };
                    out.extend_from_slice(ch.encode_utf8(&mut [0; 4]).as_bytes());
                }
                c => out.push(c),
            }
        }
    }
}
