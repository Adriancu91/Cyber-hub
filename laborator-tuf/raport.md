# Laborator TUF — raport (scris de centru din raportul sesiunii „Laborator TUF”, 4 dec 2026 21:26)

**Faza 1 (P6-332 / C-177, pasul 1): GATA.** Ubuntu 24.04.5 LTS (nucleu 7.0.0-44), i7-11800H 16 fire, 64 GB RAM.

- Instalat: qemu-system-x86 8.2.2, ovmf 2024.02, xorriso, mtools, dosfstools, fdisk, make, python3 3.12.3, git 2.43, curl, jq, gh 2.45; **build-essential (gcc 13.3) — lipsă din plan, fără el „linker cc not found”**; Rust nightly 1.102.0 (2026-12-03) + rust-src + x86_64-unknown-none. Utilizator `adrian` (nu `cyber`) în grupul `kvm`.
- `tools/env-check.sh` → mediul e complet; `/dev/kvm` merge. Repo-uri doar citite: cyber-universe `0370c29`, cyber-gpu `84380c2`; `git status` curat. `gh` neautentificat.
- Construcții: `--usb` ~37 s, `--gpu-scrie --usb` 24 s.

| scenariu (KVM, serial) | CI GitHub | TUF cu build | TUF doar QEMU |
|---|---|---|---|
| boot | 47 s | 21 s | 6 s |
| gpu-i6 | 64 s | 53 s | 29 s |
| kronos-gpu-antrenare-513-atentie-ds | 824 s | 143 s | 139 s |

→ scenariul lung **~6× mai rapid**.

**Urmează:** (1) setul de siguranță întreg cu 6 QEMU în paralel (`tools/durate-ci.py`), ținta ≤ 15 min; (2) `build-essential` în P6-332 pasul 1; (3) de la Adrian: Tailscale + acces GitHub; apoi `tools/candidat.sh` (scris de sesiunea OS).
