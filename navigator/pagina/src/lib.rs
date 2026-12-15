//! cyber_pagina — the page seen from JavaScript: the DOM, events and the other objects a web page's scripts use,
//! on top of our own engine (`cyber_js`). `no_std` + `alloc`; no external dependencies. All rights reserved.
//!
//! ```text
//! scripts of the page → cyber_js → prelude (src/js/*.js: the rules of the standards) → bridge.rs → trait Pagina → the page
//! ```

#![no_std]

extern crate alloc;

pub mod arbore;
mod bridge;
pub mod html;
pub mod selectors;
mod serialize;
pub mod tree;
pub mod url;
pub mod xml;

pub use bridge::{Bridge, Page};
pub use cyber_js::{HostValue, JsError, Limits};
pub use tree::{AttrRef, NewNode, Node, NodeKind, Pagina, ParserStop, Rect, Resource};
