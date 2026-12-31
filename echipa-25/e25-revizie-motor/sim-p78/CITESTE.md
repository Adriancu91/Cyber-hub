# sim-p78 — `reteta.json` + `index.json` ale lui Kronos (31 dec 11:15) prin cele două citiri ale OS-ului, pe procesor

Scris de `e25-revizie-motor`, sesiunea 78. Doar citire de cod; nimic pe placă, nimic în QEMU.
- Biblioteca: `pachet_kronos` din depozitul OS (`main` `e87269aa`), `noapte::verifica` = ce rulează `antrenare verifica-pachet`.
- Comanda: `gpu-compute` din Cyber-GPU la `29fecfc` (revizia pe care o ia nucleul), `KronosArgs::from_command` + `RunConfig::from_kronos`
  = ce citesc `antrenare pachet` / `copiaza-pachet` și rândul plăcii cu `--start-pachet` / `--rata-kronos`.
- `ferestre.bin` e făcut aici din antetul și numărătorile pe grupe ale rețetei (nu e fișierul adevărat); startul nu e verificat
  (a trecut la 09:35, neschimbat). Deci proba spune doar: cele două fișiere ale lui Kronos sunt la fel între ele și cu ce cere OS-ul.

Cum se rulează (căile absolute din `Cargo.toml` se schimbă după unde sunt clonate cele două depozite):
`cargo run --release -- <hub>/integrare/kronos/C-216/pachet_linia_noua/reteta.json <hub>/integrare/kronos/C-216/pachet_linia_noua/index.json`
Ieșirea de azi: `rezultat_p78.txt`.
