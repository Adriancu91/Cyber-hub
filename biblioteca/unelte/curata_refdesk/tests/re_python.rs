// Generat de `gen/teste_re.py` (Python). Nu se scrie de mana.
use curata_refdesk::re::{Re, I, M, S};
use curata_refdesk::unescape;
#[allow(unused_imports)]
use curata_refdesk::re;
fn sub(p: &str, f: u8, r: &str, t: &str) -> String { let v: Vec<char> = t.chars().collect(); Re::cu(p, f).inlocuieste(&v, r).into_iter().collect() }
#[test]
fn sub_ca_python() {
    let _ = (I, M, S);
    assert_eq!(sub("\u{5C}[\u{5C}[(?:[^\u{5C}]|]*\u{5C}|)?([^\u{5C}]]*)\u{5C}]\u{5C}]", 0, "\u{5C}1", "See [[Paris|the city]] and [[London]]; [[a|b|c]] x"), "See the city and London; b|c x");
    assert_eq!(sub("<!--.*?-->", S, "", "a<!-- x\u{A}y -->b<!--z-->c"), "abc");
    assert_eq!(sub("(?m)^==([^=].*?)==\u{5C}s*$", 0, "<\u{5C}1>", "x\u{A}== A ==\u{A}\u{A}body\u{A}==B==  \u{A}=== C ===\u{A}"), "x\u{A}< A >\u{A}body\u{A}<B>\u{A}=== C ===\u{A}");
    assert_eq!(sub("(?m)([ \u{5C}t]*(--+|\u{2014}|\u{2013}|\u{2190}|\u{2192}|\u{A6}|\u{5C}+|\u{5C}(|\u{5C}x01))+[ \u{5C}t]*$", 0, "", "text --\u{A}more \u{2190} \u{2192} \u{A}ok (\u{A}keep - x\u{A}"), "text\u{A}more\u{A}ok\u{A}keep - x\u{A}");
    assert_eq!(sub("'''?", 0, "", "'''bold''' and ''it'' and 'q'"), "bold and it and 'q'");
    assert_eq!(sub("\u{5C}b(?:\u{5C}d{1,3}\u{5C}.){3}\u{5C}d{1,3}\u{5C}b", 0, "IP", "from 192.168.0.1, not 1.2.3.4.5 or 999.1.1"), "from IP, not IP.5 or 999.1.1");
    assert_eq!(sub("\u{5C}b(?:[0-9A-Fa-f]{1,4}:){4,7}[0-9A-Fa-f]{1,4}\u{5C}b", 0, "IP6", "2001:db8:0:0:1:2 and 1:2:3"), "IP6 and 1:2:3");
    assert_eq!(sub("(?m)^(.*?\u{5C}S)[ \u{5C}t]+[-\u{2013}\u{2014}]{1,2}[ \u{5C}t]?([A-Z][\u{5C}w\u{5C}'\u{2019}.-]{1,25}(?: [A-Z][\u{5C}w\u{5C}'\u{2019}.-]{1,25})?)\u{5C}.?[ \u{5C}t]*$", 0, "\u{5C}1|\u{5C}2", "I think it works fine here. \u{2013} Jane Doe\u{A}short - Bob\u{A}no sign here\u{A}"), "I think it works fine here.|Jane Doe\u{A}short|Bob\u{A}no sign here\u{A}");
    assert_eq!(sub("</?(?:span|div|b|small)\u{5C}b[^>]*>", I, "", "<SPAN class=x>a</span> <b>b</B> <bold> a < b"), "a b <bold> a < b");
    assert_eq!(sub("(Anonymous|anon)", I, "_", "ANONYMOUS anon Anonymity"), "_ _ _ymity");
    assert_eq!(sub("\u{5C}bsays\u{5C}s*:\u{5C}s*$", I, "#", "He SAYS : \u{A}she says:"), "He SAYS : \u{A}she #");
    assert_eq!(sub("x*", 0, "-", "abxd"), "-a-b--d-");
    assert_eq!(sub("a|ab|abc", 0, "#", "abcab"), "#bc#b");
    assert_eq!(sub("\u{5C}d+", 0, "#", "\u{663}\u{664} and 12 and \u{B2}"), "# and # and \u{B2}");
    assert_eq!(sub("\u{5C}w+", 0, "#", "na\u{EF}ve caf\u{E9}_1 \u{DF}\u{2014}x"), "# # #\u{2014}#");
    assert_eq!(sub("\u{5C}s+", 0, "_", "a\u{A0}b\u{2003}c\u{200B}d\u{1C}e"), "a_b_c\u{200B}d_e");
    assert_eq!(sub("[.!?](\u{5C}s|$)", 0, "#", "One. Two!Three? End."), "One#Two!Three#End#");
    assert_eq!(sub(".{0,3}x", 0, "#", "aaaaax"), "aa#");
    assert_eq!(sub("a{2}", 0, "#", "aaaaa"), "##a");
    assert_eq!(sub("\u{5C}[?https?://\u{5C}S+", 0, "\u{1}", "see [http://a.b/c?d x] and https://e.f"), "see \u{1} x] and \u{1}");
    assert_eq!(sub("(?:[ \u{5C}t]*\u{5C}x01)+[ \u{5C}t]*([,.;:!?])", 0, "\u{5C}1", "word \u{1} \u{1} , next\u{1}."), "word, next.");
    assert_eq!(sub("\u{5C}bk\u{5C}b", I, "#", "K \u{212A} k"), "# # #");
    assert_eq!(sub("(a)|b", 0, "[\u{5C}1]", "ab"), "[a][]");
    assert_eq!(sub("(?m)$", 0, "#", "a\u{A}b\u{A}"), "a#\u{A}b#\u{A}#");
    assert_eq!(sub("$", 0, "#", "a\u{A}b\u{A}"), "a\u{A}b#\u{A}#");
    assert_eq!(sub("^", 0, "#", "a\u{A}b"), "#a\u{A}b");
}
#[test]
fn fullmatch_ca_python() {
    assert_eq!(Re::cu("(Anonymous|anon)[ ,.]*.*\u{5C}d{4}.*", I).tot(&"anon, 12 May 2009".chars().collect::<Vec<_>>()), true);
    assert_eq!(Re::cu("(Anonymous|anon)[ ,.]*.*\u{5C}d{4}.*", I).tot(&"anonymous".chars().collect::<Vec<_>>()), false);
    assert_eq!(Re::cu("[\u{22}\u{201C}].{0,}[\u{22}\u{201D}]\u{5C}.?", 0).tot(&"\u{22}quoted text\u{22}.".chars().collect::<Vec<_>>()), true);
    assert_eq!(Re::cu("[\u{22}\u{201C}].{0,}[\u{22}\u{201D}]\u{5C}.?", 0).tot(&"\u{22}no end".chars().collect::<Vec<_>>()), false);
    assert_eq!(Re::cu("a|ab", 0).tot(&"ab".chars().collect::<Vec<_>>()), true);
}
#[test]
fn unescape_ca_python() {
    assert_eq!(unescape("&amp;lt; &mdash; &#8212; &#x2014; &copy &notit; &amp &#0; &#128; &#xD800; &bogus; &#; &lt&gt; &ampx &AMP;"), "&lt; \u{2014} \u{2014} \u{2014} \u{A9} \u{AC}it; & \u{FFFD} \u{20AC} \u{FFFD} &bogus; &#; <> &x &");
    assert_eq!(unescape("no entities"), "no entities");
    assert_eq!(unescape("&#999999999999; &frac12;x &NotNestedLessLess;"), "\u{FFFD} \u{BD}x \u{2AA1}\u{338}");
}
