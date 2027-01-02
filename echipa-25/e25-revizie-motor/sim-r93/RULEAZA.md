# sim-r93: cum se rulează
Din `echipa-25/e25-revizie-motor/sim-r93/`, cu depozitul `cyber-gpu` (ramura `g0-g2-fundatie`, commitul `3d59586`) clonat în
`../../../../cyber-gpu` (lângă dosarul hub-ului):
`CARGO_TARGET_DIR=/tmp/sim-r93-target cargo test -q -- --nocapture`
Doar CALCUL pe procesor (regula de citire a probei PB-1), nimic despre placă. Fără dependențe externe.
