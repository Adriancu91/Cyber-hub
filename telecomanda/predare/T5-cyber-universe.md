# PREDARE → cyber-universe: lista legărilor, semnul de pe ecran, oprirea de la calculator (T5, C-211)

**Ce:** `telecomanda/legari/` — biblioteca `cyber_telecomanda_legari` (Rust, `no_std + alloc`, fără dependențe, fără `unsafe`). Suma: în `stare/telecomanda.md`; `sh telecomanda/predare/suma.sh legari`.
**Forma octeților:** `telecomanda/PROTOCOL.md` §11, plus rândurile **[T5]** din §2 și §6. Nu intră înaintea C-205 / C-210. Se poate lega odată cu T1: nu cere control.

## Ce se leagă
1. **Lista:** pașii din `telecomanda/legari/README.md`, un singur fișier text al OS-ului. La salut, cuvântul `legari` în `SAL `. Fără el, pagina nu arată butonul.
2. **Semnul:** cât e cineva legat, textul din `Log::sign` pe ecran, cu altă culoare la control. Peste toate ferestrele, fără să poată fi acoperit de un program, apărut în cel mult 1 s și dispărut la sfârșit. Dacă aveți deja un semn de acest fel, rămâne al vostru și ia doar textul.
3. **Oprirea de la calculator** (`PLAN.md`: cine stă la calculator are întâietate): la tasta sau butonul ales de voi, `TXT OPRIT: de la calculator`, apoi sesiunea închisă, cu `End::Stopped`. **Fără acest rând, pagina se leagă singură din nou după o secundă.**
4. **`doar-vedere`** (era în §2 de la T0-b): în acea sesiune `control` primește `TXT REFUZAT: …`, orice ar trimite pagina.

Un exemplu întreg, pentru probă: `telecomanda/simulator/src/main.rs` (`Journal`, `--semn`, `--opreste`).

## Cum se verifică
- `cargo test --release` în `legari/`: 8 / 8. Fără sistem: `cargo build --release --target x86_64-unknown-none`.
- În QEMU, cu pagina nouă: lista din `T5-laborator-tuf.md`.

## Întrebare (un rând la rezultatul C-211 ajunge)
**10.** Aveți deja pe ecran un semn cât e cineva legat și o tastă care oprește legătura? Dacă da, care?
