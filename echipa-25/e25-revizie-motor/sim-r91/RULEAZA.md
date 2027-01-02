# sim-r91: cum se rulează
Din `echipa-25/e25-revizie-motor/sim-r91/`, cu depozitul `cyber-gpu` (ramura `g0-g2-fundatie`, commitul `6eb8e34`) clonat în
`../../../../cyber-gpu` (lângă dosarul hub-ului):
`CARGO_TARGET_DIR=/tmp/sim-r91-target cargo test -q -- --nocapture`
Doar CALCUL pe procesor (regula de citire a probei PB-1), nimic despre placă. Fără dependențe externe.
