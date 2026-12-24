//! For the proofs of `../../imperechere`. Reads lines of hex from the standard input and writes one line for each:
//!   `q <hex of a text>`                     -> the square: rows of 0 and 1, with `/` between them; `-` = too long
//!   `c <code>`                              -> the pairing key
//!   `d <32 bytes page to OS> <32 back>`     -> the device's key and the 4 digits
//! The hash is the stand-in OS's, taken from its file.

#[path = "../cripto.rs"]
#[allow(dead_code)]
mod cripto;

use cyber_telecomanda_imperechere::{Code, Key, Qr};
use std::io::BufRead;

fn bytes(hex: &str) -> Vec<u8> {
    (0..hex.len() / 2).map(|i| u8::from_str_radix(&hex[2 * i..2 * i + 2], 16).unwrap()).collect()
}

fn main() {
    for line in std::io::stdin().lock().lines() {
        let line = line.unwrap();
        let f: Vec<&str> = line.split(' ').collect();
        match f[0] {
            "q" => println!(
                "{}",
                Qr::new(&bytes(f[1])).map_or("-".into(), |q| {
                    let row = |y| (0..q.side()).map(|x| if q.dark(x, y) { '1' } else { '0' }).collect::<String>();
                    (0..q.side()).map(row).collect::<Vec<_>>().join("/")
                })
            ),
            "c" => println!("{}", Code::parse(f[1]).unwrap().key(cripto::hmac).hex()),
            _ => {
                let (key, digits) = Key::of_device(cripto::hmac, &bytes(f[1]).try_into().unwrap(), &bytes(f[2]).try_into().unwrap());
                println!("{} {digits}", key.hex());
            }
        }
    }
}
