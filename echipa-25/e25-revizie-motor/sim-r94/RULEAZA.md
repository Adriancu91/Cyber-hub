# sim-r94: cum se rulează
Din `echipa-25/e25-revizie-motor/sim-r94/`, cu depozitul `cyber-gpu` (ramura `g0-g2-fundatie`, commitul `ef6a72f`) clonat în
`../../../../cyber-gpu` (lângă dosarul hub-ului):
`CARGO_TARGET_DIR=/tmp/sim-r94-target cargo test -q -- --nocapture`
Doar CALCUL pe procesor (regula de citire a probei PB-1), nimic despre placă. Fără dependențe externe.
