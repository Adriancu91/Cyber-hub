//! Pairing a phone or a computer with the OS (`telecomanda/IMPERECHERE.md`, `PROTOCOL.md` §13), the OS's side.
//!
//! **Nothing here is on by itself:** the OS has to call it, and it may only after Adrian's yes.
//!
//! - [`code`]: the 12 characters on the screen, and the keys that are born from them;
//! - [`qr`]: the square to scan, with the page's address and the code;
//! - [`pairing`]: one pairing, from the code on the screen to Enter at the real keyboard;
//! - [`devices`]: the list of the paired devices, each with its own key, and its file;
//! - [`control`]: when control may be given with the automatic list on the stick, and when it ends by itself.
//!
//! The hash is not written again here: the OS gives its own HMAC-SHA256 ([`Hmac`]). The random bytes and the clocks come
//! from the OS too. No key and no code is ever printed by `{:?}`.
//!
//! `no_std` + `alloc`, no `unsafe`, no panic on any row, file, name or time.

#![no_std]
#![forbid(unsafe_code)]

extern crate alloc;

pub mod code;
pub mod control;
pub mod devices;
pub mod pairing;
pub mod qr;

pub use code::{Code, Key};
pub use control::{Keeper, Step, Who, Work};
pub use devices::{Device, Devices};
pub use pairing::{Answer, Dead, Pairing, State};
pub use qr::Qr;

/// HMAC-SHA256 (RFC 2104) of the parts put one after another.
pub type Hmac = fn(key: &[u8], parts: &[&[u8]]) -> [u8; 32];
