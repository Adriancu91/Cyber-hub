//! `rand()` scrie biții ca `json.dumps` din Python (`repr(float)`): valorile de mai jos și textele lor sunt scoase cu
//! Python 3.12.3 (`json.dumps({"id": 'ă"x', "biti": x, "octeti": 3}, ensure_ascii=False)`).

#[test]
fn biti_ca_python() {
    let p = [
        (5.0, "5.0"),
        (1e-05, "1e-05"),
        (1e16, "1e+16"),
        (0.1 + 0.2, "0.30000000000000004"),
        (123456789012345.67, "123456789012345.67"),
        (2.5e-7, "2.5e-07"),
        (1234.5, "1234.5"),
    ];
    for (x, t) in p {
        assert_eq!(biti_item::rand("ă\"x", x, 3), format!("{{\"id\": \"ă\\\"x\", \"biti\": {}, \"octeti\": 3}}\n", t));
    }
}
