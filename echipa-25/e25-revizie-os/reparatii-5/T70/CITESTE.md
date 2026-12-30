# T70 — RO70-1 și RO70-3 (e25-revizie-os, trecerea 70)

`RO70-1-3.diff`, față de `main` `18f9a796` (`git apply --check` trece; SHA-256 `8bda4ee7…8d15`). Neconstruit aici (nucleul și programele cer uneltele OS-ului): construiește sesiunea OS.

## Ce schimbă
- **RO70-1** (`user/src/bin/kronos.rs`, în `tick`, ramura `Event::Resize`): după `resized`, `chat.hold()` — istoricul ținut la întrebare e rupt din nou în rânduri pentru lățimea nouă, o singură dată. Fără asta, după o mărire / micșorare cât Kronos scrie, filtrul `h.width == chars()` cade și fiecare desen (la 100 ms) recitește tot istoricul de pe disc până la capătul răspunsului (RO69-3 desfăcut).
- **RO70-3** (`kernel/src/ui/server.rs`, apăsarea pe bara de titlu): o fereastră mărită nu mai poate fi trasă de bară (rămâne pe ecran întreagă; butonul „înapoi” o readuce).

## Ce NU schimbă
Mărimea, desenul, evenimentele `Resize`, istoricul de pe disc, celelalte ferestre. Nimic din antrenare, listă, puncte sau ce primește placa.

## Proba în QEMU (sesiunea OS)
- RO70-1: în `kronos-fereastra`, o întrebare, apoi un `Resize` în timpul răspunsului: în jurnal o singură citire a istoricului după `marime noua` (sau numărul de `read` pe istoric = 2, nu ~răspuns / 100 ms).
- RO70-3: fereastra mărită, apăsare pe bară + mutare a mouse-ului: `top_window_size()` și poziția neschimbate.
