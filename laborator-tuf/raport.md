# Laborator TUF — raport

**Actualizat: 2026-12-04 21:47 (ora României)** · scris de sesiunea „Laborator TUF” (pe laptopul TUF)

## Acum
Faza 2a (Tailscale) și accesul GitHub: **GATA**. În lucru: măsurarea setului de siguranță al plăcii (P6-332) cu 6 QEMU în paralel.

## Ce s-a făcut
- **Faza 1 (P6-332 pasul 1): GATA.** Ubuntu 24.04.5 LTS, i7-11800H 16 fire, 64 GB RAM. Instalat: QEMU 8.2.2, OVMF, xorriso, mtools, dosfstools, fdisk, make, python3 3.12, git 2.43, curl, jq, gh 2.45, **build-essential (gcc 13.3, lipsă din plan)**, Rust nightly 1.102.0 (2026-12-03) + rust-src + x86_64-unknown-none. `adrian` în grupul `kvm`. `tools/env-check.sh` → mediul e complet; `/dev/kvm` merge.
- Construcții: `--usb` ~37 s, `--gpu-scrie --usb` 24 s.

| scenariu (KVM, unul după altul) | CI GitHub | TUF cu build | TUF doar QEMU |
|---|---|---|---|
| boot | 47 s | 21 s | 6 s |
| gpu-i6 | 64 s | 53 s | 29 s |
| kronos-gpu-antrenare-513-atentie-ds | 824 s | 143 s | 139 s |

- **Faza 2a — Tailscale: GATA.** Tailscale 1.106.4 instalat cu scriptul oficial, logat cu contul lui Adrian; TUF apare ca `tuf`. Vede workstation-ul `desktop-br58s2c` (ping ~100 ms; deocamdată prin releul Tailscale din Amsterdam, nu direct). Tailscale SSH **oprit**; fără nod de ieșire, fără rute; nicio altă setare schimbată.
- **GitHub: `gh` autentificat** (contul Adriancu91). TUF scrie DOAR în hub, în `laborator-tuf/`; cyber-universe și cyber-gpu doar citire; fără Release-uri.

## Urmează
1. Setul de siguranță al plăcii (P6-332) cu 6 QEMU în paralel → durata totală vs. ținta ≤ 15 min (rezultat aici, la următoarea actualizare).
2. `build-essential` de adăugat în P6-332 pasul 1 (sesiunea OS).

## Aștept de la Adrian
Nimic acum.
